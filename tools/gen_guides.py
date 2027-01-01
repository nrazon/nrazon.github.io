# "Nasıl oynanır" rehber sayfaları üretici (5.11.2026, site SEO Faz 2C).
# Veri: tools/guides/*.py (her dosya bir rehber, 4 dil). Çıktı (dil başına ayrı adres):
#   EN /guides/<slug>/   TR /tr/rehber/<slug>/   ES /es/guias/<slug>/   PT /pt/guias/<slug>/   (+ her dilde dizin sayfası)
# Yan ürün: tools/_guides_pages.json (i18n_split.py: oyun detay sayfalarına rehber bağlantısı + sitemap), guides.css.
# Kullanım: py -3 tools/gen_guides.py   (build_site.py çağırır). Yeni rehber = tools/guides/ içine dosya + GUIDE_MODULES listesine ekle.
import hashlib
from lastmod_util import content_hash
import html as H
import importlib.util
import json
import os
import re
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
G = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)
import site_chrome as SC
BASE = "https://nesimapps.com"
LANGS = ["en", "tr", "es", "pt"]
DIRS = {"en": "guides", "tr": "tr/rehber", "es": "es/guias", "pt": "pt/guias"}
HREFLANG = {"en": "en", "tr": "tr", "es": "es", "pt": "pt"}
OGLOC = {"en": "en_US", "tr": "tr_TR", "es": "es_ES", "pt": "pt_BR"}
GUIDE_MODULES = ["mahjong", "solitaire", "blocks", "beamies", "arrows", "logic", "lights", "peg", "pens", "sudoku6", "g2048", "tictactoe", "maze",
                "freecell", "spider", "tripeaks", "shisen", "mahjong_stuck", "nudge_slide", "nudge_push", "g2048_beyond", "blocks_advanced",
                "mahjong_tiles", "solitaire_types", "pento", "pento_drop", "tombala", "bingo",
                "tile_match", "nuzzlings", "brassline", "quake_lists", "uzay_screens", "pulse_howto", "choose_cozy_puzzle", "slinglings_howto", "slinglings_routes", "snowlings_countdown", "snowlings_games", "lumisprigs_howto", "flowlings_howto", "pathkins_howto", "flipperlings_howto", "plonklings_howto", "holelings_howto", "cuelings_howto", "pinlings_howto", "dioralings_howto", "knotlings_howto", "snorelings_howto", "tablelings_tavla", "tablelings_dama", "tablelings_pisti", "tablelings_ludo", "okeylings_classic", "okeylings_101", "gloplings_howto", "pucklings_howto", "sudslings_howto", "castlelings_howto", "heaplings_howto", "tricklings_howto", "brassfall_howto", "carromlings_howto", "fairlings_howto", "rallylings_howto", "mobblings_howto", "gobblelings_howto"]  # Pentolings rehberleri ("pento", "pento_drop") yayin gunu eklenir  # "maze" (Grumblings): yayin gunu eklenir (tools/guides/maze.py hazir)
SOCIAL = ["https://x.com/nrazon", "https://www.linkedin.com/in/nesimrazon/", "https://play.google.com/store/apps/dev?id=4632277715794688965",
          "https://www.youtube.com/@NesimApps", "https://dev.to/nesimrazon", "https://medium.com/@nesim.razon"]

