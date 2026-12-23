"""Stamp one version on every local JS module URL so browsers never mix cached old files with new ones.

GitHub Pages lets browsers cache each file for ~10 minutes. Without a version, a browser can
load a new admin.js together with an old course.js, and the page breaks on load.

Run after changing anything in assets/ (or regenerating index.html), then commit:
    python3 tools/bump_asset_version.py            # version = current UTC time
    python3 tools/bump_asset_version.py 20261206a  # explicit version
Every file gets the same version, so a module is never loaded twice under two URLs.
It first rebuilds the home page cards from assets/course.js (tools/update_home.py), so a new lesson always gets its card.
"""
import datetime
import pathlib
import re
import sys

import update_home

ROOT = pathlib.Path(__file__).resolve().parent.parent
version = sys.argv[1] if len(sys.argv) > 1 else datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d%H%M")
if not re.fullmatch(r"[A-Za-z0-9]+", version):
    sys.exit("version must be letters and digits only")

# Relative module URLs only: ./x.js, assets/x.js, ../assets/x.js (never the Firebase CDN URLs).
PATTERN = re.compile(r'''(["'])((?:\./|\.\./assets/|assets/)[A-Za-z0-9_-]+\.js)(?:\?v=[A-Za-z0-9]+)?\1''')

update_home.main()
files = sorted(ROOT.glob("assets/*.js")) + [ROOT / "index.html", ROOT / "admin.html"] + sorted(ROOT.glob("lessons/*.html"))
changed = 0
for f in files:
    s = f.read_text(encoding="utf-8")
    n = PATTERN.sub(lambda m: f"{m.group(1)}{m.group(2)}?v={version}{m.group(1)}", s)
    if n != s:
        f.write_text(n, encoding="utf-8")
        changed += 1
print(f"version {version}: updated {changed} files")
