"""第二步：把抓下来的HTML转成Markdown，并提取函数与事件

用法: python -I build.py <下载目录> <输出目录>

产出（都在输出目录里）：
    pages/<与官网URL相同的路径>.md   每个页面的Markdown，站内链接改成本地相对链接
    wiki_index.json                 页面列表、每个函数的参数/返回值/说明/示例、每个事件的传参

只取页面正文 .vp-doc 一块。函数的识别规则：标题后紧跟一个以“参数及类型”开头的列表；
事件的识别规则：标题后紧跟一个含“事件名”的列表。官网改版导致识别数量骤降时，先查这两条。
"""
import html, json, re, sys, posixpath, urllib.parse
from collections import Counter
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString, Tag

SRC = Path(sys.argv[1])
OUT = Path(sys.argv[2])
PAGES = json.load(open(SRC / "pages.json", encoding="utf-8"))
CRAWL_DATE = json.load(open(SRC / "crawl_meta.json", encoding="utf-8"))["date"]
HASHMAP = json.load(open(SRC / "hashmap.json", encoding="utf-8"))
if set(PAGES) != set(HASHMAP):
    sys.exit("下载页面与官网清单不一致，请重新抓取")
SITE = "https://dev-wiki.mini1.cn"
ZW = "\u200b\ufeff"     # 零宽空格与BOM，VitePress会在标题末尾插入


def clean(s):
    for c in ZW:
        s = s.replace(c, "")
    return s


def url_to_rel(url_path):
    """/ugc-wiki/apis/actor.html -> apis/actor.md"""
    p = urllib.parse.unquote(url_path)[len("/ugc-wiki/"):]
    if p in ("", "index.html"):
        return "index.md"
    return p[:-5] + ".md" if p.endswith(".html") else p


# 小写键 -> 实际路径，用于修正站内大小写不一的链接
LOWER = {url_to_rel(v).lower(): url_to_rel(v) for v in PAGES.values()}

# 只从用户可见的导航和正文链接判断入口；抓取时猜出的 URL 不算公开入口。
SOUPS = {key: BeautifulSoup((SRC / "raw" / (key[:-3] + ".html")).read_text(encoding="utf-8"), "html.parser")
         for key in PAGES}
BY_PATH = {urllib.parse.unquote(path).lower(): key for key, path in PAGES.items()}
VISIBILITY = {key: "hidden" for key in PAGES}
LINKED_FROM = {}


def linked_keys(soup, selector, path):
    for a in soup.select(selector):
        # 标题自身的锚点、显式隐藏的链接不属于入口。
        if a.get("href", "").startswith("#") or a.find_parent(attrs={"hidden": True}) or a.has_attr("hidden"):
            continue
        url = urllib.parse.urlsplit(urllib.parse.urljoin(SITE + path, a["href"]))
        if url.hostname != urllib.parse.urlsplit(SITE).hostname:
            continue
        key = BY_PATH.get(urllib.parse.unquote(url.path).lower())
        if key:
            yield key


for key in linked_keys(SOUPS["index.md"], ".VPNav a[href]", PAGES["index.md"]):
    VISIBILITY[key] = "navigation"
for key in linked_keys(SOUPS["index.md"], ".VPSidebar a[href]", PAGES["index.md"]):
    VISIBILITY[key] = "sidebar"
VISIBILITY["index.md"] = "sidebar"
queue = [key for key in PAGES if VISIBILITY[key] != "hidden"]
for key in queue:
    for target in linked_keys(SOUPS[key], ".vp-doc a[href]", PAGES[key]):
        if VISIBILITY[target] == "hidden":
            VISIBILITY[target] = "linked"
            LINKED_FROM[target] = key
            queue.append(target)

VISIBILITY_TEXT = {
    "sidebar": "官网侧栏可达",
    "navigation": "官网顶部导航可达（未列入侧栏）",
    "linked": "官网正文链接可达（未列入侧栏）",
    "hidden": "🔒 隐藏页面：未发现从官网公开入口可达的链接，接口可用性需自行验证",
}


