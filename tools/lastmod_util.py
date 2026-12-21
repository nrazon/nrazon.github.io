# -*- coding: utf-8 -*-
"""Sitemap <lastmod> icin ICERIK ozeti (22.12.2026).
Eski sistem tum sayfa HTML'ini ozetliyordu: ust cubuk, alt bilgi, arama dugmesi, "benzer yazilar" listesi gibi sablon degisiklikleri
ayni gun yuzlerce sayfanin lastmod'unu degistiriyordu (Google lastmod'u guvenilmez bulursa yok sayar).
Simdi yalniz ana icerik ozetlenir: <article> (yoksa <main>, o da yoksa <body>) icinden script/style/nav/header/footer, breadcrumb,
video kutusu ve ilgili-yazi listeleri (class glist, 'more') ATILIR; kalan gorunur metin + gorsel adresleri (img src/alt) hash'lenir.
Yazi metni, tablo, gorsel ya da baslik degisirse lastmod degisir; sablon degisirse DEGISMEZ."""
import hashlib
import re
from bs4 import BeautifulSoup


def content_hash(html):
    soup = BeautifulSoup(html, "html.parser")
    root = soup.find("article") or soup.find("main") or soup.body or soup
    for t in root.find_all(["script", "style", "nav", "header", "footer", "noscript", "template"]):
        t.decompose()
    for t in root.select("figure.vid, .crumbs, .glist, #h-more, .more, .more-all, .langbar, .toc"):
        t.decompose()
    for t in root.find_all("section"):          # "More from the blog" bolumu (glist silinince basligi kalir)
        if t.find(["ul", "div"]) is None and len(t.get_text(strip=True)) < 60:
            t.decompose()
    text = re.sub(r"\s+", " ", root.get_text(" ", strip=True))
    media = [f"{i.get('src', '')}|{i.get('alt', '')}" for i in root.find_all("img")]
    return hashlib.md5((text + "\n" + "\n".join(media)).encode("utf-8")).hexdigest()
