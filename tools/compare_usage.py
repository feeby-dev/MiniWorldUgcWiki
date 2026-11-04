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

documented = defaultdict(set)
for f in idx["functions"]:
    if f["module"]:
        documented[f["module"]].add(f["name"])
known_events = {e.get("event", "") for e in idx["events"]}

used = defaultdict(set)
used_events = set()
for p in src_dir.rglob("*.lua"):
    text = p.read_text(encoding="utf-8", errors="ignore")
    for mod, fn in re.findall(r"\b([A-Z][A-Za-z]+):([A-Z][A-Za-z0-9_]*)\s*\(", text):
        if mod in documented:
            used[mod].add(fn)
    used_events.update(re.findall(r"\b((?:TriggerEvent|ObjectEvent)\.[A-Za-z0-9_]+)", text))

print(f"调用了 {len(used)} 个官方模块的 {sum(len(v) for v in used.values())} 个函数、{len(used_events)} 个事件")

missing = {m: sorted(fs - documented[m]) for m, fs in sorted(used.items()) if fs - documented[m]}
missing_events = sorted(used_events - known_events)

if not missing and not missing_events:
    print("全部能在官方文档中找到")
for m, fs in missing.items():
    print(f"文档里查不到的函数  {m}: {', '.join(fs)}")
if missing_events:
    print(f"文档里查不到的事件  {', '.join(missing_events)}")
