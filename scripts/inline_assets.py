#!/usr/bin/env python3
"""Embed first-paint assets into both static Pages entry points."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true", help="fail if the committed pages need regeneration")
args = parser.parse_args()

for name in ("index.html", "projects.html"):
    path = ROOT / name
    original = path.read_text(encoding="utf-8")
    page = original
    assets = [("portfolio-css", "style", "assets/portfolio.css")]
    if name == "projects.html":
        assets += [("directory-js", "script", "assets/directory.js")]
    for marker, tag, source in assets:
        body = (ROOT / source).read_text(encoding="utf-8").rstrip()
        contents = f'<{tag} id="{marker}">\n{body}\n</{tag}>'
        prev = rf'<{tag} id="{marker}">.*?</{tag}>'
        page, count = re.subn(prev, lambda _: contents, page, flags=re.S)
        if count != 1:
            raise SystemExit(f"{name}: expected one {marker} asset marker")
    if args.check and original != page:
        raise SystemExit(f"{name}: assets need regeneration")
    if not args.check and original != page:
        path.write_text(page, encoding="utf-8")
