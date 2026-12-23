"""第一步：抓取迷你世界UGC3.0脚本Wiki（VitePress静态站）的全部页面HTML

用法: python -I crawl.py <下载目录>

产出（都在下载目录里）：
    raw/<页面键>.html   每个页面的原始HTML，页面键形如 apis_actor
    hashmap.json        站点内置的页面清单（__VP_HASH_MAP__），是“一共有哪些页面”的权威来源
    pages.json          页面键 -> 实际URL路径
    crawl_meta.json     抓取日期

找页面分三步：
    1. 从首页取出 __VP_HASH_MAP__，得到全部页面的键。键是全小写的，例如 apis_api.md；
    2. 从首页起顺着站内链接逐页抓取，链接里的路径大小写是准的；
    3. 没有任何链接指向的页面，只能按键猜路径。官网URL区分大小写，猜不中的写进下面的
       KNOWN_PATHS。脚本结束时会列出仍未取到的页面，照着补进去重跑即可。
"""
import datetime, json, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
from bs4 import BeautifulSoup

BASE = "https://dev-wiki.mini1.cn"
ROOT = "/ugc-wiki/"
DELAY = 0.3          # 两次请求之间的间隔（秒），别给官网添堵

# 链接里找不到、大小写又猜不出来的页面，键 -> 实际路径
KNOWN_PATHS = {
    "data_files_devuianimation.md": "/ugc-wiki/data_files/DevUIAnimation.html",
    "data_files_devuiresource.md": "/ugc-wiki/data_files/DevUIResource.html",
    "quickin_componentinstruction.md": "/ugc-wiki/quickin/ComponentInstruction.html",
}


def fetch(path):
    url = BASE + urllib.parse.quote(path, safe="/%#?=&")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def key_of(path):
    """/ugc-wiki/apis/API.html -> apis_api.md，与 __VP_HASH_MAP__ 的键对齐"""
    p = urllib.parse.unquote(path)[len(ROOT):]
    if p in ("", "index.html"):
        return "index.md"
    return p.replace(".html", ".md").replace("/", "_").lower()


def is_fallback(html, key):
    """站点对不存在的路径有时返回首页而不是404，要认出来"""
    return key != "index.md" and "<title>首页 |" in html


def fetch_page(path, key):
    html = fetch(path)
    if is_fallback(html, key) or not BeautifulSoup(html, "html.parser").select_one(".vp-doc"):
        raise ValueError("目标地址没有返回有效的文档正文")
    return html


def links(html, path):
    """发现绝对、相对、带锚点的站内 HTML 链接，去掉查询参数和锚点。"""
    for a in BeautifulSoup(html, "html.parser").select("a[href]"):
        url = urllib.parse.urlsplit(urllib.parse.urljoin(BASE + path, a["href"]))
        if url.netloc == urllib.parse.urlsplit(BASE).netloc:
            target = urllib.parse.unquote(url.path)
            if target.startswith(ROOT) and (target.endswith(".html") or target == ROOT):
                yield target


def read_hashmap(home_html):
    i = home_html.index("__VP_HASH_MAP__")
    i = home_html.index("JSON.parse(", i) + len("JSON.parse(")
    raw = json.JSONDecoder().raw_decode(home_html[i:])[0]
    return json.loads(raw)


def guesses(key, folders):
    """按键猜路径，文件名试全小写与首字母大写

    键里目录与文件名都用下划线连接，目录名本身也可能带下划线（如 data_files），
    所以每个下划线都可能是分界。已知目录排在前面，其余分法依次再试：有的目录
    （如 cmpapis）下所有页面都没有链接指向，事先无从得知
    """
    name = key[:-3]
    parts = name.split("_")
    splits = [("_".join(parts[:i]), "_".join(parts[i:])) for i in range(1, len(parts))]
    splits.sort(key=lambda s: s[0] not in folders)
    out = []
    for folder, base in splits:
        for v in (base, base[:1].upper() + base[1:]):
            out.append(f"{ROOT}{folder}/{v}.html")
    return out


def main():
    out = Path(sys.argv[1])
    raw = out / "raw"
    raw.mkdir(parents=True, exist_ok=True)

    home = fetch_page(ROOT, "index.md")
    hashmap = read_hashmap(home)
    json.dump(hashmap, open(out / "hashmap.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"站点页面清单共 {len(hashmap)} 页", flush=True)

    pages = {}

    def save(key, path, html):
        pages[key] = path
        (raw / (key[:-3] + ".html")).write_text(html, encoding="utf-8")

    # 顺着链接爬
    seen, queue = set(), [ROOT]
    while queue:
        path = queue.pop(0)
        if path in seen:
            continue
        seen.add(path)
        key = key_of(path)
        if key not in hashmap or key in pages:
            continue
        try:
            html = home if path == ROOT else fetch_page(path, key)
        except Exception as e:
            print("  失败", path, e, flush=True)
            continue
        finally:
            if path != ROOT:
                time.sleep(DELAY)
        save(key, path, html)
        print(f"  [{len(pages)}] {path}", flush=True)
        for href in links(html, path):
            if href not in seen:
                queue.append(href)

    # 没有链接指向的页面
    folders = {p.strip("/").split("/")[1] for p in pages.values() if p.count("/") >= 3}
    for key in sorted(set(hashmap) - set(pages)):
        cands = ([KNOWN_PATHS[key]] if key in KNOWN_PATHS else []) + guesses(key, folders)
        for cand in dict.fromkeys(cands):
            try:
                html = fetch_page(cand, key)
            except (urllib.error.URLError, ValueError):
                continue
            finally:
                time.sleep(DELAY)
            save(key, cand, html)
            print(f"  补抓 {key} -> {cand}", flush=True)
            break

    json.dump(pages, open(out / "pages.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump({"date": datetime.date.today().isoformat()},
              open(out / "crawl_meta.json", "w", encoding="utf-8"))

    missing = sorted(set(hashmap) - set(pages))
    print(f"完成：{len(pages)} / {len(hashmap)} 页", flush=True)
    if missing:
        print("以下页面未取到，请在浏览器里找到它们的实际URL，补进 KNOWN_PATHS 后重跑：", flush=True)
        for k in missing:
            print("  ", k, flush=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
