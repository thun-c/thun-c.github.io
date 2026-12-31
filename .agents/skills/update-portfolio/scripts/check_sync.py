#!/usr/bin/env python3
"""index.html が portforio.md と template.html からの生成結果と一致するか調べる。

ファイルは書き換えない。一致すれば終了コード0、ずれていれば差分を出して1。
"""
import difflib
import os
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
os.chdir(ROOT)
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT))

from generate_portfolio import parse_markdown, render_html  # noqa: E402

with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp) / "index.html"
    render_html(parse_markdown("portforio/portforio.md"), "template.html", str(out))
    expected = out.read_text(encoding="utf-8")

actual = Path("index.html").read_text(encoding="utf-8")
if actual == expected:
    print("OK: index.html は生成結果と一致しています")
    sys.exit(0)

sys.stdout.writelines(difflib.unified_diff(
    actual.splitlines(True), expected.splitlines(True),
    "index.html (現在)", "index.html (生成した場合)"))
print("\nNG: index.html が生成結果とずれています")
sys.exit(1)
