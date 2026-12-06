#!/usr/bin/env python3
"""Build public/momo-city-offline.html from public/index.html.

The offline file is the same game with everything it needs inside one HTML file:
  - three.js r128 is inlined (no request to cdnjs.cloudflare.com),
  - the icons are inlined as data URIs,
  - the web manifest link is dropped (a single file has nothing next to it).
Only the Lexend font is still loaded from Google Fonts; without network access the
game falls back to the system font and keeps working.

Usage (from the repository root):
  python3 scripts/build_offline.py                    # downloads three.js r128 from cdnjs
  python3 scripts/build_offline.py path/to/three.min.js   # uses a local copy (r128)

Run it again after every change to public/index.html.
"""
import base64
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PUBLIC = ROOT / "public"
SRC = PUBLIC / "index.html"
OUT = PUBLIC / "momo-city-offline.html"
THREE_URL = "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"
THREE_TAG = f'<script src="{THREE_URL}"></script>'


def load_three() -> str:
    if len(sys.argv) > 1:
        return Path(sys.argv[1]).read_text(encoding="utf-8")
    print(f"Downloading {THREE_URL} ...")
    with urllib.request.urlopen(THREE_URL, timeout=60) as r:
        return r.read().decode("utf-8")


def data_uri(path: Path) -> str:
    if path.suffix == ".svg":
        svg = path.read_text(encoding="utf-8").replace("\n", "").replace('"', "'")
        return "data:image/svg+xml," + urllib.parse.quote(svg, safe=" /:=',;")
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode()


def main() -> None:
    html = SRC.read_text(encoding="utf-8")
    if html.count(THREE_TAG) != 1:
        sys.exit(f"Could not find exactly one three.js script tag in {SRC}")
    three = load_three()
    if not re.search(r'=\s*"128"', three):
        print("Warning: this does not look like three.js r128; the game is written for r128.")

    html = html.replace(THREE_TAG, "<script>/* three.js r128, MIT licence, https://threejs.org */\n"
                        + three.replace("</script", "<\\/script") + "\n</script>")

    # icons: file references -> inline data, so the single file shows its icon anywhere
    html = re.sub(r'(<link rel="(?:icon|apple-touch-icon)"[^>]*?href=")(icons/[^"]+)(")',
                  lambda m: m.group(1) + data_uri(PUBLIC / m.group(2)) + m.group(3), html)
    html = re.sub(r'\n?<link rel="manifest" href="[^"]*">', "", html)

    OUT.write_text(html, encoding="utf-8")
    print(f"Wrote {OUT.relative_to(ROOT)} ({OUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