T = {
    "en": {"back": "← Nesim Apps", "idx_title": "How-to-play guides: rules, tips and strategy", "idx_h1": "How-to-play guides", "idx_desc": "Rules, tips and strategy for Mahjong Solitaire, Klondike, block puzzles, arrow puzzles, logic puzzles, 2048 and Tic-Tac-Toe.",
           "idx_intro": "Short, practical guides to the games in our apps: how they work, how to win more often and where to try them for free.", "cta": "Try it free: {name}", "cta_sub": "Free on Google Play. No account needed.", "about": "About {name}",
           "faq": "Frequently asked questions", "more": "More guides", "by": "By Nesim Razon, independent mobile developer", "home": "Nesim Apps", "crumb": "Guides", "read": "Read the guide"},
    "tr": {"back": "← Nesim Apps", "idx_title": "Nasıl oynanır rehberleri: kurallar, ipuçları ve strateji", "idx_h1": "Nasıl oynanır rehberleri", "idx_desc": "Mahjong Solitaire, Klondike, blok bulmaca, ok bulmacası, mantık bulmacaları, 2048 ve XOX için kurallar, ipuçları ve strateji.",
           "idx_intro": "Uygulamalarımızdaki oyunlar için kısa ve pratik rehberler: nasıl çalıştıkları, daha sık nasıl kazanılacağı ve ücretsiz nereden deneneceği.", "cta": "Ücretsiz dene: {name}", "cta_sub": "Google Play'de ücretsiz. Hesap gerekmez.", "about": "{name} hakkında",
           "faq": "Sık sorulan sorular", "more": "Diğer rehberler", "by": "Nesim Razon, bağımsız mobil uygulama geliştiricisi", "home": "Nesim Apps", "crumb": "Rehberler", "read": "Rehberi oku"},
    "es": {"back": "← Nesim Apps", "idx_title": "Guías de cómo jugar: reglas, consejos y estrategia", "idx_h1": "Guías de cómo jugar", "idx_desc": "Reglas, consejos y estrategia para Mahjong Solitario, Klondike, puzles de bloques, puzles de flechas, puzles de lógica, 2048 y tres en raya.",
           "idx_intro": "Guías breves y prácticas de los juegos de nuestras apps: cómo funcionan, cómo ganar más a menudo y dónde probarlos gratis.", "cta": "Pruébalo gratis: {name}", "cta_sub": "Gratis en Google Play. Sin cuenta.", "about": "Sobre {name}",
           "faq": "Preguntas frecuentes", "more": "Más guías", "by": "Por Nesim Razon, desarrollador móvil independiente", "home": "Nesim Apps", "crumb": "Guías", "read": "Leer la guía"},
    "pt": {"back": "← Nesim Apps", "idx_title": "Guias de como jogar: regras, dicas e estratégia", "idx_h1": "Guias de como jogar", "idx_desc": "Regras, dicas e estratégia para Mahjong Paciência, Klondike, quebra-cabeças de blocos, de setas, de lógica, 2048 e jogo da velha.",
           "idx_intro": "Guias curtos e práticos dos jogos dos nossos apps: como funcionam, como vencer mais vezes e onde experimentar de graça.", "cta": "Experimente grátis: {name}", "cta_sub": "Grátis no Google Play. Sem conta.", "about": "Sobre {name}",
           "faq": "Perguntas frequentes", "more": "Mais guias", "by": "Por Nesim Razon, desenvolvedor mobile independente", "home": "Nesim Apps", "crumb": "Guias", "read": "Ler o guia"},
}
LABEL = {"en": "EN", "tr": "TR", "es": "ES", "pt": "PT"}
UI = {  # dizin sayfası denetimleri (süzme, sayaç, daha fazla, içindekiler)
    "en": {"all_games": "All games", "filter": "Filter by game", "one": "1 guide", "other": "{n} guides", "more": "Show more ({n} left)", "toc": "On this page"},
    "tr": {"all_games": "Tüm oyunlar", "filter": "Oyuna göre süz", "one": "1 rehber", "other": "{n} rehber", "more": "Daha fazla göster ({n} kaldı)", "toc": "Bu sayfada"},
    "es": {"all_games": "Todos los juegos", "filter": "Filtrar por juego", "one": "1 guía", "other": "{n} guías", "more": "Mostrar más (quedan {n})", "toc": "En esta página"},
    "pt": {"all_games": "Todos os jogos", "filter": "Filtrar por jogo", "one": "1 guia", "other": "{n} guias", "more": "Mostrar mais (restam {n})", "toc": "Nesta página"},
}


def toc_html(lang, items):
    return f'<aside class="toc" aria-label="{esc(UI[lang]["toc"])}"><b>{esc(UI[lang]["toc"])}</b>' + "".join(f'<a href="#{i}">{esc(t)}</a>' for i, t in items) + "</aside>"