class Conv:
    def __init__(self, page_rel):
        self.page_rel = page_rel
        self.page_dir = posixpath.dirname(page_rel)

    # ---------- 链接 ----------
    def link(self, href):
        if not href:
            return href
        if href.startswith("#"):
            return href
        # 指向本站的绝对链接也改成本地相对链接
        for prefix in (SITE, "http://dev-wiki.mini1.cn", "https://dev-wiki-beta.mini1.cn"):
            if href.startswith(prefix + "/ugc-wiki/"):
                href = href[len(prefix):]
        if href.startswith("http"):
            return href
        path, _, frag = href.partition("#")
        if path.startswith("/ugc-wiki/"):
            target = url_to_rel(path)
        else:
            target = posixpath.normpath(posixpath.join(self.page_dir, urllib.parse.unquote(path)))
            if target.endswith(".html"):
                target = target[:-5] + ".md"
        target = LOWER.get(target.lower(), target)
        rel = posixpath.relpath(target, self.page_dir or ".")
        return rel + ("#" + frag if frag else "")

    # ---------- 行内 ----------
    def inline(self, node):
        if isinstance(node, NavigableString):
            return clean(str(node)).replace("\n", " ")
        if not isinstance(node, Tag):
            return ""
        cls = node.get("class") or []
        if "header-anchor" in cls:
            return ""
        name = node.name
        inner = lambda: "".join(self.inline(c) for c in node.children)
        if name in ("strong", "b"):
            t = inner().strip()
            return f"**{t}**" if t else ""
        if name in ("em", "i"):
            t = inner().strip()
            return f"*{t}*" if t else ""
        if name == "code":
            t = clean(node.get_text())
            return f"`{t}`" if "`" not in t else f"`` {t} ``"
        if name == "a":
            t = inner().strip()
            href = self.link(node.get("href"))
            return f"[{t}]({href})" if href and t else t
        if name == "img":
            return f"![{node.get('alt', '')}]({node.get('src', '')})"
        if name == "br":
            return "<br>"
        if name in ("sup", "sub", "span", "font", "u", "s", "del", "mark", "small", "label"):
            return inner()
        # 行内里遇到块元素，退化成纯文本
        return " ".join(self.block(node).split("\n")).strip()

    # ---------- 块 ----------
    def table(self, node):
        rows = []
        for tr in node.find_all("tr"):
            cells = []
            for c in tr.find_all(["th", "td"], recursive=False):
                t = "".join(self.inline(x) for x in c.children).strip().replace("|", "\\|")
                cells.append(t or " ")
            if cells:
                rows.append(cells)
        if not rows:
            return ""
        w = max(len(r) for r in rows)
        rows = [r + [" "] * (w - len(r)) for r in rows]
        out = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * w]
        out += ["| " + " | ".join(r) + " |" for r in rows[1:]]
        return "\n".join(out)

    def code(self, node):
        lang = ""
        sp = node.select_one("span.lang")
        if sp:
            lang = sp.get_text(strip=True)
        else:
            for c in node.get("class") or []:
                if c.startswith("language-"):
                    lang = c[9:]
        pre = node.find("pre") or node
        lines = [clean(l.get_text()) for l in pre.select("span.line")] or clean(pre.get_text()).split("\n")
        body = "\n".join(line.rstrip() for line in lines).rstrip()
        fence = "````" if "```" in body else "```"
        return f"{fence}{lang}\n{body}\n{fence}"

    def lst(self, node, depth=0):
        ordered = node.name == "ol"
        out = []
        for i, li in enumerate(node.find_all("li", recursive=False), 1):
            mark = f"{i}." if ordered else "-"
            pad = "  " * depth
            text, subs = [], []
            for c in li.children:
                if isinstance(c, Tag) and c.name in ("ul", "ol"):
                    subs.append(self.lst(c, depth + 1))
                elif isinstance(c, Tag) and (c.name in ("table", "pre", "p", "blockquote") or "language-" in " ".join(c.get("class") or []) or "custom-block" in (c.get("class") or [])):
                    blk = self.block(c)
                    if c.name == "p" and not subs:
                        text.append(blk)
                    else:
                        subs.append("\n".join((pad + "  " + l) if l else "" for l in blk.split("\n")))
                else:
                    text.append(self.inline(c))
            line = re.sub(r"[ \t]+", " ", "".join(text)).strip()
            out.append(f"{pad}{mark} {line}".rstrip())
            for s in subs:
                out.append(s)
        return "\n".join(out)

    def block(self, node):
        if isinstance(node, NavigableString):
            t = clean(str(node)).strip()
            return t
        if not isinstance(node, Tag):
            return ""
        name = node.name
        cls = node.get("class") or []
        if name in ("script", "style", "button") or "header-anchor" in cls:
            return ""
        if re.fullmatch(r"h[1-6]", name):
            t = re.sub(r"\s+", " ", "".join(self.inline(c) for c in node.children)).strip()
            # 保留 VitePress 的真实锚点，尤其是新版组件的带前缀方法名和重复标题。
            anchor = f'<a id="{html.escape(node["id"], quote=True)}"></a>\n' if node.get("id") else ""
            return anchor + "#" * int(name[1]) + " " + t
        if name == "p":
            return re.sub(r"[ \t]+", " ", "".join(self.inline(c) for c in node.children)).strip()
        if name in ("ul", "ol"):
            return self.lst(node)
        if name == "table":
            return self.table(node)
        if name == "pre" or any(c.startswith("language-") for c in cls):
            return self.code(node)
        if name == "hr":
            return "---"
        if name == "blockquote":
            inner = self.blocks(node)
            return "\n".join("> " + l if l else ">" for l in inner.split("\n"))
        if "custom-block" in cls or name == "details":
            title_el = node.find(class_="custom-block-title") or node.find("summary")
            title = clean(title_el.get_text(" ", strip=True)) if title_el else ""
            if title_el:
                title_el.extract()
            kind = next((c for c in cls if c in ("tip", "info", "warning", "danger", "details", "note")), "note")
            inner = self.blocks(node)
            head = f"> **{title or kind.upper()}**"
            return head + "\n" + "\n".join("> " + l if l else ">" for l in inner.split("\n"))
        if name == "img":
            return self.inline(node)
        return self.blocks(node)

    def blocks(self, node):
        parts = []
        buf = []
        for c in node.children:
            if isinstance(c, Tag) and c.name in ("a", "strong", "b", "em", "code", "span", "img", "br", "i"):
                buf.append(self.inline(c))
                continue
            if isinstance(c, NavigableString):
                if clean(str(c)).strip():
                    buf.append(clean(str(c)))
                continue
            if buf:
                t = "".join(buf).strip()
                if t:
                    parts.append(t)
                buf = []
            b = self.block(c)
            if b.strip():
                parts.append(b)
        if buf and "".join(buf).strip():
            parts.append("".join(buf).strip())
        return "\n\n".join(parts)


