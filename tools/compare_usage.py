"""扫描一个 Lua 项目，列出它调用了哪些官方接口、哪些在官方文档里查不到

用法: python tools/compare_usage.py <Lua代码目录>

查不到的接口可能是未公开接口、已改名或拼写不同，引擎升级时最容易出问题。
结果只打印到控制台，不写文件。
"""
import json, re, sys
from collections import defaultdict
from pathlib import Path

if len(sys.argv) < 2:
    sys.exit(__doc__)

src_dir = Path(sys.argv[1])
index = Path(__file__).resolve().parent.parent / "wiki" / "wiki_index.json"
idx = json.load(open(index, encoding="utf-8"))

documented = defaultdict(dict)
page_visibility = {p["file"]: p.get("visibility", "unknown") for p in idx["pages"]}
for f in idx["functions"]:
    if f["module"]:
        name = f["name"].split(" ", 1)[0]
        documented[f["module"]][name] = f.get("visibility", page_visibility[f["page"]])
known_events = {e.get("event", ""): e.get("visibility", page_visibility[e["page"]]) for e in idx["events"]}
for cmp in idx.get("components", []):
    documented[cmp["module"]]

used = defaultdict(set)
used_events = set()
for p in src_dir.rglob("*.lua"):
    text = p.read_text(encoding="utf-8", errors="ignore")
    for mod, fn in re.findall(r"\b([A-Z][A-Za-z0-9_]*):([A-Za-z_]\w*)\s*\(", text):
        if mod in documented:
            used[mod].add(fn)
    for mod, fn in re.findall(r':GetComponent\s*\(\s*["\']([A-Za-z_]\w*)["\']\s*\)\s*:\s*([A-Za-z_]\w*)\s*\(', text):
        used[mod].add(fn)
    used_events.update(re.findall(r"\b((?:TriggerEvent|ObjectEvent)\.[A-Za-z0-9_]+)", text))

print(f"识别到 {len(used)} 个模块或组件的 {sum(len(v) for v in used.values())} 个函数调用、{len(used_events)} 个事件")

missing = {m: sorted(fs - documented[m].keys()) for m, fs in sorted(used.items()) if fs - documented[m].keys()}
missing_events = sorted(used_events - known_events.keys())

if not missing and not missing_events:
    print("全部能在官方文档中找到")
for m, fs in missing.items():
    print(f"文档里查不到的函数  {m}: {', '.join(fs)}")
if missing_events:
    print(f"文档里查不到的事件  {', '.join(missing_events)}")
for m, fs in sorted(used.items()):
    for fn in sorted(fs & documented[m].keys()):
        visibility = documented[m][fn]
        if visibility == "hidden":
            print(f"🔒 隐藏接口，调用需验证  {m}:{fn}")
        elif visibility in ("linked", "navigation", "unknown"):
            print(f"非侧栏或入口未核实的接口  {m}:{fn}")
for name in sorted(used_events & known_events.keys()):
    if known_events[name] == "hidden":
        print(f"🔒 隐藏事件，调用需验证  {name}")