def count_html(n, one, other):
    tpl = esc(json.dumps({"one": one, "other": other}, ensure_ascii=False))
    return f'<p class="count" data-count data-tpl="{tpl}" aria-live="polite">{esc(one if n == 1 else other.format(n=n))}</p>'


def more_btn(label, n_hidden):
    return f'<button type="button" class="morebtn" data-more data-tpl="{esc(label)}" hidden>{esc(label.format(n=n_hidden))}</button>'

IDX_CSS = """/* Rehber ve blog dizin sayfalarının başlık alanı (yalnız dizin sayfaları yükler) */
.ph1 { margin:0 0 8px; padding:26px 24px 8px; background:radial-gradient(760px 340px at 88% 0%,var(--glow1) 0%,transparent 70%),radial-gradient(520px 300px at 0% 100%,var(--glow2) 0%,transparent 70%); border-radius:0 0 28px 28px; }
.ph1 h1 { margin:8px 0 10px; font-size:clamp(38px,5.5vw,60px); font-weight:900; line-height:1.05; letter-spacing:-.025em; }
.ph1 .crumbs, .ph1 .crumbs a { color:var(--hero-dim); }
.ph1 .lead { font-size:18px; color:var(--hero-dim); max-width:60ch; margin:0 0 18px; }
"""

