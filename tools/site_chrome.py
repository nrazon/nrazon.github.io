# -*- coding: utf-8 -*-
"""Ortak kabuk: tema başlık betiği, üst çubuk ve tema düğmesi (ana sayfa, oyun sayfaları, rehber ve blog).
Tema: koyu varsayılan; açık tema [data-theme="light"]; seçim localStorage "theme". CSS: /chrome.css, betik: /theme.js."""
LANGS = ["tr", "en", "es", "pt", "fr"]
CHROME_CSS_LINK = '<link rel="stylesheet" href="/chrome.css?v=4">'
THEME_HEAD = ('<script>try{document.documentElement.setAttribute("data-theme",localStorage.getItem("theme")==="light"?"light":"dark")}'
              'catch(e){document.documentElement.setAttribute("data-theme","dark")}</script>')
THEME_JS = '<script src="/theme.js?v=1" defer></script><script src="/search.js?v=1" defer></script>'  # arama (18.12.2026): düğme + pencere search.js'te
THEME_COLOR_META = '<meta name="theme-color" content="#141829">'

NAV = {  # Oyunlar, Uygulamalar, Rehberler, Yazılar, Hakkımda
    "en": ("Games", "Apps", "Guides", "Blog", "About", "Dev Tools"),
    "tr": ("Oyunlar", "Uygulamalar", "Rehberler", "Yazılar", "Hakkımda", "Dev Tools"),
    "es": ("Juegos", "Apps", "Guías", "Blog", "Acerca de", "Dev Tools"),
    "pt": ("Jogos", "Apps", "Guias", "Blog", "Sobre", "Dev Tools"),
    "fr": ("Jeux", "Apps", "Guides", "Blog", "À propos", "Dev Tools"),
}
DEVTOOLS_HREF = {"en": "/devtools/", "tr": "/devtools/tr/", "es": "/devtools/es/", "pt": "/devtools/pt/", "fr": "/devtools/"}  # fr: Fransızca sayfa yok, İngilizceye
THEME_LABEL = {"en": "Switch between light and dark theme", "tr": "Açık ve koyu tema arasında geçiş yap",
               "es": "Cambiar entre tema claro y oscuro", "pt": "Alternar entre tema claro e escuro", "fr": "Basculer entre thème clair et sombre"}
SEARCH_BTN = ('<button type="button" class="searchbtn" data-search-open hidden aria-label="Search" title="Search">'
              '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.6-3.6"/></svg></button>')  # JS açılınca görünür; etiket dili search.js'ten
MENU_LABEL = {"en": "Menu", "tr": "Menü", "es": "Menú", "pt": "Menu", "fr": "Menu"}

SUN = '<svg class="i-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
MOON = '<svg class="i-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M21 13A9 9 0 1 1 11 3a7 7 0 0 0 10 10z"/></svg>'


def toggle(mode, lang=None, langs=None):
    """mode 'lang': tüm diller DOM'da, <span lang>; 'data-l': <span data-l>; 'single': tek dil (lang)."""
    if mode == "single":
        return f'<button type="button" class="themebtn" data-theme-toggle aria-label="{THEME_LABEL[lang]}" title="{THEME_LABEL[lang]}">{SUN}{MOON}</button>'
    attr = "lang" if mode == "lang" else "data-l"
    spans = "".join(f'<span class="vh" {attr}="{l}">{THEME_LABEL[l]}</span>' for l in (langs or LANGS))
    return f'<button type="button" class="themebtn" data-theme-toggle>{SUN}{MOON}{spans}</button>'


def bar(nav_html, lang_html, toggle_html, brand_href="/", logo_src="/logo.svg", nav_label="Menu"):
    return (f'<header class="bar"><div class="barin">'
            f'<a class="brand" href="{brand_href}"><img src="{logo_src}" alt="" width="34" height="34"><span>Nesim Apps</span></a>'
            f'<nav aria-label="{nav_label}">{nav_html}</nav>'
            f'<div class="tools">{SEARCH_BTN}{lang_html}{toggle_html}</div></div></header>')
