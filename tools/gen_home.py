# Ana sayfa (index.html) üretici betiği. Veri: tools/home_data.json (uygulamalar, 4 dilli ad ve açıklamalar), tools/cardles_hero.svg.
# Kullanım:  py -3 tools/gen_home.py            -> yeni.html (önizleme, noindex)
#            py -3 tools/gen_home.py --yayin    -> index.html
# Yeni uygulama = home_data.json'a satır (status: live|soon, cat: games|apps, showcase: true büyük kart). Sayfayı elle düzenleme, betiği düzenle.
# KORUNAN SÖZLEŞMELER (analytics.js ve gen_site.py buna bağlı):
#   - Uygulama Play bağlantıları "play.google.com/store/apps/details?id=<paket>&referrer=utm_source%3Dnrazon.github.io%26utm_medium%3Dweb" (play_click)
#   - Detay sayfası bağlantıları "<slug>/" (app_open); dil düğmeleri data-lang + setLang(); gen_site.py paket adını data-pkg/data-slug'dan okur
#   - html sınıfı tr|en|es|pt, [lang] gizleme kuralı, data-new-until rozetleri, data-eyes (eyes.js)
import html as H
import json
import os
import sys

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(G, "tools"))
import site_chrome as SC
LANGS = ("tr", "en", "es", "pt")
DATA = json.load(open(os.path.join(G, "tools", "home_data.json"), encoding="utf-8"))
NO_CARD = set()  # Gloplings 19.12.2026 yayinda: cikarildi. Tablelings 13.12.2026 yayinda: cikarildi. Eski: Knotlings 12.12.2026 yayinda: cikarildi. Eski: Dioralings 11.12.2026 yayinda: cikarildi. Eski: ana sayfada karti olmayan slug kumesi (Brassline 13.11.2026: kart acildi)
for _a in DATA:  # yayına çıkınca (status: live) 'çok yakında' içermeyen metin kullanılır
    if _a.get("status") == "live" and _a.get("desc_live"):
        _a["desc"] = _a["desc_live"]
# Kahraman (hero) = o an tanıtılan amiral gemisi. 23.11.2026: Slinglings (önceki hero Tilelings: tools/tilelings_hero.svg + TILELINGS* yedek; ondan önce Beamies)
HERO_SLUG = "slinglings"
HERO_SVG = open(os.path.join(G, "tools", "slinglings_hero.svg"), encoding="utf-8").read()
UTM = "&referrer=utm_source%3Dnrazon.github.io%26utm_medium%3Dweb"


def esc(s):
    return H.escape(s, quote=True)


def more_about(name):
    """'Daha fazla' baglantisi: ekran okuyucu/Lighthouse icin gorunmez ama anlamli ek metin ("Learn more about Sliplines")."""
    d = {"tr": f'Daha fazla<span class="vh">: {name}</span>', "en": f'Learn more<span class="vh"> about {name}</span>',
         "es": f'Más información<span class="vh"> sobre {name}</span>', "pt": f'Saiba mais<span class="vh"> sobre {name}</span>'}
    return L(d, "b")


def L(d, tag="span", cls=""):
    """4 dilli metin: her dil kendi lang etiketli öğesinde (CSS yalnız seçili dili gösterir)."""
    c = f' class="{cls}"' if cls else ""
    return "".join(f'<{tag} lang="{l}"{c}>{d[l]}</{tag}>' for l in LANGS if l in d)


