# -*- coding: utf-8 -*-
# Blog / "Yazılar" üreticisi: tools/blog/*.py (POST sözlüğü, rehberlerle aynı biçim, app None olabilir, faq isteğe bağlı).
# Kullanım: py -3 tools/gen_blog.py (build_site.py gen_guides'tan sonra çağırır). Yeni yazı = tools/blog/ içine dosya + BLOG_MODULES listesine ekle.
import hashlib
from lastmod_util import content_hash
import importlib.util
import json
import os
import re
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TOOLS)
import blog_video_embed as BVE  # EN yazilara anlatimli video
_s = importlib.util.spec_from_file_location("gen_guides", os.path.join(TOOLS, "gen_guides.py"))
GG = importlib.util.module_from_spec(_s)
_s.loader.exec_module(GG)

G, BASE, LANGS, esc, head, page_shell, home_url, app_url = GG.G, GG.BASE, GG.LANGS, GG.esc, GG.head, GG.page_shell, GG.home_url, GG.app_url
T = GG.T
toc_html, count_html, more_btn = GG.toc_html, GG.count_html, GG.more_btn
BUI = {
    "en": {"one": "1 post", "other": "{n} posts", "more": "Show more ({n} left)"},
    "tr": {"one": "1 yazı", "other": "{n} yazı", "more": "Daha fazla göster ({n} kaldı)"},
    "es": {"one": "1 entrada", "other": "{n} entradas", "more": "Mostrar más (quedan {n})"},
    "pt": {"one": "1 post", "other": "{n} posts", "more": "Mostrar mais (restam {n})"},
}
DIRS = {"en": "blog", "tr": "tr/yazilar", "es": "es/blog", "pt": "pt/blog"}
# Yayın günü eklenenler (Pentolings yayına çıkınca): "pento_history", "pento_dlx"
BLOG_MODULES = ["mahjong_solvable", "mahjong_history", "daily_seed", "generated_levels", "ttt_history",
                "deprem_buyukluk", "deprem_oncesi_sonrasi", "deprem_veri_kaynaklari", "bmi_nedir", "bmi_hatalar", "yas_hesaplama", "artik_yil_dogum_gunu", "pento_history", "pento_dlx", "tombala_cards",
                "merkur_retrosu", "burclar_takimyildiz", "ay_evreleri", "yilbasi_cekilisi",
                "solo_dev_portfolio", "ad_lifecycle_events", "compose_juice",
                "ios_without_mac", "kmp_agp9_traps", "iphone_usb_windows", "remote_promo_list",
                "rewrite_parity_oracle", "one_qr_two_stores", "store_screenshots_without_a_phone", "app_review_information_request", "app_store_link_storefront", "camera_pulse_signal", "ios_analytics_region", "ios_build_number",
                "codemagic_signing_certs", "advent_calendar_doors", "cloud_save_max_merge", "astronomy_engine_kmp", "photo_picker_kmp",
                "billing_stopwatch", "firebase_mcp_crashlytics", "play_active_devices_zero", "url_inspection_sitemap_audit", "bing_api_empty_lists", "utm_naming_scheme", "narrated_videos_tts_python", "play_age_signals_ab1043", "youtube_posts_no_api", "clarity_ai_visibility_topics",
                "nonogram_row_solver", "edge_to_edge_clipped_ui", "connect_two_turn_path", "kmp_ads_shell", "ice_slide_bfs", "github_actions_macos_to_codemagic", "secret_santa_single_cycle", "play_listing_experiment_utm", "kmp_deterministic_xorshift_levels", "gravity_puzzle_solver_hints", "ultimate_ttt_not_solved", "new_year_first_last_time_zones", "home_tombala_night_organizer", "flash_strength_multi_phone_testing", "grumblings_300_levels_solver_gate", "beamies_solver_curve", "kmp_nullable_platform_capability", "kn_swift_argument_labels", "custom_domain_seo_move", "new_year_family_games", "blender_code_mascot", "kmp_number_formatting", "bing_geturlinfo_throttle", "web_game_demo_ports", "kmp_dates_without_java_time", "ios_preflight_script", "static_site_four_languages", "webview_data_uri_images", "sprite_atlas_layered_scene",
                "saved_games_merge", "compose_resources_61_images", "blender_command_line_traps", "health_app_play_declaration", "kmp_what_stays_platform_specific", "play_games_developer_error_fingerprint", "lint_newapi_fatal_old_android", "dependency_insight_ads_crash", "health_connect_source_split", "hint_test_vs_screen", "solo_launch_numbers", "pull_back_throw_control", "golf_par_bot_126_holes", "tavla_history", "dama_history", "ludo_history", "pisti_fishing_history", "json_big_numbers", "json_regex_freeze", "qr_utf8_encoder", "uuid_v4_v7", "analytics_test_devices", "daily_leaderboard_score", "prerelease_static_audit", "ump_consent_offline_retry", "merge_puzzle_redesign_playtest", "compose_function_ref", "dict_duplicate_key", "myers_diff", "cron_dst", "browser_tools_no_server", "xcodegen_resources", "blender_scene_library", "one_user_crash", "hidden_section_launch", "canonical_crosspost", "ios_golden_tests_codemagic"]  # 3 yazı (12.11.2026); son 3 yalnız Türkçe: merkur_retrosu, burclar_takimyildiz, ay_evreleri: yalnız Türkçe (Astrolings)