# ---------------------------------------------------------------- 页面转换
def load_doc(key):
    soup = SOUPS[key]
    title = clean(soup.title.get_text()) if soup.title else key
    doc = soup.select_one(".vp-doc")
    if doc is None:
        raise ValueError(f"{key} 缺少文档正文")
    h1 = doc.find(["h1", "h2", "h3"])
    # 页面<title>有时只是站名，优先用正文一级标题
    if h1 is not None:
        t = re.sub(r"\s+", " ", clean(h1.get_text(" ", strip=True))).strip()
        if t:
            return doc, t
    return doc, title.split(" | ")[0]


apis, events, page_meta = [], [], []
components, properties, component_enums = [], [], []
common_members = []


def heading_text(h):
    return re.sub(r"\s+", " ", clean(h.get_text(" ", strip=True))).strip()


def table_rows(table):
    return [[clean(td.get_text(" ", strip=True)) for td in tr.find_all("td")]
            for tr in table.find_all("tr") if tr.find("td")]


def component_sections(doc, meta):
    """新版组件文档：h2 是组件，h3 是属性或方法，h4 是枚举。"""
    expected = {}
    for table in doc.find_all("table"):
        heads = [th.get_text(strip=True) for th in table.find_all("th")]
        if heads == ["组件", "标识", "专用函数数", "公开属性数"]:
            expected.update({row[1]: (int(row[2]), int(row[3])) for row in table_rows(table)})
    for h in doc.select("h2[id^=component-]"):
        code = h.find("code")
        if not code:
            if h.get("id") == "component-common":
                for row in table_rows(h.find_next_sibling("table")):
                    common_members.append(dict(meta, module="Component", name=row[0], desc=row[1],
                                               anchor=h["id"]))
            continue
        module = code.get_text(strip=True)
        base = dict(meta, module=module, moduleTitle=heading_text(h))
        components.append(dict(base, name=module, anchor=h["id"]))
        for n in h.find_next_siblings():
            if n.name in ("h1", "h2"):
                break
            nxt = n.find_next_sibling()
            if n.name == "h3" and heading_text(n) == "公开属性" and nxt and nxt.name == "table":
                for name, typ, access, default, desc in table_rows(nxt):
                    prop = dict(base, name=name, type=typ, access=access, default=default,
                                desc=desc, anchor=n["id"])
                    if "面板隐藏" in desc or "面板中隐藏" in desc:
                        prop["editorHidden"] = True
                    properties.append(prop)
            elif n.name == "h4":
                local = bool(nxt and nxt.name == "p" and "局部作用域" in nxt.get_text())
                table = nxt.find_next_sibling() if local else nxt
                if table and table.name == "table":
                    component_enums.append(dict(base, name=heading_text(n), anchor=n["id"], local=local,
                                                members=[{"name": row[0], "desc": row[1]} for row in table_rows(table)]))
    return expected

