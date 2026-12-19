#!/usr/bin/env python3
"""e-Gov 以外の公式ページから写した本文を、そのページと照合する。

ページは HTML か PDF（PDF は pdftotext -raw で読む）。写しの ```text の塊はどれも
ページにそのまま含まれていなければならない。
対象は sources/ の type: Tax Circular / Public Notice / NTA Guidance（国税庁などのページ）と、
frontmatter に x-jptax-page-check: true がある写し（例 衆議院のページの改正法附則）。

  python3 tools/check_circulars.py                 # 国税庁のページを取って照合（書き換えない）
  python3 tools/check_circulars.py --html DIR      # ネットに出ず、DIR/<ファイル名>.html と照合

照合の仕方: ページの HTML からタグを除いて本文だけにし、空白をすべて取り除く。
写しの本文も同じように空白を取り除き、その全体がページの本文にそのまま含まれていれば OK。
標準ライブラリのみ。
"""
import argparse, gzip, re, subprocess, sys, tempfile, urllib.request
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


def fetch_raw(url: str) -> tuple[bytes, str | None]:
    req = urllib.request.Request(url, headers={"User-Agent": "tax-okf-check/0.1"})
    with urllib.request.urlopen(req, timeout=60) as res:
        return res.read(), res.headers.get_content_charset()


def fetch(url: str) -> str:
    raw, charset = fetch_raw(url)
    return decode(raw, charset)


def pdf_text(raw: bytes) -> str:
    """PDF の文字を pdftotext -raw で読み出し、空白を除く（縦書きの PDF は1字ずつ改行で出る）。"""
    with tempfile.TemporaryDirectory() as d:
        src = Path(d) / "page.pdf"
        src.write_bytes(raw)
        out = subprocess.run(["pdftotext", "-raw", str(src), "-"], check=True, capture_output=True).stdout
    return squash(out.decode("utf-8"))


def body_text(raw: bytes, charset: str | None = None) -> str:
    """ページ（HTML か PDF）の本文を、空白を除いた文字列にする。"""
    if raw[:5] == b"%PDF-":
        return pdf_text(raw)
    return page_text(decode(raw, charset))


def saved_page(directory: Path, stem: str) -> bytes:
    """保存したページを読む。<stem>.html、大きなページは <stem>.html.gz、PDF は <stem>.pdf。"""
    gz = directory / f"{stem}.html.gz"
    if gz.exists():
        return gzip.decompress(gz.read_bytes())
    pdf = directory / f"{stem}.pdf"
    if pdf.exists():
        return pdf.read_bytes()
    return (directory / f"{stem}.html").read_bytes()


def text_blocks(md: str) -> list[str]:
    """写しの中の ```text の塊をすべて返す（どれもページにそのまま含まれていなければならない）。"""
    return [b.strip("\n") for b in re.findall(r"```text\n(.*?)\n```", md, re.S)]


def circulars():
    for p in sorted(SOURCES.glob("*.md")):
        md = p.read_text(encoding="utf-8")
        if ("\ntype: Tax Circular\n" not in md and "\ntype: Public Notice\n" not in md
                and "\ntype: NTA Guidance\n" not in md
                and "\nx-jptax-page-check: true\n" not in md):
            continue
        url = re.search(r'^resource:\s*"?([^"\n]+)"?', md, re.M).group(1)
        yield p, url, "\n".join(text_blocks(md))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", type=Path, help="取得済み HTML のディレクトリ（<写しのファイル名>.html か .html.gz）")
    a = ap.parse_args()
    status = 0
    for path, url, _ in circulars():
        body = body_text(saved_page(a.html, path.stem)) if a.html else body_text(*fetch_raw(url))
        blocks = text_blocks(path.read_text(encoding="utf-8"))
        missing = [b for b in blocks if squash(b) not in body]
        ok = bool(blocks) and not missing
        print(("OK  " if ok else "DIFF") + f" {path.stem}  {url}")
        if not ok:
            status = 1
            for b in missing:
                for line in b.splitlines():
                    if squash(line) and squash(line) not in body:
                        print(f"    ページに見つからない行: {line[:80]}")
    return status


if __name__ == "__main__":
    sys.exit(main())
