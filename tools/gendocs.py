"""第三步：从 wiki_index.json 生成文档目录、API 索引及事件索引。"""
import json, re, sys, urllib.parse
from collections import OrderedDict
from pathlib import Path
from bs4 import BeautifulSoup

SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
IDX = json.load(open(OUT / "wiki_index.json", encoding="utf-8"))
PAGES = IDX["pages"]
FUNCS = [f for f in IDX["functions"] if not f["page"].startswith("pages/quickin/")]
EVENTS = IDX["events"]
COMPONENTS = IDX.get("components", [])
PROPERTIES = IDX.get("properties", [])
ENUMS = IDX.get("componentEnums", [])
BY_URL = {urllib.parse.unquote(urllib.parse.urlsplit(p["url"]).path).lower(): p for p in PAGES}
BY_FILE = {p["file"]: p for p in PAGES}
VISIBILITY = {
    "sidebar": "侧栏",
    "navigation": "顶部导航（非侧栏）",
    "linked": "正文链接（非侧栏）",
    "hidden": "🔒 隐藏，调用需验证",
}
LEGEND = "可见性按官网抓取时的导航和正文链接判断。🔒 隐藏表示未发现公开入口，调用前请自行验证；非侧栏页面若能从公开页面链接进入，会注明入口类型。所有接口的实际运行行为仍以引擎为准。"


def cell(s):
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def url_key(href):
    return urllib.parse.unquote(urllib.parse.urlsplit(href).path).lower()


def visibility(entry):
    status = entry.get("visibility") or BY_FILE[entry.get("page", entry.get("file"))].get("visibility")
    return VISIBILITY.get(status, "未知") + ("；编辑器面板隐藏，使用需验证" if entry.get("editorHidden") else "")


def link(entry, name):
    return f"[{cell(name)}]({entry['page']}#{entry['anchor']})"


def sources(entry):
    return "、".join(link(s, BY_FILE[s["page"]]["title"]) + f"（{visibility(s)}）"
                     for s in entry.get("sources", [entry]))


def group_key(entry):
    if entry.get("common") or entry["page"].endswith("/componentapi.md"):
        return ("component", "Component")
    if entry["page"].startswith("pages/cmpapis/"):
        return ("component", entry["module"])
    return (entry["page"], entry.get("module") or Path(entry["page"]).stem)


# 官方侧栏顺序
soup = BeautifulSoup((SRC / "raw" / "index.html").read_text(encoding="utf-8"), "html.parser")
nav = []
for g in soup.select(".VPSidebar .VPSidebarItem.level-0"):
    t = g.select_one("h2,h3,p,.text")
    items = [(a.get_text(strip=True), a["href"]) for a in g.select("a[href]")]
    nav.append((t.get_text(strip=True) if t else "", items))
nav_order = {p["file"]: i for i, p in enumerate(
    BY_URL[url_key(h)] for _, items in nav for _, h in items if url_key(h) in BY_URL)}

# 按模块分组，只有属性或枚举的组件也进入目录。
groups = OrderedDict()
for entry in COMPONENTS + FUNCS + PROPERTIES + ENUMS:
    key = group_key(entry)
    groups.setdefault(key, {"functions": [], "properties": [], "enums": [], "entry": entry})
for entries, section in ((FUNCS, "functions"), (PROPERTIES, "properties"), (ENUMS, "enums")):
    for entry in entries:
        groups[group_key(entry)][section].append(entry)
order = sorted(groups, key=lambda k: (nav_order.get(groups[k]["entry"]["page"], len(PAGES)), k))


def group_anchor(key):
    prefix = "cmp" if key[0] == "component" else key[0].replace("pages/", "").replace(".md", "")
    return re.sub(r"[^\w-]", "-", (prefix + "-" + key[1]).lower())


L = ["# 迷你世界 UGC3.0 脚本 API 索引", "",
     f"共 **{len(FUNCS)}** 个函数、**{len(COMPONENTS)}** 个对象组件、**{len(PROPERTIES)}** 个组件属性、**{len(ENUMS)}** 组组件枚举（重复组件按标识合并）。", "",
     LEGEND, "",
     "全局模块用冒号调用，如 `Backpack:AddItem(...)`；组件需先取得实例，如 `self:GetComponent(\"Move\"):Jump()`。同一组件适用的对象类型见各组来源。", "",
     "## 模块目录", "",
     "| 模块 | 来源 | 可见性 | 函数 | 属性 | 枚举 |", "|---|---|---|---|---|---|"]
for key in order:
    g = groups[key]
    e = g["entry"]
    L.append(f"| [{key[1]}](#{group_anchor(key)}) | {sources(e)} | {visibility(e)} | {len(g['functions'])} | {len(g['properties'])} | {len(g['enums'])} |")
