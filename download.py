"""按目录下载论文。用法：python3 download.py [01 02 ...]"""
import argparse
from pathlib import Path
import re
import shutil
from tempfile import NamedTemporaryFile
import time
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent / "papers"
ROW = re.compile(r"^\| \[([^]]+)\].*?\[PDF\]\((https://[^)]+)\)", re.M)


def entries(groups):
    for index in sorted(ROOT.glob("*-*/README.md")):
        folder = index.parent
        if groups and folder.name.split("-")[0] not in groups:
            continue
        for name, url in ROW.findall(index.read_text(encoding="utf-8")):
            filename = re.sub(r"[^A-Za-z0-9_-]+", "-", name).strip("-")
            yield folder / (filename + ".pdf"), url


def is_pdf(path):
    if not path.is_file() or path.stat().st_size < 1024:
        return False
    with path.open("rb") as stream:
        if stream.read(5) != b"%PDF-":
            return False
        stream.seek(-1024, 2)
        return b"%%EOF" in stream.read()


def download(path, url):
    if is_pdf(path):
        return "已有"
    if path.exists():
        raise ValueError("已有同名文件但不是完整 PDF，请先检查")
    for attempt in range(3):
        with NamedTemporaryFile(dir=path.parent, delete=False) as out:
            tmp = Path(out.name)
        try:
            req = Request(url, headers={"User-Agent": "VideoBench-PaperReader/1.0"})
            with urlopen(req, timeout=120) as response, tmp.open("wb") as out:
                shutil.copyfileobj(response, out)
            if not is_pdf(tmp):
                raise ValueError("未收到完整 PDF")
            tmp.replace(path)
            return "已保存"
        except (OSError, ValueError):
            if attempt == 2:
                raise
            time.sleep(5 * (attempt + 1))
        finally:
            if tmp.exists():
                tmp.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("groups", nargs="*", help="分类编号，默认下载全部")
    args = parser.parse_args()
    known = {p.parent.name.split("-")[0] for p in ROOT.glob("*-*/README.md")}
    if set(args.groups) - known:
        parser.error("可选分类 " + ", ".join(sorted(known)))
    jobs = list(entries(args.groups))
    if not jobs:
        parser.error("未找到论文索引，请保留仓库的 papers 目录")
    failures = 0
    for path, url in jobs:
        try:
            status = download(path, url)
            print(status, path.relative_to(ROOT))
            if status == "已保存":
                time.sleep(3)
        except (OSError, ValueError) as exc:
            print("失败", path.name, url, exc)
            failures += 1
    print(f"共 {len(jobs)} 篇，失败 {failures} 篇")
    return int(failures > 0)


if __name__ == "__main__":
    raise SystemExit(main())