CSS = """/* Rehber sayfaları (gen_guides.py üretir). landing.css üstüne eklenir. */
.guide { max-width:760px; margin:0 auto; }
.guide h1 { font-size:clamp(28px,5.4vw,42px); line-height:1.12; letter-spacing:-.01em; margin:6px 0 10px; }
.guide .by { color:var(--dim); font-size:14px; margin:0 0 18px; }
.guide .lead { font-size:18px; color:var(--text); margin:0 0 26px; }
.guide h2 { font-size:22px; line-height:1.25; margin:34px 0 10px; }
.guide p { margin:0 0 14px; }
.guide ul { margin:0 0 16px; padding-left:22px; }
.guide li { margin:0 0 8px; }
.gcta { display:flex; align-items:center; gap:16px; flex-wrap:wrap; background:var(--card); border-radius:20px; padding:18px 20px; margin:30px 0; box-shadow:var(--shadow); border:1px solid color-mix(in srgb,var(--accent,#7FB2FF) 55%,transparent); }
.gcta img.ic { width:64px; height:64px; border-radius:16px; }
.gcta .tx { flex:1 1 220px; }
.gcta .tx b { display:block; font-size:18px; }
.gcta .tx span { color:var(--dim); font-size:14px; }
.gcta .play img { height:46px; width:auto; display:block; }
.gcta a.small { font-size:14px; }
.guide .glist { padding-left:0; }
.glist { display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr)); gap:14px; list-style:none; margin:20px 0 0; padding:0; }
.glist li { margin:0; }
.glist a { display:flex; gap:14px; align-items:flex-start; background:var(--card); color:var(--text); text-decoration:none; padding:16px; border-radius:18px; box-shadow:var(--shadow); height:100%; }
.glist a:hover { outline:2px solid var(--accent,#7FB2FF); }
.glist img { width:48px; height:48px; border-radius:12px; flex:none; }
.glist b { display:block; font-size:17px; line-height:1.3; }
.glist span { color:var(--dim); font-size:14px; line-height:1.5; }
.guide .faq { margin-top:30px; }
nav.crumbs { font-size:14px; color:var(--dim); margin:0 0 6px; }
nav.crumbs a { color:var(--dim); }
/* Makale düzeni: içindekiler + okunaklı metin */
.artgrid { display:block; }
.toc { display:none; }
@media (min-width:1100px) {
  .artgrid { display:grid; grid-template-columns:230px minmax(0,740px); gap:56px; justify-content:center; }
  .toc { display:block; position:sticky; top:92px; align-self:start; font-size:14.5px; max-height:calc(100vh - 110px); overflow:auto; }
  .toc b { display:block; font-size:12px; font-weight:800; letter-spacing:.08em; text-transform:uppercase; color:var(--dim); margin-bottom:10px; }
  .toc a { display:block; padding:7px 12px; border-left:3px solid var(--line); color:var(--dim); text-decoration:none; font-weight:650; }
  .toc a:hover, .toc a.on { color:var(--text); border-color:var(--link); }
  .artgrid .guide { margin:0; max-width:740px; }
}
.guide h1 { font-weight:900; font-size:clamp(32px,4.6vw,48px); letter-spacing:-.025em; }
.guide .lead { font-size:19px; line-height:1.6; }
.guide p, .guide li { font-size:17px; line-height:1.75; }
.guide h2 { font-size:28px; letter-spacing:-.015em; scroll-margin-top:84px; margin-top:44px; }
.guide .glist li, .guide .glist p { font-size:inherit; }
/* Dizin sayfaları: üst bölüm, süzme, kart ızgarası */
.listbar { display:flex; flex-wrap:wrap; align-items:center; gap:12px 18px; margin:22px 0 4px; }
.count { margin:0; color:var(--dim); font-weight:700; }
.fsel { display:flex; align-items:center; gap:8px; }
.fsel { position:relative; display:inline-block; }
.fsel::after { content:""; position:absolute; right:20px; top:50%; width:8px; height:8px; margin-top:-6px; border-right:2px solid var(--dim); border-bottom:2px solid var(--dim); transform:rotate(45deg); pointer-events:none; }
.fsel select { appearance:none; -webkit-appearance:none; cursor:pointer; min-height:44px; padding:0 46px 0 18px; border-radius:999px; border:1px solid var(--line); background:var(--card); color:var(--text); font:inherit; font-weight:700; }
.gcards { display:grid; grid-template-columns:repeat(auto-fill,minmax(min(100%,330px),1fr)); gap:16px; list-style:none; margin:16px 0 0; padding:0; }
.gcards li { margin:0; }
.gcards .gc { position:relative; display:flex; flex-direction:column; height:100%; background:var(--card); color:var(--text); text-decoration:none; border-radius:22px; box-shadow:var(--shadow); overflow:hidden; border-top:4px solid var(--t,var(--link)); transition:transform .25s cubic-bezier(.3,1.6,.5,1); }
.gcards .gc:hover { transform:translateY(-5px); }
.gcards .gtop { display:flex; align-items:center; gap:10px; padding:14px 16px 0; }
.gcards .gtop img { width:38px; height:38px; border-radius:10px; }
.gcards .gtop span { font-weight:800; font-size:13.5px; color:var(--dim); }
.gcards .gb { display:flex; flex-direction:column; gap:6px; padding:10px 18px 18px; flex:1; }
.gcards b { font-size:19px; line-height:1.32; font-weight:850; letter-spacing:-.01em; }
.gcards .gd { color:var(--dim); font-size:14.5px; line-height:1.5; display:-webkit-box; -webkit-line-clamp:3; -webkit-box-orient:vertical; overflow:hidden; }
.gcards .go { margin-top:auto; padding-top:6px; font-weight:800; font-size:14px; color:var(--link); }
.gcards .cv { display:block; width:100%; height:auto; aspect-ratio:1200/630; background:var(--chip); }
.gcards .gmeta { font-size:12.5px; font-weight:750; color:var(--dim); }
.gcards li.newest { grid-column:1 / -1; }
@media (min-width:760px) { .gcards li.newest .gc { display:grid; grid-template-columns:minmax(0,1.15fr) minmax(0,1fr); height:auto; } .gcards li.newest .cv { width:100%; height:100%; aspect-ratio:1200/630; object-fit:cover; } .gcards li.newest .gb { padding:26px; justify-content:center; } .gcards li.newest b { font-size:clamp(24px,2.6vw,32px); line-height:1.3; } .gcards li.newest .gd { -webkit-line-clamp:5; font-size:16px; } }
.gcards.js .is-off, .gcards.js .is-more { display:none; }
.morebtn { display:block; margin:24px auto 0; min-height:48px; padding:0 28px; border-radius:999px; border:2px solid var(--link); background:transparent; color:var(--link); font:inherit; font-weight:800; cursor:pointer; }
.morebtn[hidden] { display:none; }
.morebtn:hover { background:var(--link); color:var(--bg); }
.tags { display:flex; flex-wrap:wrap; gap:8px; margin:18px 0 0; }
.tags a { display:inline-flex; align-items:center; min-height:40px; padding:0 16px; border-radius:999px; background:var(--card); border:1px solid var(--line); color:var(--text); text-decoration:none; font-weight:700; font-size:14.5px; margin:0; opacity:1; }
.tags a:hover { background:var(--chip); }
.tags a.on { background:var(--text); color:var(--bg); border-color:var(--text); }
.guide .tags { margin:0 0 18px; }
.guide .tags a { min-height:32px; padding:0 12px; font-size:13.5px; }
.cover { display:block; width:100%; height:auto; aspect-ratio:1200/630; border-radius:22px; margin:0 0 22px; background:var(--chip); }
/* Blog derinlestirme (22.12.2026): ozet kutusu, vurgu kutusu, tablo, gorsel */
.guide .tldr { background:var(--card); border:1px solid var(--line); border-left:4px solid var(--accent,#7FB2FF); border-radius:14px; padding:14px 18px; margin:0 0 26px; }
.guide .tldr b { display:block; font-size:13px; letter-spacing:.04em; text-transform:uppercase; color:var(--dim); margin-bottom:4px; }
.guide .box { background:var(--card); border:1px solid var(--line); border-radius:14px; padding:14px 18px; margin:18px 0; }
.guide .tbl { overflow-x:auto; margin:18px 0; border:1px solid var(--line); border-radius:14px; }
.guide .tbl table { border-collapse:collapse; width:100%; min-width:420px; font-size:15px; }
.guide .tbl caption { text-align:left; padding:10px 14px; color:var(--dim); font-size:14px; }
.guide .tbl th, .guide .tbl td { text-align:left; padding:9px 14px; border-top:1px solid var(--line); vertical-align:top; }
.guide .tbl thead th { background:var(--card); border-top:0; font-weight:750; }
.guide pre.code { background:#161a2e; color:#e8eaf6; border:1px solid var(--line); border-radius:12px; padding:12px 16px; margin:16px 0; font-size:14px; line-height:1.5; white-space:pre-wrap; overflow-wrap:anywhere; }
.guide figure.pic { margin:22px 0; text-align:center; }
.guide figure.pic img { display:block; max-width:100%; height:auto; margin:0 auto; border-radius:14px; border:1px solid var(--line); background:var(--card); }
.guide figure.pic figcaption { color:var(--dim); font-size:14px; margin-top:8px; }
"""