BT = {
    "en": {"idx_title": "Blog: puzzle design, game history and dev notes", "idx_h1": "Blog", "idx_desc": "Notes from an independent mobile developer: how puzzles are generated and checked, the history of classic puzzle games and behind-the-scenes dev stories.",
           "idx_intro": "Notes from behind the scenes: how our puzzle games are built, where classic puzzles come from and what we learn while making them.", "crumb": "Blog", "more": "More from the blog", "read": "Read"},
    "tr": {"idx_title": "Yazılar: bulmaca tasarımı, oyun tarihi ve geliştirici notları", "idx_h1": "Yazılar", "idx_desc": "Bağımsız bir mobil uygulama geliştiricisinden notlar: bulmacalar nasıl üretilip doğrulanır, klasik bulmaca oyunlarının tarihi ve perde arkası hikâyeleri.",
           "idx_intro": "Perde arkasından notlar: bulmaca oyunlarımız nasıl yapılıyor, klasik bulmacalar nereden geliyor ve yaparken neler öğreniyoruz.", "crumb": "Yazılar", "more": "Diğer yazılar", "read": "Oku"},
    "es": {"idx_title": "Blog: diseño de puzles, historia de juegos y notas de desarrollo", "idx_h1": "Blog", "idx_desc": "Notas de un desarrollador móvil independiente: cómo se generan y comprueban los puzles, la historia de los juegos clásicos y anécdotas del desarrollo.",
           "idx_intro": "Notas entre bastidores: cómo se construyen nuestros juegos de puzles, de dónde vienen los puzles clásicos y qué aprendemos al hacerlos.", "crumb": "Blog", "more": "Más del blog", "read": "Leer"},
    "pt": {"idx_title": "Blog: design de quebra-cabeças, história dos jogos e notas de desenvolvimento", "idx_h1": "Blog", "idx_desc": "Notas de um desenvolvedor mobile independente: como os quebra-cabeças são gerados e verificados, a história dos jogos clássicos e bastidores do desenvolvimento.",
           "idx_intro": "Notas dos bastidores: como nossos jogos de quebra-cabeça são feitos, de onde vêm os quebra-cabeças clássicos e o que aprendemos ao criá-los.", "crumb": "Blog", "more": "Mais do blog", "read": "Ler"},
}


