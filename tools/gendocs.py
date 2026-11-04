"""第三步：生成 wiki/ 下的 README（文档目录）、ApiIndex、EventIndex

用法: python gendocs.py <下载目录> <输出目录>

读取 build.py 产出的 wiki_index.json，并用首页HTML里的侧栏还原官方目录顺序。
"""
import json, re, sys, urllib.parse
from collections import OrderedDict, defaultdict
from pathlib import Path
from bs4 import BeautifulSoup

SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
CRAWL_DATE = json.load(open(SRC / "crawl_meta.json", encoding="utf-8"))["date"]
IDX = json.load(open(OUT / "wiki_index.json", encoding="utf-8"))
PAGES = IDX["pages"]
FUNCS = IDX["functions"]
EVENTS = IDX["events"]
BY_URL = {p["url"].split("dev-wiki.mini1.cn")[1]: p for p in PAGES}


def cell(s):
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def url_key(href):
    return urllib.parse.unquote(href.split("#")[0])


# ---------------------------------------------------------------- 官方侧栏
soup = BeautifulSoup(open(SRC / "raw" / "index.html", encoding="utf-8").read(), "html.parser")
nav = []
for g in soup.select(".VPSidebar .VPSidebarItem.level-0"):
    t = g.select_one("h2,h3,p,.text")
    items = [(a.get_text(strip=True), a.get("href")) for a in g.select("a")]
    nav.append((t.get_text(strip=True) if t else "", items))
in_nav = {url_key(h) for _, items in nav for _, h in items}
hidden = [p for p in PAGES if urllib.parse.unquote(p["url"].split("dev-wiki.mini1.cn")[1]) not in in_nav]

# ---------------------------------------------------------------- 模块分组
groups = OrderedDict()
for f in FUNCS:
    if f["page"].startswith("pages/quickin/"):
        continue  # 常见问题页里的条目不是接口
    groups.setdefault(f["page"], []).append(f)

order = []
for _, items in nav:
    for _, h in items:
        p = BY_URL.get(url_key(h))
        if p and p["file"] in groups and p["file"] not in order:
            order.append(p["file"])
rest = sorted(k for k in groups if k not in order)
order += [k for k in rest if not k.startswith("pages/cmpapis/")] + [k for k in rest if k.startswith("pages/cmpapis/")]
title_of = {p["file"]: p["title"] for p in PAGES}
hidden_files = {p["file"] for p in hidden}

# ---------------------------------------------------------------- API索引
L = []
L.append("# 迷你世界 UGC3.0 脚本 API 索引")
L.append("")
L.append(f"汇总自官方 Wiki 全部 {len(order)} 个接口页面，共 **{sum(len(groups[k]) for k in order)}** 个函数。每个函数名链接到本地页面里的完整说明（含使用案例）。")
L.append("")
L.append("- 标 🔒 的模块没有列在官方侧栏里，只能通过直链访问，可能是新增或尚未正式公开的接口，使用前请自行验证。")
L.append("- 调用方式：全局模块用冒号调用，如 `Backpack:AddItem(...)`；组件接口需先取组件，如 `self:GetComponent(\"Move\"):Jump()`。")
L.append("")
L.append("## 模块目录")
L.append("")
L.append("| 模块 | 页面 | 函数数 |")
L.append("|---|---|---|")
for k in order:
    mod = groups[k][0]["module"] or Path(k).stem
    anchor = re.sub(r"[^\w\u4e00-\u9fff-]", "", (k.split("/")[-2] + "-" + mod).lower())
    L.append(f"| [{mod}](#{anchor}){' 🔒' if k in hidden_files else ''} | [{cell(title_of[k])}]({k}) | {len(groups[k])} |")
L.append("")

for k in order:
    fs = groups[k]
    mod = fs[0]["module"] or Path(k).stem
    anchor = re.sub(r"[^\w\u4e00-\u9fff-]", "", (k.split("/")[-2] + "-" + mod).lower())
    L.append(f'<a id="{anchor}"></a>')
    L.append("")
    L.append(f"## {mod}{' 🔒' if k in hidden_files else ''} — {cell(title_of[k])}")
    L.append("")
    L.append(f"页面：[{k}]({k})，{len(fs)} 个函数")
    L.append("")
    L.append("| 函数 | 说明 | 参数 | 返回值 |")
    L.append("|---|---|---|---|")
    for f in fs:
        desc = f["desc"] or f["note"]
        L.append(
            f"| [{cell(f['name'])}]({k}#{f['anchor']}) | {cell(desc)} | "
            f"{'<br>'.join(cell(x) for x in f['params']) or '—'} | {'<br>'.join(cell(x) for x in f['returns']) or '—'} |"
        )
    L.append("")