T = {
    "tagline": {"tr": "Güldüren oyunlar,<br>işe yarayan uygulamalar.", "en": "Games that make you smile,<br>apps that get things done.",
                "es": "Juegos que hacen sonreír,<br>apps que sirven de verdad.", "pt": "Jogos que fazem sorrir,<br>apps que resolvem."},
    "eyebrow": {"tr": "Bağımsız mobil uygulama geliştiricisi", "en": "Independent mobile developer", "es": "Desarrollador móvil independiente", "pt": "Desenvolvedor mobile independente"},
    "lead": {"tr": "Nesim Razon'un Android ve iPhone oyunları ve uygulamaları", "en": "Android and iPhone games and apps by Nesim Razon",
             "es": "Juegos y aplicaciones para Android y iPhone de Nesim Razon", "pt": "Jogos e aplicativos para Android e iPhone de Nesim Razon"},
    "nav_games": {"tr": "Oyunlar", "en": "Games", "es": "Juegos", "pt": "Jogos"},
    "nav_apps": {"tr": "Uygulamalar", "en": "Apps", "es": "Apps", "pt": "Apps"},
    "nav_about": {"tr": "Hakkımda", "en": "About", "es": "Acerca de", "pt": "Sobre"},
    "nav_guides": {"tr": "Rehberler", "en": "Guides", "es": "Guías", "pt": "Guias"},
    "nav_blog": {"tr": "Yazılar", "en": "Blog", "es": "Blog", "pt": "Blog"},
    "h_games": {"tr": "Oyunlar", "en": "Games", "es": "Juegos", "pt": "Jogos"},
    "h_games_sub": {"tr": "Kısa molalar için, uzun süre bırakamayacağın oyunlar. Hepsi ücretsiz.", "en": "Games for short breaks you won't want to put down. All free.",
                    "es": "Juegos para pausas cortas que no querrás soltar. Todos gratis.", "pt": "Jogos para pausas curtas que você não vai querer largar. Todos grátis."},
    "h_apps": {"tr": "Uygulamalar", "en": "Apps", "es": "Apps", "pt": "Apps"},
    "h_apps_sub": {"tr": "Gündelik işler için küçük yardımcılar.", "en": "Small helpers for everyday tasks.", "es": "Pequeños ayudantes para el día a día.", "pt": "Pequenos ajudantes para o dia a dia."},
    "h_arcade": {"tr": "Arcade ve Sevimli", "en": "Arcade & Cozy", "es": "Arcade y acogedor", "pt": "Arcade e aconchegante"},
    "h_arcade_sub": {"tr": "Büyük karakterli küçük dünyalar.", "en": "Little worlds with big characters.", "es": "Mundos pequeños con grandes personajes.", "pt": "Mundos pequenos com grandes personagens."},
    "h_puzzle": {"tr": "Bulmaca ve Zeka", "en": "Puzzle & Brain", "es": "Puzles y mente", "pt": "Quebra-cabeças e mente"},
    "h_puzzle_sub": {"tr": "Kaydır, birleştir, bağla, çöz.", "en": "Slide, merge, connect, solve.", "es": "Desliza, combina, conecta, resuelve.", "pt": "Deslize, combine, conecte, resolva."},
    "h_cards": {"tr": "Kart ve Şans", "en": "Cards & Chance", "es": "Cartas y suerte", "pt": "Cartas e sorte"},
    "h_cards_sub": {"tr": "Solitaire, tombala ve klasikler. Casino tarzı oyunlar 18+ ve yalnızca oyun jetonu kullanır.", "en": "Solitaire, bingo and classics. Casino-style games are 18+ and use play chips only.",
                    "es": "Solitario, bingo y clásicos. Los juegos de casino son 18+ y solo usan fichas de juego.", "pt": "Paciência, bingo e clássicos. Jogos estilo cassino são 18+ e usam apenas fichas de jogo."},
    "chip_tools": {"tr": "Web araçları", "en": "Web tools", "es": "Herramientas web", "pt": "Ferramentas web"},
    "cta_browse": {"tr": "Oyunlara göz at", "en": "Browse games", "es": "Ver los juegos", "pt": "Ver os jogos"},
    "cta_new": {"tr": "Yeni: {name}", "en": "New: {name}", "es": "Nuevo: {name}", "pt": "Novo: {name}"},
    "h_soon": {"tr": "Çok yakında", "en": "Coming soon", "es": "Próximamente", "pt": "Em breve"},
    "soonchip": {"tr": "YAKINDA", "en": "COMING SOON", "es": "PRÓXIMAMENTE", "pt": "EM BREVE"},
    "new": {"tr": "YENİ", "en": "NEW", "es": "NUEVO", "pt": "NOVO"},
    "newgame": {"tr": "YENİ OYUN", "en": "NEW GAME", "es": "JUEGO NUEVO", "pt": "JOGO NOVO"},
    "popular": {"tr": "POPÜLER", "en": "POPULAR", "es": "POPULAR", "pt": "POPULAR"},
    "more": {"tr": "Daha fazla", "en": "Learn more", "es": "Más información", "pt": "Saiba mais"},
    "play_alt": {"tr": "Google Play'den indir", "en": "Get it on Google Play", "es": "Get it on Google Play", "pt": "Get it on Google Play"},
    "privacy": {"tr": "Gizlilik Politikası", "en": "Privacy Policy", "es": "Política de privacidad", "pt": "Política de privacidade"},
    "h_about": {"tr": "Merhaba, ben Nesim.", "en": "Hi, I'm Nesim.", "es": "Hola, soy Nesim.", "pt": "Olá, eu sou o Nesim."},
    "about": {"tr": "Android ve iPhone için bağımsız bir geliştiriciyim. Oyunlarımı ve uygulamalarımı tek başıma tasarlıyor, yazıyor ve yayınlıyorum. Çoğu ücretsiz ve hiçbiri hesap açmanı istemiyor. Önerin ya da bir hata bildirimin olursa yaz, hepsini okurum.",
              "en": "I'm an independent mobile developer, building for Android and iPhone. I design, build and publish my games and apps on my own. Most are free and none of them asks you to create an account. If you have a suggestion or a bug report, write to me, I read every message.",
              "es": "Soy un desarrollador móvil independiente: programo para Android y iPhone. Diseño, programo y publico mis juegos y apps yo solo. La mayoría son gratis y ninguna te pide crear una cuenta. Si tienes una sugerencia o un error que contar, escríbeme: leo todos los mensajes.",
              "pt": "Sou um desenvolvedor mobile independente: programo para Android e iPhone. Eu mesmo projeto, programo e publico meus jogos e apps. A maioria é grátis e nenhum pede que você crie uma conta. Se tiver uma sugestão ou um erro para relatar, escreva para mim: leio todas as mensagens."},
    "email": {"tr": "E-posta gönder", "en": "Send an email", "es": "Enviar un correo", "pt": "Enviar e-mail"},
    "contact": {"tr": "İletişim", "en": "Contact", "es": "Contacto", "pt": "Contato"},
    "webprivacy": {"tr": "Site gizliliği", "en": "Website privacy", "es": "Privacidad del sitio", "pt": "Privacidade do site"},
    "demo": {"tr": "Tarayıcıda dene", "en": "Try it here", "es": "Pruébalo aquí", "pt": "Experimente aqui"},
    "demotitle": {"tr": "Tic-Tac-Toe: tarayıcıda dene", "en": "Tic-Tac-Toe: try it in your browser", "es": "Tic-Tac-Toe: pruébalo en el navegador", "pt": "Tic-Tac-Toe: experimente no navegador"},
    "demotitlecalisan": {"tr": "Çalışan Asistanı: tarayıcıda dene", "en": "Çalışan Asistanı: try it in your browser", "es": "Çalışan Asistanı: pruébalo en el navegador", "pt": "Çalışan Asistanı: experimente no navegador"},
    "demotitlegrumblings": {"tr": "Grumblings: tarayıcıda dene", "en": "Grumblings: try it in your browser", "es": "Grumblings: pruébalo en el navegador", "pt": "Grumblings: experimente no navegador"},
    "demotitle2048": {"tr": "2048: tarayıcıda dene", "en": "2048: try it in your browser", "es": "2048: pruébalo en el navegador", "pt": "2048: experimente no navegador"},
    "qr": {"tr": "QR ile yükle", "en": "Install via QR", "es": "Instalar con QR", "pt": "Instalar com QR"},
    "qrshort": {"tr": "QR", "en": "QR", "es": "QR", "pt": "QR"},
    "qrscan": {"tr": "Telefonunla tara", "en": "Scan with your phone", "es": "Escanea con tu móvil", "pt": "Escaneie com o celular"},
    "allprivacy": {"tr": "Uygulama gizlilik politikaları", "en": "App privacy policies", "es": "Políticas de privacidad de las apps", "pt": "Políticas de privacidade dos apps"},
}
CARDLES = {
    "tr": "Dört klasik solitaire tek uygulamada: sevimli yüzlü kartlarla Klondike, Spider, FreeCell ve TriPeaks. Günlük meydan okuma, seriler, ipuçları ve temalar.",
    "en": "Four classic solitaire games in one app, played with cards that have cute faces: Klondike, Spider, FreeCell and TriPeaks. A daily challenge, streaks, hints and themes.",
    "es": "Cuatro solitarios clásicos en una sola app, con cartas de caritas adorables: Klondike, Spider, FreeCell y TriPeaks. Reto diario, rachas, pistas y temas.",
    "pt": "Quatro paciências clássicas em um só app, com cartas de carinhas fofas: Klondike, Spider, FreeCell e TriPeaks. Desafio diário, sequências, dicas e temas.",
}
TILELINGS_TAG = {"tr": "Sevimli Mahjong bulmacaları", "en": "Cute Mahjong puzzles", "es": "Puzles de Mahjong adorables", "pt": "Quebra-cabeças de Mahjong fofos"}
TILELINGS = {
    "tr": "Sevimli taşlarla rahatlatıcı bir Mahjong koleksiyonu: klasik Mahjong Solitaire, Connect ve Taş Eşleştirme; üstüne her gün yeni bir üçlü ve 5 dakikalık Zamana Karşı. 53 yerleşim, 150 Connect, 300 Taş Eşleştirme seviyesi.",
    "en": "A cozy Mahjong collection with cute tiles: classic Mahjong Solitaire, Connect and Tile Match, plus a fresh daily trio and a 5-minute Time Attack. 53 layouts, 150 Connect levels and 300 Tile Match levels.",
    "es": "Una acogedora colección de Mahjong con fichas adorables: Mahjong Solitario clásico, Connect y Tile Match, más un trío diario nuevo y una Contrarreloj de 5 minutos. 53 diseños, 150 niveles de Connect y 300 de Tile Match.",
    "pt": "Uma coleção de Mahjong aconchegante com peças fofas: Mahjong Paciência clássico, Connect e Tile Match, mais um trio diário novo e um Contra o Tempo de 5 minutos. 53 layouts, 150 níveis de Connect e 300 de Tile Match.",
}
TILELINGS_CHIPS = {
    "tr": ["53 yerleşim", "150 Connect", "300 Taş Eşleştirme", "Ücretsiz"],
    "en": ["53 layouts", "150 Connect levels", "300 Tile Match levels", "Free"],
    "es": ["53 diseños", "150 niveles Connect", "300 Tile Match", "Gratis"],
    "pt": ["53 layouts", "150 níveis Connect", "300 Tile Match", "Grátis"],
}
SLINGLINGS_TAG = {"tr": "Uzayda sevimli postacılar fırlat!", "en": "Sling cute couriers through space!", "es": "¡Lanza carteros adorables por el espacio!", "pt": "Lance carteiros fofos pelo espaço!"}
SLINGLINGS = {
    "tr": "Yuvarlak, tüylü postacıları sapanla uzaya fırlat: geri çek, nişan al, bırak. Gezegenler çekimle atışı büker, sen de mektubu parlayan posta kutusuna ulaştırırsın. 24 rota, her biri kendi numarasına sahip 11 postacı ve her gün yeni bir Günün Mektubu. Süre ve can yok, internetsiz de oynanır.",
    "en": "Sling fluffy mail couriers across space: pull back, aim and let go. Planets bend every shot with gravity, and you deliver the letter to the glowing mailbox. 24 routes, 11 couriers with their own tricks and a fresh Daily Letter every day. No timer, no lives, and it plays offline.",
    "es": "Lanza mensajeros peludos por el espacio: tira hacia atrás, apunta y suelta. Los planetas curvan cada tiro con su gravedad y tú entregas la carta en el buzón brillante. 24 rutas, 11 mensajeros con sus propios trucos y una Carta del Día nueva cada día. Sin tiempo ni vidas, y funciona sin conexión.",
    "pt": "Lance carteiros fofinhos pelo espaço: puxe para trás, mire e solte. Os planetas curvam cada tiro com a gravidade e você entrega a carta na caixa de correio brilhante. 24 rotas, 11 carteiros com truques próprios e uma Carta do Dia nova todo dia. Sem cronômetro nem vidas, e funciona offline.",
}
SLINGLINGS_CHIPS = {
    "tr": ["24 rota", "11 postacı", "Süre ve can yok", "Ücretsiz"],
    "en": ["24 routes", "11 couriers", "No timer, no lives", "Free"],
    "es": ["24 rutas", "11 mensajeros", "Sin tiempo ni vidas", "Gratis"],
    "pt": ["24 rotas", "11 carteiros", "Sem cronômetro nem vidas", "Grátis"],
}
BEAMIES_TAG = {"tr": "Uzaylıları eve ışınla!", "en": "Beam the aliens home!", "es": "¡Lleva a los alienígenas a casa!", "pt": "Leve os alienígenas para casa!"}
BEAMIES = {
    "tr": "Sevimli uzaylılar sadece eve dönmek istiyor, onları ışınlayan kapılar sende. Renkli kapıları kaydır, aynı renkteki uzaylıları topla ve eve ışınla: Ay'dan Galaksi'ye 400 bölüm, süre ve can yok.",
    "en": "Cute aliens just want to go home, and you hold the gates that beam them there. Slide colorful gates, sweep up aliens of the same color and beam them home: 400 levels from the Moon to the Galaxy, no timer, no lives.",
    "es": "Los alienígenas solo quieren volver a casa y tú manejas las puertas que los teletransportan. Desliza puertas de colores, recoge a los alienígenas del mismo color y llévalos a casa: 400 niveles de la Luna a la Galaxia, sin tiempo ni vidas.",
    "pt": "Os alienígenas só querem voltar para casa e você controla os portais que os levam. Deslize portais coloridos, recolha os alienígenas da mesma cor e leve-os para casa: 400 fases da Lua à Galáxia, sem cronômetro nem vidas.",
}
BEAMIES_CHIPS = {
    "tr": ["400 bölüm", "3 yıldız", "Süre ve can yok", "Ücretsiz"],
    "en": ["400 levels", "3 stars each", "No timer, no lives", "Free"],
    "es": ["400 niveles", "3 estrellas", "Sin tiempo ni vidas", "Gratis"],
    "pt": ["400 fases", "3 estrelas", "Sem cronômetro nem vidas", "Grátis"],
}
CARDLES_TAG = {"tr": "Güldüren solitaire", "en": "Solitaire that makes you smile", "es": "El solitario que te hace sonreír", "pt": "Paciência que faz você sorrir"}
SHOW_TAG = {  # büyük oyun kartlarının kısa sloganı
    "sliplines": {"tr": "Okları doğru sırayla kaydır", "en": "Slide the arrows out in order", "es": "Saca las flechas en orden", "pt": "Deslize as setas na ordem certa"},
    "cubbles": {"tr": "Sevimli yüzlü blok bulmaca", "en": "A block puzzle with cute faces", "es": "Puzle de bloques con caritas", "pt": "Quebra-cabeça de blocos com carinhas"},
}
PLAY_DEV = "https://play.google.com/store/apps/dev?id=4632277715794688965"
SOCIAL = [("LinkedIn", "https://www.linkedin.com/in/nesimrazon/"), ("X", "https://x.com/nrazon"), ("Instagram", "https://www.instagram.com/nesimapps/"), ("Facebook", "https://www.facebook.com/nesimapps"), ("YouTube", "https://www.youtube.com/@NesimApps"), ("DEV.to", "https://dev.to/nesimrazon"), ("Medium", "https://medium.com/@nesim.razon")]