# Etiketler (hashtag): yazı modülündeki "tags" anahtarları (en çok 3). Yeni etiket = buraya 4 dilli etiket ekle.
# Dizin sayfasında etiket düğmeleri (JS ile süzer, adres #etiket), yazı sayfasında etiket bağlantıları ve JSON-LD keywords.
TAGLABEL = {
    "algorithms": {"en": "Algorithms", "tr": "Algoritmalar", "es": "Algoritmos", "pt": "Algoritmos"},
    "generation": {"en": "Level generation", "tr": "Bölüm üretimi", "es": "Generación de niveles", "pt": "Geração de níveis"},
    "android": {"en": "Android", "tr": "Android", "es": "Android", "pt": "Android"},
    "compose": {"en": "Jetpack Compose", "tr": "Jetpack Compose", "es": "Jetpack Compose", "pt": "Jetpack Compose"},
    "game-design": {"en": "Game design", "tr": "Oyun tasarımı", "es": "Diseño de juegos", "pt": "Design de jogos"},
    "history": {"en": "History", "tr": "Tarih", "es": "Historia", "pt": "História"},
    "health": {"en": "Health", "tr": "Sağlık", "es": "Salud", "pt": "Saúde"},
    "earthquake": {"en": "Earthquakes", "tr": "Depremler", "es": "Terremotos", "pt": "Terremotos"},
    "astronomy": {"en": "Astronomy", "tr": "Astronomi", "es": "Astronomía", "pt": "Astronomia"},
    "devlog": {"en": "Dev notes", "tr": "Geliştirici notları", "es": "Notas de desarrollo", "pt": "Notas de desenvolvimento"},
    "ads": {"en": "Ads", "tr": "Reklamlar", "es": "Anuncios", "pt": "Anúncios"},
    "ios": {"en": "iOS", "tr": "iOS", "es": "iOS", "pt": "iOS"},
    "tools": {"en": "Tools and calculators", "tr": "Araçlar ve hesaplayıcılar", "es": "Herramientas y calculadoras", "pt": "Ferramentas e calculadoras"},
}
TAGS_ALL = {"en": "All", "tr": "Tümü", "es": "Todas", "pt": "Todas"}
TAG_CSS = ""  # etiket düğmesi stilleri guides.css içinde


def lk(x):
    """esc + nesimapps.com adreslerini tiklanabilir baglantiya cevirir (Dev Tools yazilari)."""
    return re.sub(r'(https://nesimapps\.com/[A-Za-z0-9/_-]+)', r'<a href="\1">\1</a>', esc(x))


LBL = {"en": {"upd": "Updated", "tldr": "In short"}, "tr": {"upd": "Güncellendi", "tldr": "Kısaca"},
       "es": {"upd": "Actualizado", "tldr": "En resumen"}, "pt": {"upd": "Atualizado", "tldr": "Em resumo"}}


def _img_size(rel):
    """blog/img/<yazi-id>/<dosya> boyutu (width/height yazilir: sayfa kaymasi olmasin)."""
    from PIL import Image
    with Image.open(os.path.join(G, rel)) as im:
        return im.size


def block_fig(pid, fg, lang):
    """Bolumde "fig": {"img": "dosya.webp", "alt": "...", "cap": "..."} -> /blog/img/<yazi-id>/dosya.webp (metinsiz gorsel 4 dilde ortak, alt/altyazi dile gore)."""
    rel = f"blog/img/{pid}/{fg['img'].replace('{lang}', lang)}"
    w, h = _img_size(rel)
    cap = f'<figcaption>{lk(fg["cap"])}</figcaption>' if fg.get("cap") else ""
    return f'<figure class="pic"><img src="/{rel}" width="{w}" height="{h}" alt="{esc(fg["alt"])}" loading="lazy">{cap}</figure>'


def block_table(tb):
    """Bolumde "table": {"head": [...], "rows": [[...]], "cap": "..."}; hucre metni lk() ile (adresler baglanti olur)."""
    cap = f'<caption>{lk(tb["cap"])}</caption>' if tb.get("cap") else ""
    head = "<thead><tr>" + "".join(f'<th scope="col">{lk(x)}</th>' for x in tb["head"]) + "</tr></thead>"
    rows = "".join("<tr>" + "".join((f'<th scope="row">{lk(x)}</th>' if i == 0 and tb.get("rowhead") else f"<td>{lk(x)}</td>") for i, x in enumerate(r)) + "</tr>" for r in tb["rows"])
    for r in tb["rows"]:
        assert len(r) == len(tb["head"]), f"tablo satir/sutun sayisi tutmuyor: {r}"
    return f'<div class="tbl"><table>{cap}{head}<tbody>{rows}</tbody></table></div>'


def block_code(code):
    """"error": yazinin basinda tam hata metni; bolumde "code": komut/kod. Dile gore cevrilmez, lk() uygulanmaz."""
    return f'<pre class="code"><code>{esc(code)}</code></pre>'


def tag_links(tags, lang, index_url):
    return '<p class="tags">' + "".join(f'<a href="{index_url}#{tg}">#{esc(TAGLABEL[tg][lang])}</a>' for tg in tags) + "</p>"