def load_guides():
    out = []
    for m in GUIDE_MODULES:
        spec = importlib.util.spec_from_file_location("guide_" + m, os.path.join(TOOLS, "guides", m + ".py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        out.append(mod.GUIDE)
    return out


def url(lang, slug=""):
    return f"{BASE}/{DIRS[lang]}/" + (f"{slug}/" if slug else "")


def app_url(app, lang):
    # Uygulamanın o dilde sayfası yoksa (yalnız Türkçe uygulamalar) varsayılan sayfasına bağlan; yoksa 404 (GSC, 27.11.2026).
    try:
        info = json.load(open(os.path.join(TOOLS, "_plan.json"), encoding="utf-8"))[app]
    except (OSError, KeyError, ValueError):
        info = {"langs": LANGS, "default": "en"}
    if lang not in info["langs"]:
        lang = info["default"]
    return f"/{app}/" if lang == info["default"] else f"/{lang}/{app}/"


def esc(s):
    return H.escape(s, quote=True)


def head(lang, title, desc, canon, alternates, og_image, ld, accent):
    alts = "".join(f'<link rel="alternate" hreflang="{HREFLANG[l]}" href="{u}">\n' for l, u in alternates.items())
    xdef = f'<link rel="alternate" hreflang="x-default" href="{alternates.get("en") or next(iter(alternates.values()))}">\n'
    ogalt = "".join(f'<meta property="og:locale:alternate" content="{OGLOC[l]}">\n' for l in alternates if l != lang)
    # <title>: en çok ~60 karakter (Google keser). Uzunsa ilk bölümde (":" "?" "(" öncesi) kes; marka sığarsa ekle. Sayfadaki h1 tam kalır.
    st = title
    if len(st) > 60:
        m = re.search(r"[:?(]", st)
        if m and m.start() >= 14:
            st = st[:m.start()].rstrip() + ("?" if st[m.start()] == "?" else "")
    short = st if len(st) + 14 > 60 else f"{st} | Nesim Apps"
    if len(desc) > 158:
        cut = desc[:158]
        q = max(cut.rfind(". "), cut.rfind("! "), cut.rfind("? "))
        desc = cut[:q + 1] if q > 100 else cut[:cut.rfind(" ")].rstrip(",;:") + "…"
    return f"""<!doctype html>
<html lang="{lang}" data-lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(short)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
{alts}{xdef}<link rel="icon" href="/logo.svg" type="image/svg+xml">
{SC.THEME_COLOR_META}
<meta property="og:type" content="article">
<meta property="og:site_name" content="Nesim Apps">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:locale" content="{OGLOC[lang]}">
{ogalt}<meta property="og:image" content="{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
{SC.THEME_HEAD}
{SC.CHROME_CSS_LINK}
<style>:root {{ --accent:{accent}; }}</style>
<link rel="stylesheet" href="/landing.css?v=13">
<link rel="stylesheet" href="/guides.css?v=13">
{SC.THEME_JS}
<script src="/site.js?v=1" defer></script>
<script src="/analytics.js?v=5" defer></script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
"""


def switcher(lang, alternates):
    links = "".join(
        f'<a href="{u.replace(BASE, "")}" hreflang="{HREFLANG[l]}" data-lang="{l}"' + (' aria-current="page"' if l == lang else "") + f">{LABEL[l]}</a>"
        for l, u in alternates.items())
    return f'<div class="lang" role="navigation" aria-label="Language">{links}</div>'


def home_url(lang):
    return "/" if lang == "en" else f"/{lang}/"


LANGJS = "(function(){[].forEach.call(document.querySelectorAll('.lang a'),function(a){a.addEventListener('click',function(){try{localStorage.setItem('lang_hint','0')}catch(e){}})})})();"


BLOG_DIRS = {"en": "blog", "tr": "tr/yazilar", "es": "es/blog", "pt": "pt/blog"}


def site_bar(lang, alternates, current=None):
    n = SC.NAV[lang]
    h = home_url(lang)
    links = [(h + "#games", n[0], None), (h + "#apps", n[1], None), ("/" + DIRS[lang] + "/", n[2], "guides"), ("/" + BLOG_DIRS[lang] + "/", n[3], "blog"), (SC.DEVTOOLS_HREF[lang], n[5], None), (h + "#about", n[4], None)]
    nav = "".join(f'<a href="{u}"' + (' aria-current="page"' if k and k == current else "") + f">{t}</a>" for u, t, k in links)
    return SC.bar(nav, switcher(lang, alternates), SC.toggle("single", lang), nav_label=SC.MENU_LABEL[lang])


IDX_LINK = ('<link rel="stylesheet" href="/guides.css?v=13">',
            '<link rel="stylesheet" href="/guides.css?v=13">\n<link rel="stylesheet" href="/guides-index.css?v=1">')


def page_shell(lang, alternates, body, current=None):
    t = T[lang]
    return f"""<body>
{site_bar(lang, alternates, current)}
<main>
{body}
  <footer><a href="mailto:nesim.razon@gmail.com">nesim.razon@gmail.com</a> · <a href="/site-privacy.html">Privacy</a></footer>
</main>
<script>{LANGJS}</script>
</body>
</html>
"""


def main():
    guides = load_guides()
    home = {a["slug"]: a for a in json.load(open(os.path.join(TOOLS, "home_data.json"), encoding="utf-8"))}
    pages = []
    by_app = {}
    index_urls = {l: "/" + DIRS[l] + "/" for l in LANGS}

    def write(path, content):
        full = os.path.join(G, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        open(full, "w", encoding="utf-8", newline="\n").write(content)

    open(os.path.join(G, "guides.css"), "w", encoding="utf-8", newline="\n").write(CSS)
    open(os.path.join(G, "guides-index.css"), "w", encoding="utf-8", newline="\n").write(IDX_CSS)

    for g in guides:
        app = home[g["app"]]
        name = app["names"]["en"]
        accent = app.get("tint", "#7FB2FF")
        by_app.setdefault(g["app"], {})
        alternates = {l: url(l, g[l]["slug"]) for l in LANGS}
        for lang in LANGS:
            c = g[lang]
            t = T[lang]
            canon = alternates[lang]
            feat = os.path.join(G, g["app"], f"feature-{lang}.png")
            og_image = f"{BASE}/{g['app']}/feature-{lang}.png" if os.path.exists(feat) else f"{BASE}/og-v3.png"
            others = [x for x in guides if x["id"] != g["id"]]
            others = sorted(others, key=lambda x: (x["app"] != g["app"]))[:8]  # aynı uygulamanın rehberleri önde, en çok 8
            faq_ld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]}
            art_ld = {"@type": "Article", "headline": c["title"], "description": c["desc"], "inLanguage": lang, "mainEntityOfPage": canon, "image": og_image,
                      "datePublished": g["date"], "dateModified": g["date"],
                      "author": {"@type": "Person", "name": "Nesim Razon", "url": BASE + "/", "sameAs": SOCIAL},
                      "publisher": {"@type": "Person", "name": "Nesim Razon", "url": BASE + "/"},
                      "about": {"@type": "SoftwareApplication", "name": name, "operatingSystem": "Android", "applicationCategory": "GameApplication", "url": BASE + app_url(g["app"], lang)}}
            crumbs_ld = {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": t["home"], "item": BASE + home_url(lang)},
                {"@type": "ListItem", "position": 2, "name": t["crumb"], "item": url(lang)},
                {"@type": "ListItem", "position": 3, "name": c["title"], "item": canon}]}
            ld = {"@context": "https://schema.org", "@graph": [art_ld, faq_ld, crumbs_ld]}
            sec = []
            toc_items = []
            for si, s in enumerate(c["sections"], 1):
                toc_items.append((f"s{si}", s["h"]))
                sec.append(f'<h2 id="s{si}">{esc(s["h"])}</h2>')
                for p in s.get("p", []):
                    sec.append(f"<p>{esc(p)}</p>")
                if s.get("ul"):
                    sec.append("<ul>" + "".join(f"<li>{esc(i)}</li>" for i in s["ul"]) + "</ul>")
                for p in s.get("p2", []):
                    sec.append(f"<p>{esc(p)}</p>")
            play = f"https://play.google.com/store/apps/details?id={app['pkg']}&referrer=utm_source%3Dnrazon.github.io%26utm_medium%3Dguide%26utm_campaign%3D{g['id']}"
            badge = "tr" if lang == "tr" else "en"
            icon = "/" + app["icon"]
            cta = (f'<aside class="gcta"><img class="ic" src="{icon}" alt="{esc(name)} icon" width="64" height="64">'
                   f'<div class="tx"><b>{esc(t["cta"].format(name=name))}</b><span>{esc(t["cta_sub"])}</span></div>'
                   f'<a class="play" href="{esc(play)}"><img src="/badges/google-play-{badge}.svg" alt="Google Play" width="162" height="48"></a>'
                   f'<a class="small" href="{app_url(g["app"], lang)}">{esc(t["about"].format(name=name))}</a></aside>')
            faq = '<section class="faq"><h2 id="faq">' + esc(t["faq"]) + "</h2>" + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in c["faq"]) + "</section>"
            more = ('<section><h2>' + esc(t["more"]) + '</h2><ul class="glist">' + "".join(
                f'<li><a href="/{DIRS[lang]}/{o[lang]["slug"]}/"><img src="/{home[o["app"]]["icon"]}" alt="{esc(home[o["app"]]["names"]["en"] + " icon")}" width="48" height="48"><div><b>{esc(o[lang]["title"])}</b></div></a></li>' for o in others) + "</ul></section>")
            toc_items.append(("faq", t["faq"]))
            body = (f'  <div class="artgrid">{toc_html(lang, toc_items)}\n  <article class="guide">\n    <nav class="crumbs" aria-label="breadcrumb"><a href="{home_url(lang)}">{esc(t["home"])}</a> › <a href="{index_urls[lang]}">{esc(t["crumb"])}</a></nav>\n'
                    f'    <h1>{esc(c["title"])}</h1>\n    <p class="by">{esc(t["by"])}</p>\n    <p class="lead">{esc(c["intro"])}</p>\n    ' + "\n    ".join(sec) + f"\n    {cta}\n    {faq}\n    {more}\n  </article></div>")
            out = head(lang, c["title"], c["desc"], canon, alternates, og_image, ld, accent) + page_shell(lang, alternates, body, "guides")
            write(f"{DIRS[lang]}/{c['slug']}/index.html", out)
            by_app[g["app"]].setdefault(lang, f"/{DIRS[lang]}/{c['slug']}/")  # uygulama sayfasına ilk rehber bağlanır
            pages.append({"url": canon, "loc": alternates, "default": "en", "hash": content_hash(out)})

    # dizin sayfaları
    newest = sorted(guides, key=lambda q: (q["date"], guides.index(q)), reverse=True)  # dizin: en yeni rehber en üstte (18.12.2026; blog dizini gibi)
    alternates = {l: url(l) for l in LANGS}
    for lang in LANGS:
        t = T[lang]
        canon = alternates[lang]
        ui = UI[lang]
        items = "".join(
            f'<li data-k="{g["app"]}"><a class="gc" style="--t:{home[g["app"]].get("tint", "#7FB2FF")}" href="/{DIRS[lang]}/{g[lang]["slug"]}/"><span class="gtop"><img src="/{home[g["app"]]["icon"]}" alt="" width="38" height="38"><span>{esc(home[g["app"]]["names"].get(lang) or home[g["app"]]["names"]["en"])}</span></span>'
            f'<span class="gb"><b>{esc(g[lang]["title"])}</b><span class="gd">{esc(g[lang]["desc"])}</span><span class="go">{esc(t["read"])} →</span></span></a></li>' for g in newest)
        apps_used = sorted({g["app"] for g in guides}, key=lambda a: (home[a]["names"].get(lang) or home[a]["names"]["en"]).lower())
        opts = f'<option value="">{esc(ui["all_games"])}</option>' + "".join(f'<option value="{a}">{esc(home[a]["names"].get(lang) or home[a]["names"]["en"])}</option>' for a in apps_used)
        sel = f'<div class="fsel" hidden><label class="vh" for="gsel">{esc(ui["filter"])}</label><select id="gsel" data-filter-select>{opts}</select></div>'
        list_ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": t["idx_h1"], "inLanguage": lang, "url": canon, "description": t["idx_desc"],
                   "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": url(lang, g[lang]["slug"]), "name": g[lang]["title"]} for i, g in enumerate(newest)]}}
        body = (f'  <div class="idx">\n    <header class="ph1"><nav class="crumbs" aria-label="breadcrumb"><a href="{home_url(lang)}">{esc(t["home"])}</a> › {esc(t["crumb"])}</nav>\n'
                f'    <h1>{esc(t["idx_h1"])}</h1>\n    <p class="lead">{esc(t["idx_intro"])}</p></header>\n'
                f'    <div class="listbar">{count_html(len(guides), ui["one"], ui["other"])}{sel}</div>\n'
                f'    <ul class="gcards" data-list data-first="12" data-step="12">{items}</ul>\n    {more_btn(ui["more"], max(len(guides) - 12, 0))}\n  </div>')
        out = head(lang, t["idx_title"], t["idx_desc"], canon, alternates, f"{BASE}/og-v3.png", list_ld, "#7FB2FF").replace('content="article"', 'content="website"').replace(*IDX_LINK) + page_shell(lang, alternates, body, "guides")
        write(f"{DIRS[lang]}/index.html", out)
        pages.append({"url": canon, "loc": alternates, "default": "en", "hash": content_hash(out)})

    json.dump({"by_app": by_app, "pages": pages, "index": index_urls}, open(os.path.join(TOOLS, "_guides_pages.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"gen_guides: {len(guides)} rehber x {len(LANGS)} dil + dizinler")


if __name__ == "__main__":
    main()
