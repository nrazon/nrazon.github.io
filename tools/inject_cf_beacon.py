# Cloudflare Web Analytics isaretcisini (beacon) sitedeki TUM HTML sayfalarina </body> oncesine ekler.
# Kullanim: py -3 -X utf8 tools/inject_cf_beacon.py   (github-pages kokunden ya da herhangi yerden)
# build_site.py en sonda bunu calistirir; boylece hangi uretici sayfayi yazarsa yazsin (privacy/terms/404/blog...) isaret eklenir.
# Tekrar calistirmak zararsizdir (zaten varsa dokunmaz). Satir sonlari (LF/CRLF) korunur.
# Cloudflare Web Analytics cerezsizdir; GA4/Clarity'deki AB onay bandina bagli degildir (karar: 9.12.2026 kullanici istedi).
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOKEN = "bafd8267d00847e096b7e6d5f3d11d62"
MARK = "cloudflareinsights.com/beacon.min.js"
SNIPPET = ("<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' "
           "data-cf-beacon='{\"token\": \"" + TOKEN + "\"}'></script><!-- End Cloudflare Web Analytics -->")
SKIP_DIRS = {".git", ".impeccable", "node_modules", ".github", "__pycache__"}
SKIP_ROOT = {"tools", "devtools"}  # arac sayfalari ve tarayici artiklari site sayfasi degil (yalniz kok altinda hariç)


def inject(path):
    b = open(path, "rb").read()
    if MARK.encode() in b:
        return "var"
    i = b.lower().rfind(b"</body>")
    if i < 0:
        return "govde-yok"
    out = b[:i] + SNIPPET.encode("utf-8") + b[i:]
    open(path, "wb").write(out)
    return "eklendi"


def main():
    sayac = {"eklendi": 0, "var": 0, "govde-yok": 0}
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in SKIP_DIRS and not (dp == ROOT and d in SKIP_ROOT)]
        for f in fn:
            if f.lower().endswith(".html"):
                sayac[inject(os.path.join(dp, f))] += 1
    print("Cloudflare beacon:", sayac)
    return 0


if __name__ == "__main__":
    sys.exit(main())