(OUT / "ApiIndex.md").write_text("\n".join(L) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- 事件索引
E = ["# 迷你世界 UGC3.0 事件索引", ""]
by_page = OrderedDict()
for e in EVENTS:
    by_page.setdefault(e["page"], []).append(e)
E.append("| 事件类型 | 页面 | 事件数 | 注册方式 |")
E.append("|---|---|---|---|")
reg = {"triggerevent": "`self:AddTriggerEvent(TriggerEvent.Xxx, fn)`，全局触发器事件",
       "componentevent": "`self:AddEvent(ObjectEvent.Xxx, fn)`，挂在对象上的组件事件"}
for k, es in by_page.items():
    base = k.split("/")[-1][:-3]
    E.append(f"| {cell(title_of[k])} | [{k}]({k}) | {len(es)} | {reg.get(base, '')} |")
E.append("")
E.append("事件参数为 nil 时，可改用 `CurEventParam` 获取，字段说明见 [触发器事件管理](pages/apis/triggerevent.md)。")
E.append("")
for k, es in by_page.items():
    E.append(f"## {cell(title_of[k])}")
    E.append("")
    grp = None
    for e in es:
        if e.get("group") != grp:
            grp = e.get("group")
            E.append(f"### {grp}")
            E.append("")
            E.append("| 事件名 | 描述 | 传参 |")
            E.append("|---|---|---|")
        E.append(f"| [`{cell(e.get('event', e['id']))}`]({k}#{e['anchor']}) | {cell(e.get('desc', ''))} | {'<br>'.join(cell(x) for x in e.get('params', [])) or '—'} |")
    E.append("")
(OUT / "EventIndex.md").write_text("\n".join(E) + "\n", encoding="utf-8")

# ---------------------------------------------------------------- README
R = []
R.append("# 迷你世界 UGC3.0 脚本 Wiki 离线汇总")
R.append("")
R.append(f"官方开发者文档 <https://dev-wiki.mini1.cn/ugc-wiki/> 的完整离线副本与索引，抓取于 **{CRAWL_DATE}**。")
R.append("")
R.append("## 内容")
R.append("")
R.append("| 文件 | 说明 |")
R.append("|---|---|")
R.append(f"| [ApiIndex.md](ApiIndex.md) | 全部 {sum(len(groups[k]) for k in order)} 个函数的速查表：模块、说明、参数、返回值，链接到详细页 |")
R.append(f"| [EventIndex.md](EventIndex.md) | 全部 {len(EVENTS)} 个事件：事件名、描述、传参 |")
R.append(f"| [pages/](pages/) | 官方全部 {len(PAGES)} 个页面转成的 Markdown，目录结构与官网 URL 一致，站内链接已改成本地相对链接 |")
R.append("| [wiki_index.json](wiki_index.json) | 机器可读的索引：页面列表、每个函数的参数/返回值/说明/示例代码、每个事件的传参，方便脚本检索 |")
R.append("")
R.append("每个页面开头都注明了官网原地址。官网是 VitePress 静态站，抓取时以站点内置的页面清单为准，83 个页面全部取到，无遗漏。")
R.append("")
R.append("## 官方目录（按官网侧栏顺序）")
R.append("")
for gname, items in nav:
    R.append(f"### {gname}")
    R.append("")
    seen = set()
    for t, h in items:
        p = BY_URL.get(url_key(h))
        if not p:
            continue
        frag = ("#" + h.split("#", 1)[1]) if "#" in h else ""
        if frag:
            frag = "#" + urllib.parse.unquote(frag[1:])
        R.append(f"- [{t}]({p['file']}{frag})")
    R.append("")
R.append("## 未列入官方侧栏的页面")
R.append("")
R.append(f"以下 {len(hidden)} 个页面在站点里存在、可以直接访问，但侧栏没有入口，多数是组件接口与数据表。")
R.append("")
cat = OrderedDict([("cmpapis", "组件接口"), ("data_files", "数据表"), ("apis", "函数库"), ("examples", "示例"), ("introduction", "组件介绍"), ("quickin", "快速入门")])
for c, cname in cat.items():
    ps = [p for p in hidden if p["file"].startswith(f"pages/{c}/")]
    if not ps:
        continue
    R.append(f"**{cname}**：" + "、".join(f"[{p['title']}]({p['file']})" for p in sorted(ps, key=lambda p: p["file"])))
    R.append("")
empty = [p for p in PAGES if len((OUT / p["file"]).read_text(encoding="utf-8").strip().splitlines()) <= 1]
if empty:
    R.append("**官网上内容为空的页面**：" + "、".join(f"`{p['file']}`" for p in empty) + "（官方页面本身没有正文，不是抓取遗漏）")
    R.append("")
(OUT / "README.md").write_text("\n".join(R) + "\n", encoding="utf-8")

print("模块", len(order), "函数", sum(len(groups[k]) for k in order), "事件", len(EVENTS), "隐藏页面", len(hidden))