def darken(hexc, f):
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02X%02X%02X" % (int(r * f), int(g * f), int(b * f))


def play_url(pkg):
    return f"https://play.google.com/store/apps/details?id={pkg}{UTM}"


def badge(pkg):
    imgs = "".join(f'<img lang="{l}" src="badges/google-play-{"tr" if l == "tr" else "en"}.svg" alt="{esc(T["play_alt"][l])}">' for l in LANGS)
    return f'<a class="play" href="{play_url(pkg)}">{imgs}</a>'


IOS = json.load(open(os.path.join(G, "tools", "ios_apps.json"), encoding="utf-8"))
def apple_url(v):
    """tools/ios_apps.json değeri: "<Apple ID>" (genel bağlantı, ziyaretçinin mağazasına yönlenir) ya da "<ülke>:<Apple ID>" (yalnız o mağazada yayında olan uygulama: örn. Şans Oyunları "tr:1438867538"; genel bağlantı başka ülkelerde 404 verir)."""
    if ":" in str(v):
        c, i = str(v).split(":", 1)
        return f"https://apps.apple.com/{c}/app/id{i}"
    return f"https://apps.apple.com/app/id{v}"


def badge_ios(slug):
    """App Store rozeti (yalnız App Store'da yayında olan uygulamalarda: tools/ios_apps.json)."""
    if slug not in IOS:
        return ""
    imgs = "".join(f'<img lang="{l}" src="badges/app-store-{"tr" if l == "tr" else "en"}.svg" alt="{"App Store'dan indir" if l == "tr" else "Download on the App Store"}">' for l in LANGS)
    return f'<a class="play appstore" href="{apple_url(IOS[slug])}">{imgs}</a>'


def shots_for(slug, lang):
    ext = "jpg" if slug == "sliplines" else "png"
    return f"{slug}/shots/{lang}/%02d.{ext}"


def app_name(slug):
    for a in DATA:
        if a["slug"] == slug:
            return a["names"].get("en") or next(iter(a["names"].values()))
    return slug


def shot_imgs(slug, picks):
    out = []
    for n in picks:
        for l in LANGS:
            d = "en" if (slug == "cubbles" and l in ("es", "pt")) else l
            out.append(f'<img class="shot" lang="{l}" src="{shots_for(slug, d) % n}" alt="{esc(app_name(slug))} screenshot {n}" loading="lazy" width="150" height="267">')
    return "".join(out)


def badge_new(until, key="new"):
    return f' <span class="badge" data-new-until="{until}">{L(T[key])}</span>' if until else ""


GLYPH = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M3 3h8v8H3zm2 2v4h4V5zm8-2h8v8h-8zm2 2v4h4V5zM3 13h8v8H3zm2 2v4h4v-4zm10-2h2v2h-2zm-2 2h2v2h-2zm4 0h2v2h-2zm-2 2h2v2h-2zm4 0h2v2h-2zm-4 2h2v2h-2z"/></svg>'


QRSCAN_IOS = {"tr": "Kamerayla tara: Android'de Google Play, iPhone'da App Store açılır", "en": "Scan with your camera: opens Google Play on Android, the App Store on iPhone", "es": "Escanea con la cámara: abre Google Play en Android y App Store en iPhone", "pt": "Escaneie com a câmera: abre o Google Play no Android e a App Store no iPhone", "fr": "Scannez avec l'appareil photo : ouvre Google Play sur Android, l'App Store sur iPhone"}


def qr_html(slug, short=False):
    """Masaüstü ziyaretçiler için "QR ile yükle" (CSS yalnız fare olan geniş ekranlarda gösterir). QR: tools/gen_qr.py ile üretilen qr/<slug>.svg"""
    if not os.path.exists(os.path.join(G, "qr", slug + ".svg")):
        return ""
    lab = L(T["qrshort" if short else "qr"])
    return (f'<details class="qr" data-qr="{slug}"><summary aria-label="QR">{GLYPH}{lab}</summary><div class="qrpop">'
            f'<img src="qr/{slug}.svg" alt="QR code: install {esc(app_name(slug))}" width="183" height="183" loading="lazy">{L(QRSCAN_IOS if slug in IOS else T["qrscan"], "p")}</div></details>')


# Tarayıcı demosu olan oyunlar: slug -> (panel kimliği, betik). Betik ilk açılışta yüklenir.
DEMOS = {"tictactoe": ("ttt-demo", "ttt.js?v=2"), "game2048": ("g2048-demo", "g2048.js?v=1"), "calisan": ("calisan-demo", "calisan.js?v=4"), "grumblings": ("grumblings-demo", "grumblings.js?v=2")}


def demo_btn(slug):
    """Tarayıcı demosu olan oyunlarda kartta 'Tarayıcıda dene' düğmesi (panel DEMOS'taki kimlikle)."""
    if slug not in DEMOS:
        return ""
    panel, src = DEMOS[slug]
    return (f'<button type="button" class="gp demo" data-demo-toggle="{slug}" data-demo-src="{src}" aria-expanded="false" aria-controls="{panel}">'
            f'▶ {L(T["demo"])}</button>')


def show_card(a):
    s = a["slug"]
    pk = a["pkg"]
    picks = {"sliplines": (1, 2), "cubbles": (1, 2)}[s]
    c1, c2 = darken(a["tint"], .42), darken(a["tint"], .78)
    desc = {l: a["desc"][l] for l in LANGS}
    return f'''    <article class="show" style="--a:{c1};--b:{c2}" data-slug="{s}" data-pkg="{pk}">
      <img class="icon" src="{a["icon"]}" alt="{esc(app_name(a["slug"]))} icon" width="64" height="64" loading="lazy">
      <div class="txt">
        <h3><a class="stretch" href="{s}/">{esc(a["names"]["en"])}</a>{badge_new(a["new"])}</h3>
        <p class="stag">{L(SHOW_TAG[s])}</p>
        {L(desc, "p", "sdesc")}
        <div class="links">{badge(pk)}{badge_ios(s)}{qr_html(s)}<a class="small" href="{s}/">{more_about(esc(a["names"]["en"]))}</a></div>
      </div>
      <div class="shots" aria-hidden="true">{shot_imgs(s, picks)}</div>
    </article>'''


def tool_card(a):
    s, pk = a["slug"], a["pkg"]
    chip = f' <span class="chip pop">{L(T["popular"])}</span>' if a.get("popular") else ""
    chip += badge_new(a["new"]).replace('class="badge"', 'class="badge"') if a["new"] else ""
    return f'''      <article class="tool" style="--tint:{a["tint"]}" data-slug="{s}" data-pkg="{pk}">
        <img class="icon" src="{a["icon"]}" alt="{esc(app_name(a["slug"]))} icon" width="64" height="64" loading="lazy">
        <div class="tbody">
          <h3><a class="stretch" href="{s}/">{L(a["names"])}</a>{chip}</h3>
          {L(a["desc"], "p")}
          <div class="gprow{" dual" if s in IOS else ""}"><a class="gp" href="{play_url(pk)}"><svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="M5 3.5v17l15-8.5z" fill="currentColor"/></svg>Google Play</a>{(f'<a class="gp" href="{apple_url(IOS[s])}">App Store</a>' if s in IOS else "")}{qr_html(s, short=True)}{demo_btn(s)}</div>
        </div>
      </article>'''


def soon_card(a):
    s = a["slug"]
    return f'''      <article class="tool soon" style="--tint:{a["tint"]}" data-slug="{s}">
        <img class="icon" src="{a["icon"]}" alt="{esc(app_name(a["slug"]))} icon" width="64" height="64" loading="lazy">
        <div class="tbody">
          <h3>{esc(a["names"]["en"])} <span class="chip">{L(T["soonchip"])}</span></h3>
          {L(a["desc"], "p")}
          <a class="small" href="{s}/privacy.html#tr" lang="tr">{T["privacy"]["tr"]}</a><a class="small" href="{s}/privacy.html#en" lang="en">{T["privacy"]["en"]}</a><a class="small" href="{s}/privacy.html#en" lang="es">{T["privacy"]["es"]}</a><a class="small" href="{s}/privacy.html#en" lang="pt">{T["privacy"]["pt"]}</a>
        </div>
      </article>'''


CSS = r'''
  :root { --accent:#8E6CF0; }
  :root[data-theme="light"] { --accent:#6A45D8; }
  * { box-sizing: border-box; }
  html { scroll-behavior:smooth; scroll-padding-top:76px; }
  body { margin:0; background:var(--bg); color:var(--text); font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; }
  main { max-width:1180px; margin:0 auto; padding:0 20px 56px; }
  a { color:var(--link); }
  a:focus-visible, button:focus-visible { outline:3px solid var(--link); outline-offset:2px; }
  .sr { position:absolute; width:1px; height:1px; overflow:hidden; clip:rect(0 0 0 0); white-space:nowrap; }
  .lang { display:flex; background:var(--card); border-radius:999px; padding:3px; flex:none; box-shadow:var(--shadow); }
  .lang button { border:0; background:none; color:var(--dim); font:inherit; font-weight:700; font-size:14px; min-height:40px; padding:0 14px; border-radius:999px; cursor:pointer; }
  .lang button[aria-pressed="true"] { background:var(--text); color:var(--bg); }
  .lang a { color:var(--dim); font-weight:700; font-size:14px; min-height:40px; display:inline-flex; align-items:center; padding:0 14px; border-radius:999px; text-decoration:none; }
  .lang a[aria-current] { background:var(--text); color:var(--bg); }
  /* Sahne: karakterli giriş */
  .stage { position:relative; overflow:hidden; background:radial-gradient(900px 520px at 78% 40%,var(--glow1) 0%,transparent 70%),radial-gradient(600px 400px at 8% 100%,var(--glow2) 0%,transparent 70%),var(--bg); }
  .stagein { max-width:1180px; margin:0 auto; padding:44px 20px 28px; display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1.15fr); gap:20px; align-items:center; min-height:460px; }
  .stage h1 { font-size:clamp(38px,5.8vw,68px); line-height:1.04; letter-spacing:-.025em; margin:0 0 16px; font-weight:900; color:var(--hero-text); }
  .stage .lead { color:var(--hero-dim); font-size:19px; max-width:32ch; margin:0 0 24px; }
  .cta { display:flex; gap:12px; flex-wrap:wrap; }
  .btn { display:inline-flex; align-items:center; min-height:48px; padding:0 24px; border-radius:999px; font-weight:800; text-decoration:none; }
  .btn.p { background:#FFD166; color:#3A2A00; }
  .btn.s { border:2px solid var(--dim); color:var(--text); }
  .cast { position:relative; height:400px; }
  .cast img { position:absolute; height:auto; filter:drop-shadow(0 18px 24px rgba(0,0,0,.4)); animation:bob 5s ease-in-out infinite; }
  .cast .c1 { width:150px; left:2%; top:8px; animation-delay:-1s; }
  .cast .c2 { width:200px; left:34%; top:0; z-index:3; }
  .cast .c3 { width:120px; left:80%; top:6px; animation-delay:-3s; }
  .cast .c4 { width:140px; left:0; top:150px; z-index:3; animation-delay:-4s; }
  .cast .c5 { width:140px; left:68%; top:125px; z-index:2; animation-delay:-2s; }
  .cast .c6 { width:200px; left:29%; top:150px; z-index:4; animation-delay:-1.5s; }
  .cast .c7 { width:150px; left:70%; top:262px; z-index:4; animation-delay:-2.5s; }
  .cast .c8 { width:150px; left:44%; top:296px; z-index:5; animation-delay:-3.5s; }
  .cast .c9 { width:115px; left:9%; top:288px; z-index:4; animation-delay:-0.5s; }
  @keyframes bob { 0%,100% { transform:translateY(0) rotate(-2deg); } 50% { transform:translateY(-14px) rotate(2deg); } }
  /* Kategori çipleri ve raflar */
  .cats { display:flex; gap:8px; flex-wrap:wrap; margin:26px 0 0; }
  .cats a { padding:0 18px; min-height:44px; display:inline-flex; align-items:center; border-radius:999px; background:var(--card); border:1px solid var(--line); color:var(--text); font-weight:750; font-size:15px; text-decoration:none; }
  .cats a:hover { background:var(--chip); }
  .shelf { margin-top:44px; scroll-margin-top:76px; }
  .sec { margin:0; font-size:clamp(26px,3.2vw,36px); letter-spacing:-.015em; line-height:1.2; }
  .sec + .sub { color:var(--dim); margin:4px 0 18px; }
  .sub a { font-weight:700; }
  /* Kartlar */
  .tools { display:grid; gap:16px; grid-template-columns:minmax(0,1fr); }
  @media (min-width:700px) { .tools { grid-template-columns:repeat(2,minmax(0,1fr)); } }
  @media (min-width:1000px) { .tools { grid-template-columns:repeat(3,minmax(0,1fr)); } }
  .tool { position:relative; display:flex; gap:14px; align-items:flex-start; background:var(--card); border:2px solid color-mix(in srgb,var(--tint,var(--accent)) 55%,transparent); border-radius:22px; padding:16px; box-shadow:var(--shadow); transition:transform .25s cubic-bezier(.3,1.6,.5,1); }
  .tool:hover { transform:translateY(-5px); }
  .tool .icon { width:64px; height:64px; border-radius:16px; flex:none; box-shadow:0 3px 10px rgba(0,0,0,.25); }
  .tbody { min-width:0; flex:1; }
  .tool h3 { margin:0 0 4px; font-size:19px; line-height:1.25; font-weight:850; letter-spacing:-.01em; }
  .stretch { color:var(--text); text-decoration:none; }
  .stretch::after { content:""; position:absolute; inset:0; border-radius:22px; }
  .tool p { margin:0 0 12px; color:var(--dim); font-size:14.5px; line-height:1.5; display:-webkit-box; -webkit-line-clamp:3; -webkit-box-orient:vertical; overflow:hidden; }
  .badge { display:inline-block; background:#FFD166; color:#3A2A00; font-size:11px; font-weight:800; letter-spacing:.07em; padding:3px 10px; border-radius:999px; margin-left:8px; position:relative; top:-2px; }
  .chip { display:inline-block; vertical-align:middle; background:var(--chip); color:var(--dim); font-size:11px; font-weight:800; letter-spacing:.06em; padding:3px 9px; border-radius:999px; margin-left:6px; position:relative; top:-1px; }
  .chip.pop { background:#6A4AD4; color:#fff; }
  .demo-panel { margin-top:14px; background:var(--card); border-radius:22px; padding:22px; box-shadow:var(--shadow); }
  .demo-panel h3 { margin:0 0 14px; font-size:18px; }
  .tool:has(.qr[open]) { z-index:40; }
  .gprow { display:flex; flex-wrap:wrap; gap:8px; align-items:center; }
  .gp { position:relative; z-index:2; display:inline-flex; align-items:center; gap:6px; min-height:36px; font:inherit; font-size:13.5px; font-weight:750; color:#fff; background:#0b0d18; text-decoration:none; padding:0 14px; border:1px solid rgba(255,255,255,.25); border-radius:999px; cursor:pointer; }
  :root[data-theme="light"] .gp { border-color:transparent; }
  .gp:hover { background:#1a1f3a; }
  .gp.demo { background:var(--chip); color:var(--text); border-color:var(--line); }
  /* Google Play + App Store + QR üç sütunlu kartta tek satıra sığsın: simgesiz, dar hap, QR yalnız simge */
  .gprow.dual { gap:6px; }
  .gprow.dual .gp { padding:0 11px; font-size:12.5px; }
  .gprow.dual .gp svg { display:none; }
  .gprow.dual .qr summary { padding:0 10px; }
  .gprow.dual .qr summary > span { display:none; }
  .tool.soon { border-style:dashed; border-left-style:solid; box-shadow:none; background:transparent; border-top:1.5px dashed var(--line); border-right:1.5px dashed var(--line); border-bottom:1.5px dashed var(--line); }
  .tool.soon:hover { transform:none; }
  .tool.soon .small { margin-right:10px; position:relative; z-index:2; }
  .links { display:flex; flex-wrap:wrap; gap:8px 14px; align-items:center; }
  .small { color:var(--link); font-size:14px; }
  .vh { position:absolute; width:1px; height:1px; overflow:hidden; clip:rect(0 0 0 0); white-space:nowrap; }
  .toolicon { display:grid; place-items:center; background:var(--chip); }
  .toolicon svg { width:34px; height:34px; }
  /* QR ile yükle: yalnız fare olan geniş ekranlarda (masaüstü); telefonda Play rozeti yeterli */
  .qr { display:none; position:relative; z-index:2; }
  @media (hover:hover) and (pointer:fine) and (min-width:900px) { .qr { display:inline-block; } }
  .qr summary { list-style:none; cursor:pointer; display:inline-flex; align-items:center; gap:6px; min-height:36px; font-size:13.5px; font-weight:750; padding:0 12px; border-radius:999px; background:var(--chip); color:var(--text); user-select:none; }
  .qr summary::-webkit-details-marker { display:none; }
  .qr summary svg { width:14px; height:14px; flex:none; }
  .qr summary:hover, .qr[open] summary { background:var(--line); }
  .qrpop { position:absolute; left:0; bottom:calc(100% + 10px); z-index:30; width:211px; padding:14px 14px 10px; background:#fff; color:#171A2B; border-radius:16px; box-shadow:0 10px 32px rgba(0,0,0,.4); text-align:center; }
  .qrpop img { display:block; width:183px; height:183px; margin:0 auto 6px; }
  .qrpop p { margin:0; font-size:13px; font-weight:700; line-height:1.3; color:#171A2B; }
  /* Hakkımda */
  .about { margin-top:48px; display:flex; flex-wrap:wrap; gap:22px 28px; align-items:center; background:var(--card); border-radius:26px; padding:26px; box-shadow:var(--shadow); }
  .about img { width:96px; height:96px; border-radius:50%; flex:none; object-fit:cover; box-shadow:0 4px 14px rgba(0,0,0,.3); }
  .about .abody { flex:1 1 320px; min-width:0; }
  .about h2 { margin:0 0 8px; font-size:26px; line-height:1.2; }
  .about p { margin:0 0 16px; color:var(--dim); }
  .contacts { display:flex; flex-wrap:wrap; gap:8px; }
  .contacts a { display:inline-flex; align-items:center; min-height:40px; text-decoration:none; font-weight:700; font-size:14.5px; padding:0 16px; border-radius:999px; background:var(--chip); color:var(--text); }
  .contacts a.main { background:#FFD166; color:#3A2A00; }
  .contacts a:hover { filter:brightness(1.08); }
  /* Alt bilgi */
  footer { color:var(--dim); font-size:14px; margin-top:36px; }
  footer .row { display:flex; flex-wrap:wrap; gap:6px 14px; align-items:center; }
  footer details { margin-top:12px; }
  footer summary { cursor:pointer; font-weight:600; }
  footer ul { list-style:none; padding:0; margin:10px 0 0; display:grid; gap:4px 18px; grid-template-columns:repeat(auto-fill,minmax(220px,1fr)); }
  /* Dil: <html class="tr"> ya da "en"; diğer dildeki metinler gizlenir. */
  html.tr [lang]:not([lang="tr"]):not(html), html.en [lang]:not([lang="en"]):not(html), html.es [lang]:not([lang="es"]):not(html), html.pt [lang]:not([lang="pt"]):not(html) { display:none; }
  [hidden] { display:none !important; }
  @media (prefers-reduced-motion: reduce) { html { scroll-behavior:auto; } .cast img { animation:none; } .tool { transition:none; } .tool:hover { transform:none; } }
  @media (max-width:900px) { .stagein { grid-template-columns:minmax(0,1fr); min-height:0; } .cast { width:700px; height:400px; transform:scale(.5); transform-origin:0 0; margin-bottom:-190px; } }
  @media (max-width:560px) { .stagein { padding-top:28px; } .about { padding:20px; } }
'''

JS = r'''
  // Seçim kaydedildiyse o, yoksa tarayıcının dili (Türkçe değilse İngilizce).
  (function () {
    var lang;
    try { lang = localStorage.getItem("lang"); } catch (e) {}
    if (["tr", "en", "es", "pt"].indexOf(lang) < 0) { var n = (navigator.language || "en").toLowerCase().slice(0, 2); lang = ["tr", "es", "pt"].indexOf(n) >= 0 ? n : "en"; }
    document.documentElement.className = lang;
    document.documentElement.lang = lang;
  })();
  function setLang(lang) {
    document.documentElement.className = lang;
    document.documentElement.lang = lang;
    try { localStorage.setItem("lang", lang); } catch (e) {}
    document.querySelectorAll(".lang button").forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.lang === lang); });
  }
  // QR açılırken: dışarı tıklayınca ya da Esc ile kapanır (aynı anda yalnız biri açık).
  document.addEventListener("click", function (e) { document.querySelectorAll("details.qr[open]").forEach(function (d) { if (!d.contains(e.target)) d.removeAttribute("open"); }); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") document.querySelectorAll("details.qr[open]").forEach(function (d) { d.removeAttribute("open"); }); });
  // Tarayıcı demosu: kartta düğme; ilk açılışta ilgili betik yüklenir (gerekmedikçe indirilmez).
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-demo-toggle]");
    if (!b) return;
    var panel = document.getElementById(b.getAttribute("aria-controls"));
    var open = panel.hidden;
    panel.hidden = !open;
    b.setAttribute("aria-expanded", open);
    var id = "demo-js-" + b.getAttribute("data-demo-toggle");
    if (open && !document.getElementById(id)) { var s = document.createElement("script"); s.id = id; s.src = b.getAttribute("data-demo-src"); document.head.appendChild(s); }
    if (open) panel.scrollIntoView({ block: "nearest", behavior: "smooth" });
  });
  // "Yeni" rozetleri tarihi geçince kendiliğinden kalkar (data-new-until: yyyy-mm-dd).
  function expireBadges() {
    var today = new Date().toISOString().slice(0, 10);
    document.querySelectorAll("[data-new-until]").forEach(function (el) { if (today > el.dataset.newUntil) el.remove(); });
  }
'''


CAST = ["holelings_ball", "puff", "penguen", "plonklings_jelly", "karbaykusu", "flipperlings_monster", "nuzzlings_cat", "semender", "lumisprigs_pip"]  # home/cast/*.webp (c1..c9 konumlari CSS'te): her oyundan bir karakter; yeni kesitler tools/cast_cutout.py ile
GIFT = '<svg viewBox="0 0 24 24" fill="none" stroke="#E8665A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="8" width="18" height="5" rx="1"/><path d="M12 8v13M5 13v8h14v-8M12 8C10 4 6 4 7 6.5 8 9 12 8 12 8zm0 0c2-4 6-4 5-1.5C16 9 12 8 12 8z"/></svg>'
GRID = '<svg viewBox="0 0 24 24" fill="none" stroke="#C8372A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 10h18M3 14.5h18M9 5v14M15 5v14"/></svg>'
BALL = '<svg viewBox="0 0 24 24" fill="none" stroke="#C8372A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4.2"/><path d="M10.6 11.2l1.4-1v3.6"/></svg>'
CODE = '<svg viewBox="0 0 24 24" fill="none" stroke="#6A7CF0" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/></svg>'


def build(preview):
    by = {a["slug"]: a for a in DATA}
    live = [a for a in DATA if a["status"] == "live" and a["slug"] not in NO_CARD]
    soon = [a for a in DATA if a["status"] == "soon" and a["slug"] not in NO_CARD]
    games = [a for a in live if a["cat"] == "games" and a["slug"] not in (HERO_SLUG, "sliplines", "cubbles")]
    apps = [a for a in live if a["cat"] == "apps"]
    hero_app = by[HERO_SLUG]
    robots = '<meta name="robots" content="noindex">\n' if preview else ""
    soon_html = f'''  <section id="soon" class="shelf">
    <h2 class="sec">{L(T["h_soon"])}</h2>
    <div class="tools two" style="margin-top:14px">
{chr(10).join(soon_card(a) for a in soon)}
    </div>
  </section>

''' if soon else ""
    privacy_links = "".join(
        f'<li><a href="{a["slug"]}/privacy.html">{esc(a["names"]["en"])}</a></li>' for a in DATA if a["slug"] not in NO_CARD)
    bar_html = SC.bar(
        f'<a href="#games">{L(T["nav_games"])}</a><a href="#apps">{L(T["nav_apps"])}</a><a href="guides/" data-guides-index>{L(T["nav_guides"])}</a><a href="blog/" data-blog-index>{L(T["nav_blog"])}</a><a href="devtools/" data-devtools-index>Dev Tools</a><a href="#about">{L(T["nav_about"])}</a>',
        '<div class="lang" role="group" aria-label="Language / Dil">' + "".join(f'<button type="button" data-lang="{l}" onclick="setLang(\'{l}\')">{l.upper()}</button>' for l in LANGS) + '</div>',
        SC.toggle("lang"), brand_href="#top", logo_src="logo.svg", nav_label="Menu")
    def _dim(n):
        from PIL import Image
        with Image.open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "home", "cast", n + ".webp")) as im:
            return im.size
    cast_html = "".join(f'<img class="c{i}" src="home/cast/{n}.webp" alt="" width="{_dim(n)[0]}" height="{_dim(n)[1]}">' for i, n in enumerate(CAST, 1))
    newest = max((a for a in live if a.get("new") and a["cat"] == "games"), key=lambda a: a["new"], default=None)
    newest_cta = ""
    if newest:
        nm = newest["names"]["en"]
        newest_cta = f'<a class="btn s" href="{newest["slug"]}/" data-new-until="{newest["new"]}">' + "".join(f'<span lang="{l}">{T["cta_new"][l].format(name=esc(nm))}</span>' for l in LANGS) + "</a>"
    def shelf_html(key):
        items = [a for a in live if a["cat"] == "games" and a.get("shelf") == key]
        return (f'    <section class="shelf" id="{key}">\n      <h2 class="sec">{L(T["h_" + key])}</h2>\n      <p class="sub">{L(T["h_" + key + "_sub"])}</p>\n'
                f'      <div class="tools">\n{chr(10).join(tool_card(a) for a in items)}\n      </div>\n{DEMO_PANELS_AFTER.get(key, "")}    </section>')
    DEMO_PANELS_AFTER = {
        "puzzle": f'''      <div class="demo-panel" id="grumblings-demo" hidden>
        <h3>{L(T["demotitlegrumblings"])}</h3>
        <div data-grumblings data-play="{play_url(by["grumblings"]["pkg"])}"></div>
      </div>
      <div class="demo-panel" id="g2048-demo" hidden>
        <h3>{L(T["demotitle2048"])}</h3>
        <div data-g2048 data-play="{play_url(by["game2048"]["pkg"])}"></div>
      </div>
''',
        "cards": f'''      <div class="demo-panel" id="ttt-demo" hidden>
        <h3>{L(T["demotitle"])}</h3>
        <div data-ttt data-play="{play_url(by["tictactoe"]["pkg"])}"></div>
      </div>
'''}
    shelves_html = "\n".join(shelf_html(k) for k in ("arcade", "puzzle", "cards"))
    cats_html = "".join(f'<a href="#{k}">{L(T["h_" + k])}</a>' for k in ("arcade", "puzzle", "cards")) + f'<a href="#apps">{L(T["h_apps"])}</a><a href="#webtools">{L(T["chip_tools"])}</a>'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Nesim Apps</title>
{robots}<meta name="description" content="Android and iPhone games and apps by Nesim Razon: Beamies, Cardles, Cubbles, Sliplines, 2048, Tic-Tac-Toe, Son Depremler, Age Calculator, BMI Calculator, Where Am I?, National Anthems and more. Android ve iPhone oyunları ve uygulamaları.">
<link rel="canonical" href="https://nesimapps.com/">
<link rel="icon" href="logo.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
{SC.THEME_COLOR_META}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Nesim Apps">
<meta property="og:title" content="Nesim Apps">
<meta property="og:description" content="Android and iPhone games and apps by Nesim Razon. Android ve iPhone oyunları ve uygulamaları.">
<meta property="og:url" content="https://nesimapps.com/">
<meta property="og:image" content="https://nesimapps.com/og-v3.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
{SC.THEME_HEAD}
{SC.CHROME_CSS_LINK}
<style>{CSS}</style>
{SC.THEME_JS}
<script src="/analytics.js?v=5" defer></script>
<script>{JS}</script>
</head>
<body>
{bar_html}
<section class="stage" id="top"><div class="stagein">
  <div>
    <h1>{L(T["tagline"], "span")}</h1>
    <p class="lead">{L(T["lead"])}</p>
    <div class="cta"><a class="btn p" href="#games">{L(T["cta_browse"])}</a>{newest_cta}</div>
  </div>
  <div class="cast" aria-hidden="true">{cast_html}</div>