for key, url in sorted(PAGES.items(), key=lambda kv: url_to_rel(kv[1])):
    rel = url_to_rel(url)
    doc, title = load_doc(key)
    visibility = VISIBILITY[key]
    meta = {"page": "pages/" + rel, "pageTitle": title, "visibility": visibility}
    expected = component_sections(doc, meta) if rel.startswith("cmpapis/") else {}
    conv = Conv(rel)
    md = conv.blocks(doc)
    md = re.sub(r"\n{3,}", "\n\n", md).strip()
    header = f"> 来源：<{SITE}{urllib.parse.quote(url)}>（抓取于 {CRAWL_DATE}）\n> 可见性：{VISIBILITY_TEXT[visibility]}\n\n"
    dst = OUT / "pages" / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(header + md + "\n", encoding="utf-8")
    page = {"key": key, "url": SITE + url, "file": "pages/" + rel, "title": title, "visibility": visibility}
    if key in LINKED_FROM:
        page["linkedFrom"] = "pages/" + url_to_rel(PAGES[LINKED_FROM[key]])
    page_meta.append(page)

    # ---- 函数：标题后紧跟“参数及类型”列表 ----
    h1 = doc.find(["h1", "h2", "h3"])
    module = ""
    if h1 is not None and h1.find("code"):
        module = clean(h1.find("code").get_text()).strip()
    if not module and h1 is not None:
        m = re.search(r"([A-Za-z_][A-Za-z0-9_]+)\s*$", clean(h1.get_text(" ", strip=True)).replace("​", ""))
        module = m.group(1) if m else ""
    summary = {}
    for t in doc.find_all("table"):
        heads = [clean(th.get_text(strip=True)) for th in t.find_all("th")]
        if "函数名" in heads and "函数描述" in heads:
            for tr in t.find_all("tr"):
                a = tr.find("a")
                tds = tr.find_all("td")
                if a and a.get("href", "").startswith("#") and len(tds) >= 3:
                    summary[urllib.parse.unquote(a["href"][1:])] = clean(tds[2].get_text(" ", strip=True))
    found = Counter()
    for h in doc.find_all(["h2", "h3", "h4"]):
        nxt = h.find_next_sibling()
        if nxt is None or nxt.name != "ul":
            continue
        txt = clean(nxt.get_text(" ", strip=True))
        hid = h.get("id", "")
        name = re.sub(r"\s+", " ", clean(h.get_text(" ", strip=True))).strip()
        if "参数及类型" in txt:
            owner, module_title = module, title
            if expected:
                section = h.find_previous("h2")
                code = section.find("code") if section else None
                if not code:
                    raise ValueError(f"{rel}#{hid} 无法识别所属组件")
                owner, module_title = code.get_text(strip=True), heading_text(section)
                found[owner] += 1
            fields = {"params": [], "returns": [], "note": ""}
            for li in nxt.find_all("li", recursive=False):
                head = clean(li.get_text(" ", strip=True)).strip()
                subs = li.find("ul")
                items = [re.sub(r"\s+", " ", clean(x.get_text(" ", strip=True))).replace(" :", ":") for x in subs.find_all("li", recursive=False)] if subs else []
                if head.startswith("参数及类型"):
                    fields["params"] = items or [re.sub(r"^参数及类型[:：]\s*", "", clean(li.get_text(" ", strip=True)))]
                elif head.startswith("返回值及类型"):
                    fields["returns"] = items or [re.sub(r"^返回值及类型[:：]\s*", "", clean(li.get_text(" ", strip=True)))]
                elif head.startswith(("该方法的其他说明", "返回说明", "该方法的主要作用")):
                    note = re.sub(r"^该方法的其他说明[:：]\s*", "", head)
                    fields["note"] += ("\n" if fields["note"] else "") + note
            ex = nxt.find_next_sibling()
            example = conv.code(ex) if ex is not None and any(c.startswith("language-") for c in ex.get("class") or []) else ""
            apis.append({
                **meta, "module": owner, "moduleTitle": module_title, "name": name, "anchor": hid,
                "desc": summary.get(hid, ""), **fields, "example": example,
            })
        elif "事件名" in txt:
            ev = {**meta, "anchor": hid, "id": name}
            for li in nxt.find_all("li", recursive=False):
                t = clean(li.get_text(" ", strip=True))
                if t.startswith("事件描述"):
                    ev["desc"] = re.sub(r"^事件描述[:：]\s*", "", t)
                elif t.startswith("事件名"):
                    ev["event"] = re.sub(r"^事件名[:：]\s*", "", t)
                elif t.startswith("事件传参"):
                    tb = li.find("table")
                    if tb:
                        ev["params"] = [" ".join(clean(td.get_text(" ", strip=True)) for td in tr.find_all("td")) for tr in tb.find_all("tr") if tr.find("td")]
                    else:
                        ev["params"] = [re.sub(r"^事件传参[:：]\s*", "", t)]
            # 事件所属分组取最近的上一个 h2
            g = h.find_previous("h2")
            ev["group"] = re.sub(r"\s+", " ", clean(g.get_text(" ", strip=True))).strip() if g else ""
            events.append(ev)
    if expected:
        prop_counts = Counter(p["module"] for p in properties if p["page"] == meta["page"])
        actual = {c["module"]: (found[c["module"]], prop_counts[c["module"]])
                  for c in components if c["page"] == meta["page"]}
        if expected != actual:
            raise ValueError(f"{rel} 组件汇总表与解析数量不一致：{expected} != {actual}")


