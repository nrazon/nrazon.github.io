"""Gizlilik denetimi: devtools sayfalarinda analitik ya da dis kaynakli script OLMAMALI.
build_site.py en sonda calistirir; bulursa derleme durur. Elle: py -3 -X utf8 tools/check_devtools_privacy.py [klasor]"""
import pathlib
import re
import sys

BAD = re.compile(r"""analytics\.js|cloudflareinsights|googletagmanager|google-analytics|gtag\(|<script\b[^>]*\bsrc\s*=\s*["']?(?:https?:)?//""", re.I)

root = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent / "devtools"
pages = sorted(root.rglob("*.html"))
hits = [(p, m.group(0)) for p in pages for m in BAD.finditer(p.read_text(encoding="utf-8"))]
for p, found in hits:
    print("KALDI:", p, "->", found)
if not pages or hits:
    sys.exit(1)
print("devtools gizlilik denetimi:", len(pages), "sayfa temiz")
