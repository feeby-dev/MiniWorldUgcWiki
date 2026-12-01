"""第四步：由 wiki/ 生成 VS Code 插件的内容，并打包成 .vsix

用法:
    python gen_extension.py                              只需要 wiki/，不联网
    python gen_extension.py --componentdef <路径>        顺带刷新事件常量的真实取值

产出（都在 extension/ 里，已被 .gitignore 排除，随时可以重新生成）：
    library/*.lua   Lua语言服务器（sumneko.lua）认识的类型定义（LuaCATS注解，---@meta），宽松版
                    补全、悬停说明、参数提示、跳转定义、类型检查都靠它
    library-strict/ 同上的严格版，插件设置 miniworldUgc.typeCheck = "strict" 时使用
    data/api.json   插件“搜索API”命令用的精简索引
    docs/           Wiki页面与索引的副本，插件里离线打开
    dist/*.vsix     安装包

事件常量的真实字符串取值 Wiki 上没有写，存放在 tools/event_values.json。它是从官方脚本的
componentdef.lua 里提取的，官方新增事件后用 --componentdef 指向新文件刷新一次即可。

Wiki 的参数写法并不统一，parse_item 兜住了这几种：
    playerid: number 玩家ID        有名字、有类型
    number / string 道具类型        只有类型，没有名字
    bool是否成功                    类型和说明之间没有空格
    无 / 未声明 / ret: 无           没有参数或返回值
"""
import json, re, shutil, sys, textwrap, zipfile
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki"
EXT = ROOT / "extension"
EVENT_VALUES = Path(__file__).resolve().parent / "event_values.json"
COMPONENTDEF = Path(sys.argv[sys.argv.index("--componentdef") + 1]) if "--componentdef" in sys.argv else None
LIB = EXT / "library-strict"     # 严格版：类型与必填参数完全照搬 Wiki
LIB_LOOSE = EXT / "library"      # 宽松版（默认）：参数一律可选，number 与 string 互通
SUPPLEMENTS = Path(__file__).resolve().parent / "supplements.lua"
SITE = "https://dev-wiki.mini1.cn/ugc-wiki/"

IDX = json.load(open(WIKI / "wiki_index.json", encoding="utf-8"))
FUNCS, EVENTS, PAGES = IDX["functions"], IDX["events"], IDX["pages"]
URL_OF = {p["file"]: p["url"] for p in PAGES}
CRAWL_DATE = IDX["crawlDate"]

LUA_KEYWORDS = {"and", "break", "do", "else", "elseif", "end", "false", "for", "function", "goto", "if",
                "in", "local", "nil", "not", "or", "repeat", "return", "then", "true", "until", "while"}
BUILTIN_TYPES = {"nil", "boolean", "number", "integer", "string", "table", "function", "userdata", "thread", "any"}
TYPE_ALIAS = {"bool": "boolean", "int": "integer", "float": "number", "double": "number", "object": "table",
              "array": "table", "func": "function", "Any": "any", "component": "Component", "Component": "Component"}
NO_VALUE = re.compile(r"^(无|未声明|返回说明[:：]\s*无|ret\s*[:：]\s*无)")
MINI_TYPES = set()          # 由“组件属性”页声明的 Mini.* 类型