def merge_components(records, key_fields):
    """同一组件在多个对象页重复出现时，以最易访问的来源为主，保留其他来源的锚点。"""
    rank = {"sidebar": 0, "navigation": 1, "linked": 2, "hidden": 3}
    merged = {}
    for record in sorted(records, key=lambda r: rank[r["visibility"]]):
        key = tuple(record[k] for k in key_fields)
        source = {k: record[k] for k in ("page", "anchor", "visibility")}
        if key in merged:
            merged[key]["sources"].append(source)
            # 不静默丢弃同名方法的不同签名或对象特有的属性声明。
            fields = ("params", "returns", "type", "access", "default", "members")
            if any(record.get(field) != merged[key].get(field) for field in fields):
                print(f"注意：{key} 在 {record['page']} 的声明与主来源不同，请核对原文", flush=True)
                merged[key].setdefault("variants", []).append(record)
        else:
            merged[key] = dict(record, sources=[source])
    return list(merged.values())


components = merge_components(components, ("module",))
properties = merge_components(properties, ("module", "name"))
component_enums = merge_components(component_enums, ("module", "name"))
common_members = merge_components(common_members, ("name",))
component_apis = [f for f in apis if f["page"].startswith("pages/cmpapis/")]
apis = [f for f in apis if not f["page"].startswith("pages/cmpapis/")] + merge_components(component_apis, ("module", "name"))
# 通用成员表的重复方法优先保留已有的完整签名。表中没有给出的参数/返回类型保持未知。
common_names = {f["name"] for f in apis if f["page"].endswith("/componentapi.md")}
for member in common_members:
    m = re.fullmatch(r"([A-Za-z_]\w*)\((.*?)\)", member["name"])
    if m and m.group(1) not in common_names:
        params = [p.strip() + ": any" for p in m.group(2).split(",") if p.strip()]
        apis.append(dict(member, name=m.group(1), params=params, returns=[], note="",
                         example="", moduleTitle="通用组件接口", common=True))
    elif not m:
        properties.append(dict(member, type="Component", access="只读", default="未声明",
                               moduleTitle="通用组件接口", common=True))

json.dump({"crawlDate": CRAWL_DATE, "pages": page_meta, "functions": apis, "events": events,
           "components": components, "properties": properties, "componentEnums": component_enums,
           "componentCommon": common_members},
          open(OUT / "wiki_index.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("页面", len(page_meta), "函数", len(apis), "事件", len(events))
print(Counter(a["page"] for a in apis).most_common())
print(Counter(e["page"] for e in events))
