#!/usr/bin/env python3
"""e-Gov 以外の公式ページから写した本文を、そのページと照合する。

対象は sources/ の type: Tax Circular / Public Notice（国税庁のページ）と、
frontmatter に x-jptax-page-check: true がある写し（例 衆議院のページの改正法附則）。

  python3 tools/check_circulars.py                 # 国税庁のページを取って照合（書き換えない）
  python3 tools/check_circulars.py --html DIR      # ネットに出ず、DIR/<ファイル名>.html と照合

照合の仕方: ページの HTML からタグを除いて本文だけにし、空白をすべて取り除く。
写しの本文も同じように空白を取り除き、その全体がページの本文にそのまま含まれていれば OK。
標準ライブラリのみ。
"""
import argparse, gzip, re, sys, urllib.request
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import regen

SOURCES = regen.ROOT / "sources"
SKIP = {"script", "style", "noscript"}


class TextOnly(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip += 1
        if tag == "img":  # ルビ代わりの画像（例「ほてん」）は alt を本文として扱う
            alt = dict(attrs).get("alt")
            if alt and not self.skip:
                self.parts.append(alt)

    def handle_endtag(self, tag):
        if tag in SKIP and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def squash(text: str) -> str:
    return re.sub(r"\s+", "", text)


def page_text(html: str) -> str:
    p = TextOnly()
    p.feed(html)
    return squash("".join(p.parts))


def decode(raw: bytes, header_charset: str | None = None) -> str:
    """HTTP ヘッダの charset、なければ meta の charset で読む。Shift_JIS は cp932 として読む。"""
    charset = header_charset
    if not charset:
        m = re.search(rb'charset=["\']?([A-Za-z0-9_-]+)', raw[:4096])
        charset = m.group(1).decode("ascii") if m else "utf-8"
    if charset.lower().replace("-", "_") in ("shift_jis", "sjis", "x_sjis"):
        charset = "cp932"  # 国税庁のページは Shift_JIS 宣言で、全角ダッシュなど cp932 の文字を含む
    return raw.decode(charset, errors="replace")


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "tax-okf-check/0.1"})
    with urllib.request.urlopen(req, timeout=60) as res:
        return decode(res.read(), res.headers.get_content_charset())


def saved_page(directory: Path, stem: str) -> bytes:
    """保存したページを読む。大きなページは gzip で <stem>.html.gz として置ける。"""
    gz = directory / f"{stem}.html.gz"
    if gz.exists():
        return gzip.decompress(gz.read_bytes())
    return (directory / f"{stem}.html").read_bytes()


def circulars():
    for p in sorted(SOURCES.glob("*.md")):
        md = p.read_text(encoding="utf-8")
        if ("\ntype: Tax Circular\n" not in md and "\ntype: Public Notice\n" not in md
                and "\nx-jptax-page-check: true\n" not in md):
            continue
        url = re.search(r'^resource:\s*"?([^"\n]+)"?', md, re.M).group(1)
        yield p, url, regen.extract_text(md) or ""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", type=Path, help="取得済み HTML のディレクトリ（<写しのファイル名>.html か .html.gz）")
    a = ap.parse_args()
    status = 0
    for path, url, text in circulars():
        html = decode(saved_page(a.html, path.stem)) if a.html else fetch(url)
        ok = squash(text) in page_text(html)
        print(("OK  " if ok else "DIFF") + f" {path.stem}  {url}")
        if not ok:
            status = 1
            body = page_text(html)
            for line in text.splitlines():
                if squash(line) and squash(line) not in body:
                    print(f"    ページに見つからない行: {line[:80]}")
    return status


if __name__ == "__main__":
    sys.exit(main())