L.append("")
for key in order:
    g = groups[key]
    e = g["entry"]
    L += [f'<a id="{group_anchor(key)}"></a>', "", f"## {key[1]} — {cell(e.get('moduleTitle', e['pageTitle']))}", "",
          f"来源：{sources(e)}", "", f"可见性：{visibility(e)}", ""]
    if g["functions"]:
        L += ["| 函数 | 可见性 | 说明 | 参数 | 返回值 |", "|---|---|---|---|---|"]
        for f in g["functions"]:
            L.append(f"| {link(f, f['name'])} | {visibility(f)} | {cell(f['desc'] or f['note'])} | "
                     f"{'<br>'.join(cell(x) for x in f['params']) or '—'} | {'<br>'.join(cell(x) for x in f['returns']) or '—'} |")
        L.append("")
    if g["properties"]:
        L += ["### 公开属性", "", "| 属性 | 可见性 | 类型 | 权限 | 默认值 | 说明 |", "|---|---|---|---|---|---|"]
        for p in g["properties"]:
            L.append(f"| {link(p, p['name'])} | {visibility(p)} | {cell(p['type'])} | {cell(p['access'])} | {cell(p['default'])} | {cell(p['desc'])} |")
        L.append("")
    if g["enums"]:
        L += ["### 组件枚举", "", "| 枚举 | 可见性 | 枚举项 |", "|---|---|---|"]
        for enum in g["enums"]:
            scope = "；源码局部作用域，仅供查阅" if enum["local"] else ""
            L.append(f"| {link(enum, enum['name'])} | {visibility(enum)}{scope} | "
                     + "<br>".join(cell(m["name"] + " " + m["desc"]) for m in enum["members"]) + " |")
        L.append("")
(OUT / "ApiIndex.md").write_text("\n".join(L) + "\n", encoding="utf-8")

E = ["# 迷你世界 UGC3.0 事件索引", "", LEGEND, ""]
by_page = OrderedDict()
for e in EVENTS:
    by_page.setdefault(e["page"], []).append(e)
E += ["| 事件类型 | 页面 | 事件数 | 注册方式 |", "|---|---|---|---|"]
reg = {"triggerevent": "`self:AddTriggerEvent(TriggerEvent.Xxx, fn)`", "componentevent": "`self:AddEvent(ObjectEvent.Xxx, fn)`"}
for k, es in by_page.items():
    E.append(f"| {cell(BY_FILE[k]['title'])} | [{k}]({k}) | {len(es)} | {reg.get(Path(k).stem, '')} |")
E += ["", "事件参数为 nil 时，可改用 `CurEventParam` 获取，字段说明见 [触发器事件管理](pages/apis/triggerevent.md)。", ""]
for k, es in by_page.items():
    E += [f"## {cell(BY_FILE[k]['title'])}", ""]
    grp = None
    for e in es:
        if e.get("group") != grp:
            grp = e.get("group")
            E += ["", f"### {grp}", "", "| 事件名 | 可见性 | 描述 | 传参 |", "|---|---|---|---|"]
        E.append(f"| {link(e, e.get('event', e['id']))} | {visibility(e)} | {cell(e.get('desc', ''))} | {'<br>'.join(cell(x) for x in e.get('params', [])) or '—'} |")
    E.append("")
(OUT / "EventIndex.md").write_text("\n".join(E) + "\n", encoding="utf-8")

R = ["# 迷你世界 UGC3.0 脚本 Wiki 离线汇总", "",
     f"官方开发者文档 <https://dev-wiki.mini1.cn/ugc-wiki/> 的离线副本与索引，抓取于 **{IDX['crawlDate']}**。", "",
     "## 内容", "", "| 文件 | 说明 |", "|---|---|",
     f"| [ApiIndex.md](ApiIndex.md) | {len(FUNCS)} 个函数、{len(COMPONENTS)} 个对象组件、{len(PROPERTIES)} 个组件属性、{len(ENUMS)} 组组件枚举 |",
     f"| [EventIndex.md](EventIndex.md) | {len(EVENTS)} 个事件 |",
     f"| [pages/](pages/) | 官网清单内全部 {len(PAGES)} 页的 Markdown 副本 |",
     "| [wiki_index.json](wiki_index.json) | 机器可读索引，含可见性、组件来源、参数、返回值、属性、枚举与事件 |", "",
     LEGEND, "",
     "## 官方目录（按官网侧栏顺序）", ""]
for gname, items in nav:
    R += [f"### {gname}", ""]
    for t, h in items:
        p = BY_URL.get(url_key(h))
        if p:
            frag = urllib.parse.unquote(urllib.parse.urlsplit(h).fragment)
            R.append(f"- [{t}]({p['file']}{'#' + frag if frag else ''})")
    R.append("")
for status, title in (("navigation", "顶部导航可达的非侧栏页面"), ("linked", "正文链接可达的非侧栏页面"), ("hidden", "🔒 隐藏页面")):
    pages = [p for p in PAGES if p.get("visibility") == status]
    R += [f"## {title}（{len(pages)} 页）", ""]
    for p in pages:
        entry = f"- [{p['title']}]({p['file']})"
        if p.get("linkedFrom"):
            source = BY_FILE[p["linkedFrom"]]
            entry += f"（入口：[{source['title']}]({source['file']})）"
        R.append(entry)
    R.append("")
(OUT / "README.md").write_text("\n".join(R) + "\n", encoding="utf-8")
print("模块", len(order), "函数", len(FUNCS), "事件", len(EVENTS), "隐藏页面", sum(p.get("visibility") == "hidden" for p in PAGES))
