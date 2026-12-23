"""一键更新：抓取官方Wiki -> 转成Markdown -> 生成索引 -> 生成VS Code插件

用法（在仓库根目录执行）：
    python tools/update_wiki.py              重新抓取并更新 wiki/ 和 extension/
    python tools/update_wiki.py --no-crawl   不联网，用上次下载的HTML重新生成

下载的原始HTML放在 .cache/download/，约 8MB，已被 .gitignore 排除，可以随时删掉。

生成时先写到临时目录，全部成功后才替换 wiki/ 下的旧结果。任何一步失败，旧结果原样保留。

只想重新打包插件、不动 wiki/ 时，直接运行 python tools/gen_extension.py 即可。
"""
import html, json, shutil, subprocess, sys, tempfile, zipfile
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
WIKI = ROOT / "wiki"
DOWNLOAD = ROOT / ".cache" / "download"

# wiki/ 下全部都是生成物，更新时整体替换
GENERATED = ["pages", "wiki_index.json", "README.md", "ApiIndex.md", "EventIndex.md"]
EXT = ROOT / "extension"
EXT_GENERATED = ["library", "library-strict", "data", "docs", "dist", "package.json"]


def run(script, *args):
    # 子进程沿用本进程的隔离模式：python -I 启动时，读下载内容的脚本也要隔离
    flags = ["-X", "utf8"] + (["-I"] if sys.flags.isolated else [])
    print(">>", script, flush=True)
    subprocess.run([sys.executable, *flags, str(TOOLS / script), *map(str, args)], check=True)


def validate(wiki, extension):
    """核对索引来源、组件定义、搜索索引及安装包，成功后才发布生成物。"""
    idx = json.loads((wiki / "wiki_index.json").read_text(encoding="utf-8"))
    if not idx["functions"] or not idx["events"]:
        raise ValueError("API 或事件解析结果为空")
    docs = {p["file"]: (wiki / p["file"]).read_text(encoding="utf-8") for p in idx["pages"]}
    for category in ("functions", "events", "components", "properties", "componentEnums"):
        for record in idx.get(category, []):
            for source in record.get("sources", [record]):
                anchor = html.escape(source["anchor"], quote=True)
                if f'<a id="{anchor}"></a>' not in docs[source["page"]]:
                    raise ValueError(f"文档锚点缺失：{source}")
    items = json.loads((extension / "data" / "api.json").read_text(encoding="utf-8"))["items"]
    for item in items:
        if item["visibility"] == "hidden" and item["kind"] == "function":
            module = item["label"].split(":")[0]
            definition = extension / "library-strict" / f"api_{module}.lua"
            if definition.exists() and "🔒 隐藏接口" not in definition.read_text(encoding="utf-8"):
                raise ValueError(f"隐藏接口缺少标注：{item['label']}")
    for variant in ("library", "library-strict"):
        for cmp in idx.get("components", []):
            if not (extension / variant / f"cmp_{cmp['module']}.lua").exists():
                raise ValueError(f"组件类型缺失：{cmp['module']}")
    packages = list((extension / "dist").glob("*.vsix"))
    if len(packages) != 1:
        raise ValueError("没有生成唯一的 VSIX 安装包")
    with zipfile.ZipFile(packages[0]) as package:
        if package.testzip() is not None:
            raise ValueError(f"安装包损坏：{packages[0].name}")
        required = {"extension.vsixmanifest", "extension/LICENSE.txt", "extension/package.json",
                    "extension/extension.js", "extension/data/api.json", "extension/docs/ApiIndex.md"}
        if not required.issubset(package.namelist()):
            raise ValueError("VSIX 缺少必要文件")
    print("文档锚点、组件类型和安装包校验通过", flush=True)


def publish(pairs, backup):
    """在同一文件系统移动生成物，若替换失败则恢复原文件。"""
    replaced = []
    try:
        for source, target in pairs:
            saved = backup / str(len(replaced))
            if target.exists():
                target.rename(saved)
            replaced.append((target, saved))
            source.rename(target)
    except Exception:
        for target, saved in reversed(replaced):
            if target.exists():
                target.rename(backup / (saved.name + "-failed"))
            if saved.exists():
                saved.rename(target)
        raise


def main():
    if "--no-crawl" not in sys.argv:
        run("crawl.py", DOWNLOAD)
    elif not (DOWNLOAD / "pages.json").exists():
        sys.exit("没有找到上次下载的结果，请去掉 --no-crawl 重新抓取")

    with tempfile.TemporaryDirectory(dir=DOWNLOAD.parent) as tmp:
        tmp = Path(tmp)
        staged_wiki = tmp / "wiki"
        staged_ext = tmp / "extension"
        staged_ext.mkdir()
        for name in ("package.json", "extension.js", "README.md", "CHANGELOG.md"):
            shutil.copy2(EXT / name, staged_ext / name)
        run("build.py", DOWNLOAD, staged_wiki)
        run("gendocs.py", DOWNLOAD, staged_wiki)
        run("gen_extension.py", "--wiki", staged_wiki, "--extension", staged_ext)
        validate(staged_wiki, staged_ext)
        WIKI.mkdir(exist_ok=True)
        backup = tmp / "backup"
        backup.mkdir()
        publish([(staged_wiki / name, WIKI / name) for name in GENERATED] +
                [(staged_ext / name, EXT / name) for name in EXT_GENERATED], backup)
    for vsix in (EXT / "dist").glob("*.vsix"):
        print("安装包", vsix, flush=True)
    print("更新完成", flush=True)


if __name__ == "__main__":
    main()
