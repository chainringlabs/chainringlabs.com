#!/usr/bin/env python3
"""Check the site before it is published.

- Every local file the HTML and CSS refer to exists.
- No HTML page carries inline script or style. The Content-Security-Policy in
  site/_headers allows scripts and styles only from files on this site, so a browser
  would silently ignore anything inline.
"""

import re
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
HTML_REF = re.compile(r'(?:href|src|data-src)="([^"#]+)"')
CSS_REF = re.compile(r'url\("([^"]+)"\)')
EXTERNAL = ("http://", "https://", "mailto:")
INLINE = {
    "inline <script>": re.compile(r"<script(?![^>]*\bsrc=)[^>]*>", re.IGNORECASE),
    "<style> element": re.compile(r"<style\b", re.IGNORECASE),
    "style attribute": re.compile(r"<[^>]*\sstyle=", re.IGNORECASE),
    "event-handler attribute": re.compile(r"<[^>]*\son[a-z]+=", re.IGNORECASE),
}


def local_refs(path: Path) -> list[str]:
    pattern = CSS_REF if path.suffix == ".css" else HTML_REF
    refs = pattern.findall(path.read_text(encoding="utf-8"))
    return [ref for ref in refs if not ref.startswith(EXTERNAL) and ref != "/"]


def inline_code(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    return [name for name, pattern in INLINE.items() if pattern.search(text)]


def main() -> int:
    problems = []
    for page in sorted([*SITE.glob("*.html"), *SITE.glob("*.css")]):
        for ref in local_refs(page):
            target = SITE / ref.lstrip("/")
            if not target.is_file():
                problems.append(f"missing: {page.name}: {ref}")
        if page.suffix == ".html":
            for name in inline_code(page):
                problems.append(f"blocked by the Content-Security-Policy: {page.name}: {name}")
    for line in problems:
        print(line)
    if not problems:
        print("all local references resolve; no inline script or style")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
