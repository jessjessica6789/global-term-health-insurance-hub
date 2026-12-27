from pathlib import Path
import re

token = "bNEd929pKWnv3eiyLRpK56n4W0SSEIggL_geAzB2jk4"
tag = f'<meta name="google-site-verification" content="{token}" />'
root = Path("dist")
files = list(root.rglob("*.html"))

if not files:
    raise SystemExit("ERROR: No HTML pages generated")

fixed = 0
for p in files:
    s = p.read_text(encoding="utf-8", errors="replace")
    if token in s:
        continue
    if re.search(r"<head\b[^>]*>", s, re.I):
        s = re.sub(r"(<head\b[^>]*>)", lambda m: m.group(1) + "\n" + tag, s, count=1, flags=re.I)
    else:
        raise SystemExit(f"ERROR: No head tag in {p}")
    p.write_text(s, encoding="utf-8")
    fixed += 1

home = root / "index.html"
if not home.exists() or token not in home.read_text(encoding="utf-8", errors="replace"):
    raise SystemExit("ERROR: Homepage GSC verification missing")

print("HTML PAGES:", len(files))
print("NEW GSC TAGS:", fixed)
print("HOMEPAGE GSC VERIFIED")