</div></section>
<main>
  <nav class="cats" aria-label="Categories">{cats_html}</nav>

  <div id="games">
{shelves_html}
  </div>

  <section id="apps" class="shelf">
    <h2 class="sec">{L(T["h_apps"])}</h2>
    <p class="sub">{L(T["h_apps_sub"])}</p>
    <div class="tools">
{chr(10).join(tool_card(a) for a in apps)}
    </div>
    <div class="demo-panel" id="calisan-demo" hidden>
      <h3>{L(T["demotitlecalisan"])}</h3>
      <div data-calisan data-play="{play_url(by["calisan"]["pkg"])}"></div>
    </div>
  </section>

  <section id="webtools" class="shelf">
    <h2 class="sec">{L({"tr": "Ücretsiz web araçları", "en": "Free web tools", "es": "Herramientas web gratis", "pt": "Ferramentas web grátis"})}</h2>
    <p class="sub">{L({"tr": "Tarayıcıda çalışır, kayıt gerekmez.", "en": "Work right in your browser, no sign-up.", "es": "Funcionan en el navegador, sin registro.", "pt": "Funcionam no navegador, sem cadastro."})}</p>
    <div class="tools">
      <article class="tool" style="--tint:#E8665A">
        <div class="icon toolicon" aria-hidden="true">{GIFT}</div>
        <div class="tbody">
          <h3>{L({"tr": '<a class="stretch" href="/cekilis/">Online yılbaşı çekilişi (gizli hediye arkadaşı)</a>', "en": '<a class="stretch" href="/secret-santa/">Online Secret Santa draw</a>', "es": '<a class="stretch" href="/amigo-invisible/">Sorteo online de amigo invisible</a>', "pt": '<a class="stretch" href="/amigo-secreto/">Sorteio online de amigo secreto</a>'})}</h3>
          <p>{L({"tr": "İsimleri yaz, çekilişi yap, eşleşmeleri WhatsApp'tan kişiye özel gönder. Kayıt yok, veriler tarayıcında kalır.", "en": "Add names, run the draw and send each match privately on WhatsApp. No sign-up; data stays in your browser.", "es": "Escribe los nombres, haz el sorteo y envía cada pareja en privado por WhatsApp. Sin registro; los datos se quedan en tu navegador.", "pt": "Escreva os nomes, faça o sorteio e envie cada par em privado pelo WhatsApp. Sem cadastro; os dados ficam no seu navegador."})}</p>
        </div>
      </article>
      <article class="tool" style="--tint:#C8372A">
        <div class="icon toolicon" aria-hidden="true">{GRID}</div>
        <div class="tbody">
          <h3>{L({"tr": '<a class="stretch" href="/tombala-karti/">Tombala kartı oluştur ve yazdır</a>', "en": '<a class="stretch" href="/tambola-ticket-generator/">Tambola / Housie ticket generator</a>', "es": '<a class="stretch" href="/tambola-ticket-generator/">Cartones de tómbola para imprimir (en inglés)</a>', "pt": '<a class="stretch" href="/tambola-ticket-generator/">Cartelas de tômbola para imprimir (em inglês)</a>'})}</h3>
          <p>{L({"tr": "6'lı tombala kart takımları üret, A4'e yazdır. 1'den 90'a her sayı sette bir kez geçer. Kayıt yok.", "en": "Make strips of six 90-ball tickets and print them on A4. Every number from 1 to 90 appears once per strip. No sign-up. A 75-ball bingo card generator is on the site too.", "es": "Genera juegos de seis cartones de 90 bolas e imprímelos en A4. Cada número del 1 al 90 aparece una vez por juego. Sin registro.", "pt": "Gere conjuntos de seis cartelas de 90 bolas e imprima em A4. Cada número de 1 a 90 aparece uma vez por conjunto. Sem cadastro."})}</p>
        </div>
      </article>
      <article class="tool" style="--tint:#C8372A">
        <div class="icon toolicon" aria-hidden="true">{BALL}</div>
        <div class="tbody">
          <h3>{L({"tr": '<a class="stretch" href="/tombala-sayi-cekici/">Online tombala sayı çekici</a>', "en": '<a class="stretch" href="/tambola-number-caller/">Online tambola number caller</a>', "es": '<a class="stretch" href="/tambola-number-caller/">Cantador de números online (en inglés)</a>', "pt": '<a class="stretch" href="/tambola-number-caller/">Sorteador de números online (em inglês)</a>'})}</h3>
          <p>{L({"tr": "1'den 90'a sayıları karışık sırayla çeker, tabloda işaretler, sesli okur ve otomatik çekebilir.", "en": "Calls 1 to 90 in random order, marks them on a board, reads them aloud and can auto-call.", "es": "Canta del 1 al 90 en orden aleatorio, los marca en un tablero, los lee en voz alta y puede cantar solo.", "pt": "Sorteia de 1 a 90 em ordem aleatória, marca no quadro, lê em voz alta e pode sortear sozinho."})}</p>
        </div>
      </article>
      <article class="tool" style="--tint:#6A7CF0">
        <div class="icon toolicon" aria-hidden="true">{CODE}</div>
        <div class="tbody">
          <h3>{L({"tr": '<a class="stretch" href="/devtools/tr/">Dev Tools: JSON, Base64, JWT, cron ve daha fazlası</a>', "en": '<a class="stretch" href="/devtools/">Dev Tools: JSON, Base64, JWT, cron and more</a>', "es": '<a class="stretch" href="/devtools/es/">Dev Tools: JSON, Base64, JWT, cron y más</a>', "pt": '<a class="stretch" href="/devtools/pt/">Dev Tools: JSON, Base64, JWT, cron e mais</a>'})}</h3>
          <p>{L({"tr": "Geliştirici araçları: JSON, Base64, JWT, URL, GUID, zaman damgası, cron, renk, QR ve metin farkı. Tarayıcıda çalışır, hiçbir şey sunucuya gitmez.", "en": "Developer tools: JSON, Base64, JWT, URL, GUID, timestamp, cron, color, QR and text diff. They run in your browser and nothing is sent to a server.", "es": "Herramientas para desarrolladores: JSON, Base64, JWT, URL, GUID, marca de tiempo, cron, color, QR y comparación de texto. Funcionan en el navegador y no se envía nada a un servidor.", "pt": "Ferramentas para desenvolvedores: JSON, Base64, JWT, URL, GUID, timestamp, cron, cor, QR e comparação de texto. Rodam no navegador e nada é enviado a um servidor."})}</p>
        </div>
      </article>
    </div>
  </section>

