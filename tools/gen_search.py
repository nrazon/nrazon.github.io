# -*- coding: utf-8 -*-
"""Site arama dizini (18.12.2026): sitemap'teki her sayfayı okur, dil başına /search/index-<dil>.json yazar.
Kayıt: u (adres), t (başlık), d (açıklama), k (tür: game/app/guide/blog/tool), i (oyun/uygulama ikonu), h ([[ara başlık, id], ...]).
Çalışma yeri: build_site.py'nin EN SONU (dil ayırma ve beacon'dan sonra). Çıktı sıralı ve kararlıdır: içerik değişmedikçe dosya değişmez.
Arama mantığı tarayıcıda (/search.js); harf sadeleştirme orada yapılır, burada ham metin saklanır."""
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LANGS = ("en", "tr", "es", "pt")
ORDER = {"game": 0, "app": 1, "guide": 2, "blog": 3, "tool": 4}
PREFIX = ("tr", "es", "pt", "fr")
BLOG_DIRS = {"blog", "yazilar"}
GUIDE_DIRS = {"guides", "rehber", "guias"}


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def text(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def meta_desc(src):
    for tag in re.findall(r"<meta\b[^>]*>", src):
        if re.search(r'name=["\']description["\']', tag):
            m = re.search(r'content="([^"]*)"|content=\'([^\']*)\'', tag)
            if m:
                return text(m.group(1) if m.group(1) is not None else m.group(2))
    return ""


def page_title(src, kind):
    m = re.search(r"<title>(.*?)</title>", src, re.S)
    t = text(m.group(1)) if m else ""
    t = t.split(" | ")[0].strip()
    if kind in ("game", "app"):
        t = re.split(r"\s[–—-]\s", t)[0].strip()
    return t


def headings(src):
    out, seen = [], set()
    for attrs, inner in re.findall(r"<h2\b([^>]*)>(.*?)</h2>", src, re.S):
        h = text(inner)
        if not h or len(h) > 120 or h in seen or "{" in h or "<" in h:
            continue
        seen.add(h)
        m = re.search(r'\bid="([^"]+)"', attrs)
        out.append([h, m.group(1) if m else ""])
    return out[:14]


def main():
    home = json.load(open(os.path.join(HERE, "home_data.json"), encoding="utf-8"))
    cat = {a["slug"]: ("app" if a.get("cat") == "apps" else "game") for a in home}
    icon = {a["slug"]: a["icon"] for a in home}
    sm = read(os.path.join(ROOT, "sitemap.xml"))
    urls = re.findall(r"<loc>([^<]+)</loc>", sm)
    index = {l: [] for l in LANGS}
    skipped = {}
    for u in urls:
        path = u.replace("https://nesimapps.com", "")
        parts = [p for p in path.split("/") if p]
        rest = parts[1:] if parts and parts[0] in PREFIX else parts
        kind = slug = None
        if len(rest) == 2 and rest[0] in BLOG_DIRS:
            kind = "blog"
        elif len(rest) == 2 and rest[0] in GUIDE_DIRS:
            kind = "guide"
        elif rest and rest[0] == "devtools" and len(rest) >= 2:
            kind = "tool" if not (len(rest) == 2 and rest[1] in PREFIX) else None  # /devtools/tr/ = merkez sayfası, atla
        elif len(rest) == 1 and rest[0] in cat:
            kind, slug = cat[rest[0]], rest[0]
        elif len(rest) == 1 and rest[0] not in ("blog", "guides", "yazilar", "rehber", "guias", "devtools"):
            kind = "tool"  # cekilis, amigo-secreto ... (tek sayfalık araçlar)
        if not kind:
            skipped[path] = "tür yok"
            continue
        f = os.path.join(ROOT, *parts, "index.html") if path.endswith("/") else os.path.join(ROOT, *parts)
        if not os.path.exists(f):
            skipped[path] = "dosya yok"
            continue
        src = read(f)
        lm = re.search(r"<html[^>]*\blang=\"([a-zA-Z-]+)\"", src)
        lang = (lm.group(1)[:2].lower() if lm else "en")
        if lang not in LANGS:
            skipped[path] = "dil " + lang
            continue
        e = {"u": path, "t": page_title(src, kind), "d": meta_desc(src), "k": kind}
        if slug:
            e["i"] = icon[slug]
        hs = headings(src) if kind != "tool" or "devtools" in path else []
        if hs:
            e["h"] = hs
        if not e["t"]:
            skipped[path] = "başlık yok"
            continue
        index[lang].append(e)
    os.makedirs(os.path.join(ROOT, "search"), exist_ok=True)
    for lang in LANGS:
        items = sorted(index[lang], key=lambda e: (ORDER[e["k"]], e["u"]))
        p = os.path.join(ROOT, "search", f"index-{lang}.json")
        data = json.dumps({"v": 1, "e": items}, ensure_ascii=False, separators=(",", ":"))
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(data)
        kinds = {k: sum(1 for e in items if e["k"] == k) for k in ORDER}
        print(f"gen_search {lang}: {len(items)} sayfa, {len(data.encode('utf-8')) // 1024} KB, {kinds}")
    if skipped:
        print(f"gen_search: {len(skipped)} adres atlandı (örnek: {list(skipped.items())[:4]})")


if __name__ == "__main__":
    sys.exit(main())