def url(lang, slug=""):
    return f"{BASE}/{DIRS[lang]}/" + (f"{slug}/" if slug else "")


def load_posts():
    out = []
    for m in BLOG_MODULES:
        spec = importlib.util.spec_from_file_location("post_" + m, os.path.join(TOOLS, "blog", m + ".py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.POST["_module"] = m
        out.append(mod.POST)
    return out


def related_posts(p, posts, lang, n=6):
    """'More from the blog': ortak etiketlere (nadir etiket = daha yüksek ağırlık, IDF) ve aynı uygulamaya göre en ilgili n yazı.
    Eşitlikte yenilik değil, sabit bir karma sırası kullanılır; böylece iç bağlantılar hep aynı yeni yazılara yığılmaz."""
    import hashlib
    import math
    cnt = {}
    for x in posts:
        for t in x.get("tags", []):
            cnt[t] = cnt.get(t, 0) + 1
    total = len(posts)
    stop = {"how", "what", "the", "and", "for", "with", "from", "game", "games", "your", "why", "app", "guide", "using", "build", "make"}

    def words(x):
        return {w.rstrip("s") for w in x["id"].lower().split("-") if len(w) > 3 and w not in stop}

    def score(x):
        sc = sum(math.log(total / cnt[t]) for t in set(x.get("tags", [])) & set(p.get("tags", [])))
        if p.get("app") and x.get("app") == p.get("app"):
            sc += 3.0
        sc += 1.5 * len(words(p) & words(x))  # kimlikteki ortak anlamlı sözcük (ör. earthquake, pentomino)
        return sc

    def tie(x):
        return hashlib.md5((p["id"] + "|" + x["id"]).encode()).hexdigest()

    cand = [x for x in posts if x["id"] != p["id"] and lang in x]
    ranked = sorted(cand, key=lambda x: (-round(score(x), 6), tie(x)))
    strong = [x for x in ranked if score(x) >= 2.5]  # yalnız gerçekten ilgili olanlar; en az 3 yazı gösterilir
    return (strong if len(strong) >= 3 else ranked[:3])[:n]


def main():
    posts = load_posts()
    videos = BVE.refresh([p["_module"] for p in posts])
    home = {a["slug"]: a for a in json.load(open(os.path.join(TOOLS, "home_data.json"), encoding="utf-8"))}
    pages = []
    index_urls = {l: "/" + DIRS[l] + "/" for l in LANGS}

    def write(path, content):
        full = os.path.join(G, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        open(full, "w", encoding="utf-8", newline="\n").write(content)

    def icon_of(q):
        return home[q["app"]]["icon"] if q.get("app") else "logo.svg"

    def alt_of(q):
        return esc(home[q["app"]]["names"]["en"] + " icon") if q.get("app") else "Nesim Apps"

    for p in posts:
        app = home.get(p.get("app")) if p.get("app") else None
        accent = app.get("tint", "#7FB2FF") if app else "#7FB2FF"
        plangs = [l for l in LANGS if l in p]  # yalnız Türkçe yazılar olabilir
        alternates = {l: url(l, p[l]["slug"]) for l in plangs}
        for lang in plangs:
            c, t, b = p[lang], T[lang], BT[lang]
            canon = alternates[lang]
            feat = os.path.join(G, p["app"], f"feature-{lang}.png") if app else ""
            og_image = f"{BASE}/blog/covers/{p['id']}.webp"
            art = {"@type": "BlogPosting", "headline": c["title"], "description": c["desc"], "inLanguage": lang, "mainEntityOfPage": canon, "image": og_image,
                   "datePublished": p["date"], "dateModified": p.get("updated", p["date"]),
                   "author": {"@type": "Person", "name": "Nesim Razon", "url": BASE + "/", "sameAs": GG.SOCIAL},
                   "publisher": {"@type": "Person", "name": "Nesim Razon", "url": BASE + "/"}}
            ptags = p.get("tags", [])
            for tg in ptags:
                assert tg in TAGLABEL, f"{p['id']}: bilinmeyen etiket {tg}"
            if ptags:
                art["keywords"] = ", ".join(TAGLABEL[tg][lang] for tg in ptags)
            if app:
                art["about"] = {"@type": "SoftwareApplication", "name": app["names"]["en"], "operatingSystem": "Android", "applicationCategory": "GameApplication", "url": BASE + app_url(p["app"], lang)}
            crumbs = {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": t["home"], "item": BASE + home_url(lang)},
                {"@type": "ListItem", "position": 2, "name": b["crumb"], "item": url(lang)},
                {"@type": "ListItem", "position": 3, "name": c["title"], "item": canon}]}
            graph = [art, crumbs]
            faq = c.get("faq") or []
            if faq:
                graph.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
            ld = {"@context": "https://schema.org", "@graph": graph}
            sec = []
            toc_items = []
            for si, s in enumerate(c["sections"], 1):
                toc_items.append((f"s{si}", s["h"]))
                sec.append(f'<h2 id="s{si}">{esc(s["h"])}</h2>')
                for x in s.get("p", []):
                    sec.append(f"<p>{lk(x)}</p>")
                if s.get("code"):
                    sec.append(block_code(s["code"]))
                if s.get("fig"):
                    sec.append(block_fig(p["id"], s["fig"], lang))
                if s.get("table"):
                    sec.append(block_table(s["table"]))
                if s.get("ul"):
                    sec.append("<ul>" + "".join(f"<li>{lk(i)}</li>" for i in s["ul"]) + "</ul>")
                if s.get("box"):
                    sec.append(f'<aside class="box">{lk(s["box"])}</aside>')
                for x in s.get("p2", []):
                    sec.append(f"<p>{lk(x)}</p>")
                if s.get("fig2"):
                    sec.append(block_fig(p["id"], s["fig2"], lang))
            cta = ""
            if app:
                name = app["names"]["en"]
                play = f"https://play.google.com/store/apps/details?id={app['pkg']}&referrer=utm_source%3Dnrazon.github.io%26utm_medium%3Dblog%26utm_campaign%3D{p['id']}"
                badge = "tr" if lang == "tr" else "en"
                cta = (f'<aside class="gcta"><img class="ic" src="/{app["icon"]}" alt="{esc(name)} icon" width="64" height="64">'
                       f'<div class="tx"><b>{esc(t["cta"].format(name=name))}</b><span>{esc(t["cta_sub"])}</span></div>'
                       f'<a class="play" href="{esc(play)}"><img src="/badges/google-play-{badge}.svg" alt="Google Play" width="162" height="48"></a>'
                       f'<a class="small" href="{app_url(p["app"], lang)}">{esc(t["about"].format(name=name))}</a></aside>')
            faqh = ('<section class="faq"><h2 id="faq">' + esc(t["faq"]) + "</h2>" + "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq) + "</section>") if faq else ""
            others = related_posts(p, posts, lang)  # ortak etiket (nadir etiket daha değerli) + aynı uygulama; 22.12.2026
            more = ""
            if others:
                more = ('<section><h2>' + esc(b["more"]) + '</h2><ul class="glist">' + "".join(
                    f'<li><a href="/{DIRS[lang]}/{o[lang]["slug"]}/"><img src="/{icon_of(o)}" alt="{alt_of(o)}" width="48" height="48"><div><b>{esc(o[lang]["title"])}</b></div></a></li>' for o in others) + "</ul></section>")
            if faq:
                toc_items.append(("faq", t["faq"]))
            body = (f'  <div class="artgrid">{toc_html(lang, toc_items)}\n  <article class="guide">\n    <nav class="crumbs" aria-label="breadcrumb"><a href="{home_url(lang)}">{esc(t["home"])}</a> › <a href="{index_urls[lang]}">{esc(b["crumb"])}</a></nav>\n'
                    f'    <h1>{esc(c["title"])}</h1>\n    <p class="by">{esc(t["by"])} · {p["date"]}{(" · " + LBL[lang]["upd"] + " " + p["updated"]) if p.get("updated") else ""}</p>\n    {(tag_links(ptags, lang, index_urls[lang]) + TAG_CSS) if ptags else ""}\n    <img class="cover" src="/blog/covers/{p['id']}.webp" width="1200" height="630" alt="">\n    <p class="lead">{lk(c["intro"])}</p>\n    {('<aside class="tldr"><b>' + LBL[lang]["tldr"] + '</b> ' + lk(c["tldr"]) + '</aside>') if c.get("tldr") else ""}\n    ' + (block_code(c["error"]) + "\n    " if c.get("error") else "") + (BVE.block(videos.get(p["_module"]), p["_module"], c["title"]) + "\n    " if lang == "en" and videos.get(p["_module"]) else "") + "\n    ".join(sec) + f"\n    {cta}\n    {faqh}\n    {more}\n  </article></div>")
            out = head(lang, c["title"], c["desc"], canon, alternates, og_image, ld, accent) + page_shell(lang, alternates, body, "blog")
            write(f"{DIRS[lang]}/{c['slug']}/index.html", out)
            pages.append({"url": canon, "loc": alternates, "default": "en" if "en" in alternates else plangs[0], "hash": content_hash(out)})

    alternates = {l: url(l) for l in LANGS}
    newest_first = sorted(posts, key=lambda q: (q["date"], posts.index(q)), reverse=True)  # blog dizini: en yeni yazi en üstte (16.11.2026)
    for lang in LANGS:
        t, b = T[lang], BT[lang]
        canon = alternates[lang]
        used = [tg for tg in TAGLABEL if any(tg in q.get("tags", []) for q in posts if lang in q)]
        chips = ('<p class="tags"><a href="#" data-tag="">' + esc(TAGS_ALL[lang]) + "</a>" + "".join(
            f'<a href="#{tg}" data-tag="{tg}">#{esc(TAGLABEL[tg][lang])}</a>' for tg in used) + "</p>") if used else ""
        shown = [q for q in newest_first if lang in q]
        ui = BUI[lang]

        def card(i, q):
            tg = q.get("tags", [])
            meta = " · ".join("#" + TAGLABEL[x][lang] for x in tg[:2])
            cv = f'/blog/covers/{q["id"]}.webp' if i == 0 else f'/blog/covers/{q["id"]}-sm.webp'
            dims = ('1200" height="630') if i == 0 else ('600" height="315')
            return (f'<li data-k="{" ".join(tg)}"' + (' class="newest"' if i == 0 else "") + f'><a class="gc" href="/{DIRS[lang]}/{q[lang]["slug"]}/">'
                    f'<img class="cv" src="{cv}" width="{dims}" alt="" loading="{"eager" if i == 0 else "lazy"}">'
                    f'<span class="gb"><span class="gmeta">{esc(meta)}</span><b>{esc(q[lang]["title"])}</b><span class="gd">{esc(q[lang]["desc"])}</span><span class="go">{esc(b["read"])} →</span></span></a></li>')
        items = "".join(card(i, q) for i, q in enumerate(shown))
        list_ld = {"@context": "https://schema.org", "@type": "Blog", "name": b["idx_h1"], "inLanguage": lang, "url": canon, "description": b["idx_desc"],
                   "blogPost": [{"@type": "BlogPosting", "headline": q[lang]["title"], "url": url(lang, q[lang]["slug"]), "datePublished": q["date"]} for q in newest_first if lang in q]}
        body = (f'  <div class="idx">\n    <header class="ph1"><nav class="crumbs" aria-label="breadcrumb"><a href="{home_url(lang)}">{esc(t["home"])}</a> › {esc(b["crumb"])}</nav>\n'
                f'    <h1>{esc(b["idx_h1"])}</h1>\n    <p class="lead">{esc(b["idx_intro"])}</p>{chips}</header>\n'
                f'    <div class="listbar">{count_html(len(shown), ui["one"], ui["other"])}</div>\n'
                f'    <ul class="gcards" data-list data-first="13" data-step="12">{items}</ul>\n    {more_btn(ui["more"], max(len(shown) - 13, 0))}\n  </div>')
        out = head(lang, b["idx_title"], b["idx_desc"], canon, alternates, f"{BASE}/og-v3.png", list_ld, "#7FB2FF").replace('content="article"', 'content="website"').replace(*GG.IDX_LINK) + page_shell(lang, alternates, body, "blog")
        write(f"{DIRS[lang]}/index.html", out)
        pages.append({"url": canon, "loc": alternates, "default": "en", "hash": content_hash(out)})

    json.dump({"pages": pages, "index": index_urls}, open(os.path.join(TOOLS, "_blog_pages.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"gen_blog: {len(posts)} yazı x {len(LANGS)} dil + dizinler")


if __name__ == "__main__":
    main()