{soon_html}  <section class="about" id="about">
    <img src="nesim.jpg" alt="Nesim Razon" width="96" height="96">
    <div class="abody">
      <h2>{L(T["h_about"])}</h2>
      {L(T["about"], "p")}
      <div class="contacts">
        <a class="main" href="mailto:nesim.razon@gmail.com">{L(T["email"])}</a>
        <a href="{PLAY_DEV}" rel="noopener">Google Play</a>
        {"".join(f'<a href="{u}" rel="me noopener">{n}</a>' for n, u in SOCIAL)}
      </div>
    </div>
  </section>

  <footer>
    <div class="row"><span>© 2026 Nesim Razon</span><span>·</span><a href="mailto:nesim.razon@gmail.com">nesim.razon@gmail.com</a><span>·</span><a href="/site-privacy.html">{L(T["webprivacy"])}</a></div>
    <details><summary>{L(T["allprivacy"])}</summary><ul>{privacy_links}</ul></details>
  </footer>
</main>
<script src="eyes.js"></script>
<script>
  setLang(document.documentElement.className);
  expireBadges();
</script>
</body>
</html>
'''


if __name__ == "__main__":
    yayin = "--yayin" in sys.argv
    out = os.path.join(G, "index.html" if yayin else "yeni.html")
    page = build(preview=not yayin)
    # GEO/AEO: yapilandirilmis veri (JSON-LD) + llms.txt (5.11.2026)
    live = [a for a in DATA if a.get("status") == "live" and a["slug"] not in NO_CARD]
    def nm_(a): return a["names"].get("en") or next(iter(a["names"].values()))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": "https://nesimapps.com/#site", "name": "Nesim Apps", "url": "https://nesimapps.com/",
         "inLanguage": ["tr", "en", "es", "pt"], "publisher": {"@id": "https://nesimapps.com/#dev"}},
        {"@type": "Person", "@id": "https://nesimapps.com/#dev", "name": "Nesim Razon", "url": "https://nesimapps.com/",
         "image": "https://nesimapps.com/nesim.jpg", "jobTitle": "Independent mobile developer"},
        {"@type": "ItemList", "name": "Nesim Apps: Android and iPhone games and apps", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": "https://nesimapps.com/" + a["slug"] + "/", "name": nm_(a)} for i, a in enumerate(live)]}]}
    page = page.replace("</head>", '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n</head>", 1)
    open(out, "w", encoding="utf-8", newline="\n").write(page)
    if yayin:
        L_ = ["# Nesim Apps", "", "> Small, mostly ad-supported games and utility apps for Android and iPhone by independent developer Nesim Razon, published on Google Play and the App Store. Pages are available in Turkish, English, Spanish and Portuguese.", "", "## Games", ""]
        for a in live:
            if a["cat"] == "games":
                L_.append("- [" + nm_(a) + "](https://nesimapps.com/" + a["slug"] + "/): " + a["desc"]["en"])
        L_ += ["", "## Apps", ""]
        for a in live:
            if a["cat"] == "apps":
                L_.append("- [" + nm_(a) + "](https://nesimapps.com/" + a["slug"] + "/): " + a["desc"]["en"])
        L_ += ["", "## Web tools", "", "- [Free Secret Santa draw](https://nesimapps.com/secret-santa/): add names, draw, send each match privately on WhatsApp; data stays in the browser.", "- [Tambola / Housie ticket generator](https://nesimapps.com/tambola-ticket-generator/): printable strips of six 90-ball tickets; also [75-ball bingo cards](https://nesimapps.com/bingo-card-generator/) and an [online number caller](https://nesimapps.com/tambola-number-caller/). Runs in the browser.", "- [Dev Tools](https://nesimapps.com/devtools/): developer tools that run entirely in the browser (JSON, Base64, JWT, URL, GUID, timestamp, cron, color, QR, text diff); nothing is uploaded."]
        L_ += ["", "## Policies", "", "- Each app has a privacy policy at /<app>/privacy.html and terms of use at /<app>/terms.html.", "- [Website privacy](https://nesimapps.com/site-privacy.html)", "", "## Developer", "", "- Google Play developer page: https://play.google.com/store/apps/dev?id=4632277715794688965"]
        open(os.path.join(G, "llms.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(L_) + "\n")
    print("yazıldı:", out)
    if yayin:
        import subprocess as _sp
        _sp.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "seo_fix.py")])
    if yayin and not os.environ.get("NO_SPLIT"):
        _sp.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "i18n_split.py")])
