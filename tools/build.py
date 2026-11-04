"""第二步：把抓下来的HTML转成Markdown，并提取函数与事件

用法: python -I build.py <下载目录> <输出目录>

产出（都在输出目录里）：
    pages/<与官网URL相同的路径>.md   每个页面的Markdown，站内链接改成本地相对链接
    wiki_index.json                 页面列表、每个函数的参数/返回值/说明/示例、每个事件的传参

只取页面正文 .vp-doc 一块。函数的识别规则：标题后紧跟一个以“参数及类型”开头的列表；
事件的识别规则：标题后紧跟一个含“事件名”的列表。官网改版导致识别数量骤降时，先查这两条。
"""
import json, re, sys, posixpath, urllib.parse
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString, Tag

SRC = Path(sys.argv[1])
OUT = Path(sys.argv[2])
PAGES = json.load(open(SRC / "pages.json", encoding="utf-8"))
CRAWL_DATE = json.load(open(SRC / "crawl_meta.json", encoding="utf-8"))["date"]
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
        body = "\n".join(lines).rstrip()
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
            return "#" * int(name[1]) + " " + t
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
    html = open(SRC / "raw" / (key[:-3] + ".html"), encoding="utf-8").read()
    soup = BeautifulSoup(html, "html.parser")
    title = clean(soup.title.get_text()) if soup.title else key
    doc = soup.select_one(".vp-doc")
    h1 = doc.find(["h1", "h2", "h3"])
    # 页面<title>有时只是站名，优先用正文一级标题
    if h1 is not None:
        t = re.sub(r"\s+", " ", clean(h1.get_text(" ", strip=True))).strip()
        if t:
            return doc, t
    return doc, title.split(" | ")[0]


apis, events, page_meta = [], [], []

for key, url in sorted(PAGES.items(), key=lambda kv: url_to_rel(kv[1])):
    rel = url_to_rel(url)
    doc, title = load_doc(key)
    conv = Conv(rel)
    md = conv.blocks(doc)
    md = re.sub(r"\n{3,}", "\n\n", md).strip()
    header = f"> 来源：<{SITE}{urllib.parse.quote(url)}>（抓取于 {CRAWL_DATE}）\n\n"
    dst = OUT / "pages" / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(header + md + "\n", encoding="utf-8")
    page_meta.append({"key": key, "url": SITE + url, "file": "pages/" + rel, "title": title})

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
    for h in doc.find_all(["h2", "h3"]):
        nxt = h.find_next_sibling()
        if nxt is None or nxt.name != "ul":
            continue
        txt = clean(nxt.get_text(" ", strip=True))
        hid = h.get("id", "")
        name = re.sub(r"\s+", " ", clean(h.get_text(" ", strip=True))).strip()
        if "参数及类型" in txt:
            fields = {"params": [], "returns": [], "note": ""}
            for li in nxt.find_all("li", recursive=False):
                head = clean(li.find(string=True, recursive=False) or "").strip()
                subs = li.find("ul")
                items = [re.sub(r"\s+", " ", clean(x.get_text(" ", strip=True))).replace(" :", ":") for x in subs.find_all("li", recursive=False)] if subs else []
                if head.startswith("参数及类型"):
                    fields["params"] = items or [re.sub(r"^参数及类型[:：]\s*", "", clean(li.get_text(" ", strip=True)))]
                elif head.startswith("返回值及类型"):
                    fields["returns"] = items or [re.sub(r"^返回值及类型[:：]\s*", "", clean(li.get_text(" ", strip=True)))]
                elif head.startswith("该方法的其他说明"):
                    fields["note"] = re.sub(r"^该方法的其他说明[:：]\s*", "", clean(li.get_text(" ", strip=True)))
            ex = nxt.find_next_sibling()
            example = conv.code(ex) if ex is not None and any(c.startswith("language-") for c in ex.get("class") or []) else ""
            apis.append({
                "page": "pages/" + rel, "pageTitle": title, "module": module, "name": name, "anchor": hid,
                "desc": summary.get(hid, ""), **fields, "example": example,
            })
        elif "事件名" in txt:
            ev = {"page": "pages/" + rel, "anchor": hid, "id": name}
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

json.dump({"crawlDate": CRAWL_DATE, "pages": page_meta, "functions": apis, "events": events},
          open(OUT / "wiki_index.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("页面", len(page_meta), "函数", len(apis), "事件", len(events))
from collections import Counter
print(Counter(a["page"] for a in apis).most_common())
print(Counter(e["page"] for e in events))
