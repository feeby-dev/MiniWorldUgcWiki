"""一键更新：抓取官方Wiki -> 转成Markdown -> 生成索引 -> 生成VS Code插件

用法（在仓库根目录执行）：
    python tools/update_wiki.py              重新抓取并更新 wiki/ 和 extension/
    python tools/update_wiki.py --no-crawl   不联网，用上次下载的HTML重新生成

下载的原始HTML放在 .cache/download/，约 8MB，已被 .gitignore 排除，可以随时删掉。

生成时先写到临时目录，全部成功后才替换 wiki/ 下的旧结果。任何一步失败，旧结果原样保留。

只想重新打包插件、不动 wiki/ 时，直接运行 python tools/gen_extension.py 即可。
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
WIKI = ROOT / "wiki"
DOWNLOAD = ROOT / ".cache" / "download"

# wiki/ 下全部都是生成物，更新时整体替换
GENERATED = ["pages", "wiki_index.json", "README.md", "ApiIndex.md", "EventIndex.md"]


def run(script, *args):
    # 子进程沿用本进程的隔离模式：python -I 启动时，读下载内容的脚本也要隔离
    flags = ["-X", "utf8"] + (["-I"] if sys.flags.isolated else [])
    print(">>", script, flush=True)
    subprocess.run([sys.executable, *flags, str(TOOLS / script), *map(str, args)], check=True)


def main():
    if "--no-crawl" not in sys.argv:
        run("crawl.py", DOWNLOAD)
    elif not (DOWNLOAD / "pages.json").exists():
        sys.exit("没有找到上次下载的结果，请去掉 --no-crawl 重新抓取")

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        run("build.py", DOWNLOAD, tmp)
        run("gendocs.py", DOWNLOAD, tmp)

        WIKI.mkdir(exist_ok=True)
        for name in GENERATED:
            old = WIKI / name
            if old.is_dir():
                shutil.rmtree(old)
            elif old.exists():
                old.unlink()
            src = tmp / name
            if src.is_dir():
                shutil.copytree(src, old)
            else:
                shutil.copy2(src, old)

    run("gen_extension.py")
    print("更新完成", flush=True)


if __name__ == "__main__":
    main()