def ident(s):
    return bool(re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", s or "")) and s not in LUA_KEYWORDS


def lua_type(tokens):
    out = []
    for t in tokens:
        t = TYPE_ALIAS.get(t, t)
        if t in BUILTIN_TYPES or t in MINI_TYPES or t == "Component":
            out.append(t)
        else:
            out.append("any")
    out = list(dict.fromkeys(out))
    return "any" if "any" in out else "|".join(out)


def is_type_word(w):
    return TYPE_ALIAS.get(w, w) in BUILTIN_TYPES or w.startswith("Mini.") or w in TYPE_ALIAS


def expand(items):
    """有的条目把多个参数挤在一行：objidA:number:说明,objidB:number:说明

    在花括号外、后面紧跟“名字:”的逗号处拆开；{x:number,y:number} 里的逗号不拆
    """
    out = []
    for s in items:
        depth, start = 0, 0
        for i, ch in enumerate(s):
            if ch in "{（(":
                depth += 1
            elif ch in "}）)":
                depth = max(0, depth - 1)
            elif ch == "," and depth == 0 and re.match(r"\s*[A-Za-z_]\w*\s*:", s[i + 1:]):
                out.append(s[start:i])
                start = i + 1
        out.append(s[start:])
    return out


def parse_item(text, index, is_return=False):
    """把一条参数/返回值说明拆成 (名字, 类型, 说明, 是否可选)，没有内容时返回 None"""
    s = re.sub(r"\s+", " ", text).strip()
    if not s or NO_VALUE.match(s):
        return None
    name = None
    # “名字:”可能套了两层（ret:itemid:number），取最后一个不是类型名的
    while True:
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*[:：]\s*(.*)$", s)
        if not m:
            break
        # 名字本身也可能是类型词（bool: boolean 是否成功），后面还跟着类型时才当名字
        nxt = re.match(r"[A-Za-z_][A-Za-z0-9_.]*", m.group(2))
        if is_type_word(m.group(1)) and not (nxt and is_type_word(nxt.group(0))):
            break
        name, s = m.group(1), m.group(2)
        if NO_VALUE.match(s):
            return None
    # 类型：若干个ASCII标识符，用 / 或 | 连接；后面紧跟说明（可能没有空格）
    m = re.match(r"^((?:[A-Za-z_][A-Za-z0-9_.]*)(?:\s*[/|]\s*[A-Za-z_][A-Za-z0-9_.]*)*)\s*(.*)$", s)
    tokens, desc = [], s
    if m:
        cand = re.split(r"\s*[/|]\s*", m.group(1))
        if all(is_type_word(c) for c in cand):
            tokens, desc = cand, re.sub(r"^[:：]\s*", "", m.group(2))
    typ = lua_type(tokens) if tokens else "any"
    optional = ("nil" in tokens) or bool(re.search(r"可选|可不传|默认|不填|可省略", desc))
    if typ.startswith("nil|"):
        typ = typ[4:]
    typ = typ.replace("|nil", "")
    if not name or not ident(name):
        name = f"ret{index}" if is_return else f"arg{index}"
    return name, typ or "any", desc.strip(), optional


def doc_lines(f):
    """函数的说明文字：一句话描述、补充说明、官网链接、示例"""
    lines = []
    if f["desc"]:
        lines.append(f["desc"])
    if f["note"] and f["note"] != f["desc"]:
        lines += ["", f["note"]]
    url = URL_OF.get(f["page"], SITE) + "#" + f["anchor"]
    lines += ["", f"[官方文档]({url})"]
    ex = f.get("example") or ""
    if ex:
        body = ex.split("\n")
        if body and body[0].startswith("```"):
            fence, inner = body[0], body[1:-1]
            inner = textwrap.dedent("\n".join(inner)).split("\n")
            lines += ["", "**示例**", "", fence] + inner + ["```"]
    return lines


def emit_doc(out, lines):
    for l in lines:
        out.append(("--- " + l).rstrip())


def emit_function(out, owner, f, sep=":"):
    name = f["name"].split(" ")[0].split("(")[0]
    if not ident(name):
        return None
    params, seen = [], set()
    for i, p in enumerate(expand(f["params"]), 1):
        r = parse_item(p, i)
        if r is None:
            continue
        pname = r[0]
        while pname in seen:
            pname += "_"
        seen.add(pname)
        params.append((pname,) + r[1:])
    returns = [r for r in (parse_item(p, i, True) for i, p in enumerate(expand(f["returns"]), 1)) if r]
    lines = doc_lines(f)
    tail = f["name"][len(name):].strip()
    if tail:
        lines = [tail, ""] + lines
    emit_doc(out, lines)
    for pname, typ, desc, opt in params:
        out.append(f"---@param {pname}{'?' if opt else ''} {typ} {desc}".rstrip())
    for rname, typ, desc, opt in returns:
        out.append(f"---@return {typ}{'?' if opt else ''} {rname} {desc}".rstrip())
    out.append(f"function {owner}{sep}{name}({', '.join(p[0] for p in params)}) end")
    out.append("")
    return name


def write(name, out):
    (LIB / name).write_text("---@meta\n-- 由 tools/gen_extension.py 生成，请勿手改\n\n" + "\n".join(out) + "\n", encoding="utf-8")


def group(pred):
    g = OrderedDict()
    for f in FUNCS:
        if pred(f):
            g.setdefault(f["page"], []).append(f)
    return g


# ---------------------------------------------------------------- 准备
if EXT.exists():
    for sub in ("library", "library-strict", "data", "docs", "dist"):
        shutil.rmtree(EXT / sub, ignore_errors=True)
LIB.mkdir(parents=True, exist_ok=True)

for f in FUNCS:
    if f["page"].endswith("introduction/componentattr.md") and f["name"].startswith("Mini."):
        MINI_TYPES.add(f["name"])

stats = OrderedDict()

# ---------------------------------------------------------------- Mini 类型（组件属性）
out = ["---Mini 数据类型构造器，用于组件属性声明", "---@class Mini", "Mini = {}", ""]
for t in sorted(MINI_TYPES):
    out += [f"---@class {t}", ""]
for f in group(lambda f: f["page"].endswith("introduction/componentattr.md")).get("pages/introduction/componentattr.md", []):
    if f["name"] in MINI_TYPES:
        f = dict(f, name=f["name"].split(".", 1)[1])
        f["returns"] = [f"value: Mini.{f['name']} 属性值"]
        emit_function(out, "Mini", f, ".")
write("mini_types.lua", out)
stats["Mini 类型"] = len(MINI_TYPES)

# ---------------------------------------------------------------- 组件基类与对象
cmp_ids = sorted({f["module"] for f in FUNCS if f["page"].startswith("pages/cmpapis/") and f["module"]})
out = ["---组件基类。脚本组件里的 self 就是它，可调用以下通用函数", "---@class Component", "local Component = {}", ""]
n = 0
for f in group(lambda f: f["page"].endswith("introduction/componentapi.md")).get("pages/introduction/componentapi.md", []):
    if f["name"] == "GetComponent":
        # 按组件名推断返回类型：self:GetComponent("Move") 得到 Cmp.Move
        for cid in cmp_ids:
            out.append(f'---@overload fun(self: Component, name: "{cid}"): Cmp.{cid}')
    if emit_function(out, "Component", f):
        n += 1
write("component.lua", out)
stats["组件通用函数 Component"] = n

out = ["---游戏对象（玩家、生物、方块、界面等）", "---@class MiniObject", "local MiniObject = {}", ""]
n = sum(1 for f in group(lambda f: f["page"].endswith("introduction/obj.md")).get("pages/introduction/obj.md", []) if emit_function(out, "MiniObject", f))
write("object.lua", out)
stats["对象 MiniObject"] = n

# ---------------------------------------------------------------- 全局函数
out = ["---@class json", "json = {}", ""]
n = 0
for f in group(lambda f: f["page"].endswith("introduction/globalfunc.md")).get("pages/introduction/globalfunc.md", []):
    if f["name"] == "print":
        continue        # Lua 内置，不覆盖
    if f["name"].startswith("json."):
        n += bool(emit_function(out, "json", dict(f, name=f["name"][5:]), "."))
    else:
        n += bool(emit_function(out, "", f, ""))
write("global_functions.lua", out)
stats["全局函数"] = n

# ---------------------------------------------------------------- 函数库模块与组件接口
for page, fs in group(lambda f: f["module"] and (f["page"].startswith("pages/apis/") or f["page"].startswith("pages/cmpapis/"))).items():
    mod = fs[0]["module"]
    title = fs[0]["pageTitle"]
    if page.startswith("pages/cmpapis/"):
        cls, var = f"Cmp.{mod}", "M"
        out = [f"---{title}，通过 self:GetComponent(\"{mod}\") 获取", f"---@class {cls}: Component", "local M = {}", ""]
        fname = f"cmp_{mod}.lua"
    else:
        cls, var = mod, mod
        out = [f"---{title}", f"---", f"---[官方文档]({URL_OF[page]})", f"---@class {cls}", f"{mod} = {{}}", ""]
        fname = f"api_{mod}.lua"
    n = sum(1 for f in fs if emit_function(out, var, f))
    write(fname, out)
    stats[cls] = n

# ---------------------------------------------------------------- 事件
values = json.load(open(EVENT_VALUES, encoding="utf-8")) if EVENT_VALUES.exists() else {}
if COMPONENTDEF:
    src = COMPONENTDEF.read_text(encoding="utf-8", errors="ignore")
    values = {}
    for tbl in ("TriggerEvent", "ObjectEvent"):
        m = re.search(rf"^{tbl} = \{{(.*?)^\}}", src, re.S | re.M)
        if m:
            for k, v in re.findall(r'^\s*([A-Za-z_]\w*)\s*=\s*"([^"]*)"', m.group(1), re.M):
                values.setdefault(f"{tbl}.{k}", v)
    EVENT_VALUES.write_text(json.dumps(values, ensure_ascii=False, indent=1, sort_keys=True) + "\n", encoding="utf-8")

ev_out = OrderedDict((t, [f"---@class {t}", f"{t} = {{}}", ""]) for t in ("TriggerEvent", "ObjectEvent"))
param_out = ["-- 事件回调参数的类型，用法：", "--     ---@param event TriggerEventParam.GameHour", "--     function Script:OnGameHour(event) end", ""]
n_ev = 0
for e in EVENTS:
    full = e.get("event", "")
    m = re.fullmatch(r"(TriggerEvent|ObjectEvent)\.([A-Za-z_]\w*)", full)
    if not m:
        continue
    tbl, key = m.groups()
    params = [p for p in e.get("params", []) if p and not NO_VALUE.match(p)]
    lines = [e.get("desc", ""), ""]
    if params:
        lines += ["**回调参数** `event`：", ""] + [f"- {p}" for p in params] + [""]
    lines.append(f"[官方文档]({URL_OF.get(e['page'], SITE)}#{e['anchor']})")
    emit_doc(ev_out[tbl], lines)
    ev_out[tbl].append(f'{tbl}.{key} = "{values.get(full, "")}"')
    ev_out[tbl].append("")
    n_ev += 1
    fields = []
    for p in params:
        pm = re.match(r"([A-Za-z_]\w*)\s*(.*)", p)
        if pm and pm.group(1) not in {f[0] for f in fields}:
            fields.append((pm.group(1), pm.group(2)))
    if fields:
        param_out.append(f"---{e.get('desc', '')}")
        param_out.append(f"---@class {tbl}Param.{key}")
        param_out += [f"---@field {k} any {d}".rstrip() for k, d in fields]
        param_out.append("")
write("events.lua", ev_out["TriggerEvent"] + ev_out["ObjectEvent"])
write("event_params.lua", param_out)
stats["事件"] = n_ev

# ---------------------------------------------------------------- 枚举（枚举库页面的表格）
defined = {"TriggerEvent", "ObjectEvent", "Mini", "json", "Component"} | {f["module"] for f in FUNCS if f["module"]}
enums = OrderedDict()
heading = ""
for line in (WIKI / "pages" / "apis" / "global.md").read_text(encoding="utf-8").split("\n"):
    if line.startswith("## "):
        heading = line[3:].strip()
    m = re.match(r"^\|\s*`?([A-Za-z_]\w*)\.([A-Za-z_]\w*)`?\s*\|\s*([^|]*)\|", line)
    if m and m.group(1) not in defined:
        e = enums.setdefault(m.group(1), {"title": heading, "fields": OrderedDict()})
        e["fields"].setdefault(m.group(2), m.group(3).strip())
out = []
for name, e in enums.items():
    out.append(f"---{e['title']}")
    out.append("---")
    out.append(f"---[官方文档]({SITE}apis/global.html)")
    out.append(f"---@class {name}")
    out += [f"---@field {k} any {d}".rstrip() for k, d in e["fields"].items()]
    out.append(f"{name} = {{}}")
    out.append("")
write("enums.lua", out)
stats["枚举"] = len(enums)


# ---------------------------------------------------------------- 宽松版与补充定义
#
# Wiki 标注的类型并不可靠：界面ID实际是字符串，Wiki 写 number；音效ID实际是数字，Wiki
# 写 string。很多可以省略的参数也没标“可选”。照搬会让正常代码满屏告警，所以默认挂宽松版：
# 参数一律可选、number 与 string 互通。悬停与参数提示里的说明文字不受影响。
def loosen(line):
    m = re.match(r"^---@param (\S+?)(\??) (\S+)(.*)$", line)
    if not m:
        return line
    name, _, typ, rest = m.groups()
    parts = typ.split("|")
    if ("number" in parts) != ("string" in parts):
        parts.append("string" if "number" in parts else "number")
    # “是否……”的开关参数，Wiki 常写成 number，官方示例里却传 true/false
    if "是否" in rest and "number" in parts and "boolean" not in parts:
        parts.append("boolean")
    return f"---@param {name}? {'|'.join(parts)}{rest}"


LIB_LOOSE.mkdir(parents=True, exist_ok=True)
for f in LIB.glob("*.lua"):
    lines = f.read_text(encoding="utf-8").split("\n")
    (LIB_LOOSE / f.name).write_text("\n".join(loosen(l) for l in lines), encoding="utf-8")
if SUPPLEMENTS.exists():
    for d in (LIB, LIB_LOOSE):
        shutil.copy2(SUPPLEMENTS, d / "supplements.lua")

# ---------------------------------------------------------------- 搜索索引与文档副本
items = []
for f in FUNCS:
    if f["page"].startswith("pages/quickin/"):
        continue
    mod = f["module"]
    if f["page"].startswith("pages/cmpapis/"):
        owner, sep = f"Cmp.{mod}", ":"
    elif mod:
        owner, sep = mod, ":"
    elif f["page"].endswith("componentapi.md"):
        owner, sep = "self", ":"
    else:
        owner, sep = "", ""
    name = f["name"].split(" ")[0]
    params = [r for r in (parse_item(p, i) for i, p in enumerate(expand(f["params"]), 1)) if r]
    items.append({
        "kind": "function", "label": f"{owner}{sep}{name}" if owner else name,
        "desc": f["desc"] or f["note"], "params": [f"{p[0]}: {p[1]}" for p in params],
        "insert": name, "paramNames": [p[0] for p in params],
        "doc": f["page"][len("pages/"):], "anchor": f["anchor"], "url": URL_OF.get(f["page"], SITE) + "#" + f["anchor"],
        "callPrefix": "self:" if owner == "self" else (f"{owner}:" if mod and not f["page"].startswith("pages/cmpapis/") else ""),
    })
for e in EVENTS:
    if e.get("event"):
        items.append({"kind": "event", "label": e["event"], "desc": e.get("desc", ""), "params": e.get("params", []),
                      "insert": e["event"], "paramNames": [], "callPrefix": "",
                      "doc": e["page"][len("pages/"):], "anchor": e["anchor"], "url": URL_OF.get(e["page"], SITE) + "#" + e["anchor"]})
(EXT / "data").mkdir(parents=True, exist_ok=True)
json.dump({"crawlDate": CRAWL_DATE, "items": items}, open(EXT / "data" / "api.json", "w", encoding="utf-8"), ensure_ascii=False)

shutil.copytree(WIKI / "pages", EXT / "docs")
for name in ("README.md", "ApiIndex.md", "EventIndex.md"):
    txt = (WIKI / name).read_text(encoding="utf-8").replace("](pages/", "](")
    (EXT / "docs" / ("WIKI_README.md" if name == "README.md" else name)).write_text(txt, encoding="utf-8")

# ---------------------------------------------------------------- 打包 .vsix
pkg = json.load(open(EXT / "package.json", encoding="utf-8"))
version = "{}.{}.{}".format(*[int(x) for x in CRAWL_DATE.split("-")])
if pkg.get("version") != version:
    pkg["version"] = version
    (EXT / "package.json").write_text(json.dumps(pkg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

INCLUDE = ["package.json", "extension.js", "README.md", "CHANGELOG.md", "library", "library-strict", "data", "docs"]
manifest = f"""<?xml version="1.0" encoding="utf-8"?>
<PackageManifest Version="2.0.0" xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011" xmlns:d="http://schemas.microsoft.com/developer/vsx-schema-design/2011">
  <Metadata>
    <Identity Language="en-US" Id="{pkg['name']}" Version="{version}" Publisher="{pkg['publisher']}" />
    <DisplayName>{pkg['displayName']}</DisplayName>
    <Description xml:space="preserve">{pkg['description']}</Description>
    <Tags>lua,miniworld</Tags>
    <Categories>Programming Languages,Snippets</Categories>
    <GalleryFlags>Public</GalleryFlags>
    <Properties>
      <Property Id="Microsoft.VisualStudio.Code.Engine" Value="{pkg['engines']['vscode']}" />
      <Property Id="Microsoft.VisualStudio.Code.ExtensionDependencies" Value="" />
      <Property Id="Microsoft.VisualStudio.Code.ExtensionPack" Value="" />
      <Property Id="Microsoft.VisualStudio.Code.ExtensionKind" Value="workspace" />
    </Properties>
    <License>extension/LICENSE.txt</License>
  </Metadata>
  <Installation>
    <InstallationTarget Id="Microsoft.VisualStudio.Code" />
  </Installation>
  <Dependencies />
  <Assets>
    <Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true" />
    <Asset Type="Microsoft.VisualStudio.Services.Content.Details" Path="extension/README.md" Addressable="true" />
    <Asset Type="Microsoft.VisualStudio.Services.Content.License" Path="extension/LICENSE.txt" Addressable="true" />
  </Assets>
</PackageManifest>
"""
content_types = """<?xml version="1.0" encoding="utf-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension=".json" ContentType="application/json" />
  <Default Extension=".js" ContentType="application/javascript" />
  <Default Extension=".md" ContentType="text/markdown" />
  <Default Extension=".txt" ContentType="text/plain" />
  <Default Extension=".lua" ContentType="text/plain" />
  <Default Extension=".vsixmanifest" ContentType="text/xml" />
</Types>
"""
dist = EXT / "dist"
dist.mkdir(exist_ok=True)
vsix = dist / f"{pkg['name']}-{version}.vsix"
with zipfile.ZipFile(vsix, "w", zipfile.ZIP_DEFLATED) as z:
    z.writestr("extension.vsixmanifest", manifest)
    z.writestr("[Content_Types].xml", content_types)
    # MIT 要求分发时附带许可证。许可证放在仓库根目录，打进包里时按 VS Code 插件的惯例命名
    z.write(ROOT / "LICENSE.txt", "extension/LICENSE.txt")
    for item in INCLUDE:
        p = EXT / item
        if p.is_dir():
            for f in sorted(p.rglob("*")):
                if f.is_file():
                    z.write(f, "extension/" + f.relative_to(EXT).as_posix())
        elif p.exists():
            z.write(p, "extension/" + item)

print("类型定义：", "、".join(f"{k} {v}" for k, v in stats.items()))
print("搜索索引条目", len(items), "；安装包", vsix, f"{vsix.stat().st_size // 1024} KB")
