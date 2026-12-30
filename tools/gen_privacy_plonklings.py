# -*- coding: utf-8 -*-
"""Plonklings gizlilik sayfasini (plonklings/privacy.html) uretir; stil ve ortak bolumler Slinglings'inkinden alinir.
Oyuna ozgu bolumler asagida (koddan dogrulandi 5.12.2026: Analytics.kt, AdMobAds.kt, PlayBilling.kt, MoreGames.kt).
Calistir: py -3 tools/gen_privacy_plonklings.py   Yururluk tarihi (DATE) YAYIN GUNUNDE guncellenir; iOS (Game Center/iCloud) paragrafi iOS surumu gelince eklenir."""
import io, os, re
import ios_privacy

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = io.open(os.path.join(G, "slinglings", "privacy.html"), encoding="utf-8").read()
src = ios_privacy.strip(src)

DATE = {"en": "7 December 2026", "tr": "7 Aralık 2026", "es": "7 de diciembre de 2026", "pt": "7 de dezembro de 2026"}

# Bolum sirasi Slinglings sayfasiyla ayni; None = Slinglings metni aynen (oyun adi degisir).
P = {
    "en": {
        "intro": 'Plonklings ("the game") is a brick breaker with jelly bricks and hand-painted pictures. It is made by Nesim Razon, an individual developer ("I", "me"). The game has no accounts; I do not sell any data and I do not operate servers for the game.',
        "progress": "Your progress (stars, high scores, statistics, achievements) and settings are stored on your phone. If you sign in to Google Play Games, your progress is also saved to Google's cloud with Play Games Saved Games, tied to your Google Play Games profile, so you can continue on another phone; I cannot see it. \"Reset progress\" in Settings erases it on the phone and, when you are signed in, in the cloud save. If Android backup is turned on, Android may also include your data in your device backup to your Google account. Uninstalling the game or clearing its data deletes the data on your phone.",
        "ads": "The game is free and shows ads provided by Google AdMob: an occasional ad between walls (never while you are playing). To serve and measure ads and to prevent fraud, Google may collect and process information such as your device's advertising ID, IP address, approximate location derived from the IP address, device and app information, and how you interact with ads. Learn more in <a href=\"https://policies.google.com/technologies/partner-sites\">How Google uses information from sites or apps that use its services</a> and the <a href=\"https://policies.google.com/privacy\">Google Privacy Policy</a>. In the European Economic Area, the United Kingdom and Switzerland the game asks for your consent first; you can change your choice in the game under <strong>Settings → Privacy (shown where consent is required)</strong>.",
        "pgs": "If you choose to use Google Play Games, the game sends your Daily Wall score, your total stars, the number of walls you have cleared, the achievements you unlock and your saved progress to Google Play Games so that leaderboards, achievements and cloud save work. This is handled by Google under the <a href=\"https://policies.google.com/privacy\">Google Privacy Policy</a>. If you do not sign in, none of this is sent.",
        "stats": "The game sends anonymous events to Google Analytics for Firebase, such as \"a wall ended\" with the wall, whether it was cleared, stars, duration, balls lost and score. It also records taps on my other games and technical ad events (for example that an ad was shown or failed to load) to help fix ad problems. Crash reports are sent to Firebase Crashlytics. They are linked to a random installation ID, not to you, and the advertising ID is not collected for analytics.",
        "more_h": "My other games",
        "more": "The game downloads the list of my other games and their icons from my website, nesimapps.com. As with any web request, the hosting provider receives your IP address. Tapping a game opens its Google Play page.",
    },
    "tr": {
        "intro": 'Plonklings ("oyun") jöle tuğlalar ve elle boyanmış resimlerle dolu bir tuğla kırma oyunudur. Bağımsız geliştirici Nesim Razon ("ben") tarafından yapılmıştır. Oyunda hesap yoktur; hiçbir veri satmıyorum ve oyun için sunucu kullanmıyorum.',
        "progress": "İlerlemen (yıldızlar, rekorlar, istatistikler, başarımlar) ve ayarların telefonunda saklanır. Google Play Games'e giriş yaparsan ilerlemen ayrıca Play Games Saved Games ile Google'ın bulutuna, Google Play Games profiline bağlı olarak kaydedilir; böylece başka bir telefonda devam edebilirsin. Bunu ben göremem. Ayarlar'daki \"İlerlemeyi sıfırla\" bunları telefonda, giriş yapmışsan bulut kaydında da siler. Android yedeklemesi açıksa Android verilerini Google hesabındaki cihaz yedeğine de ekleyebilir. Oyunu kaldırmak ya da verilerini silmek telefondaki verileri siler.",
        "ads": "Oyun ücretsizdir ve Google AdMob reklamları gösterir: duvarlar arasında ara sıra bir reklam (oynarken asla). Reklamları sunmak, ölçmek ve dolandırıcılığı önlemek için Google, cihazının reklam kimliği, IP adresi, IP adresinden çıkarılan yaklaşık konum, cihaz ve uygulama bilgileri ile reklamlarla etkileşimin gibi bilgileri toplayıp işleyebilir. Ayrıntılar: <a href=\"https://policies.google.com/technologies/partner-sites?hl=tr\">Google, hizmetlerini kullanan sitelerden veya uygulamalardan gelen bilgileri nasıl kullanır</a> ve <a href=\"https://policies.google.com/privacy?hl=tr\">Google Gizlilik Politikası</a>. Avrupa Ekonomik Alanı, Birleşik Krallık ve İsviçre'de oyun önce iznini ister; seçimini oyunda <strong>Ayarlar → Gizlilik (izin gereken yerlerde görünür)</strong> bölümünden değiştirebilirsin.",
        "pgs": "Google Play Games'i kullanmayı seçersen oyun Günlük Duvar skorunu, toplam yıldızını, temizlediğin duvar sayısını, açtığın başarımları ve kayıtlı ilerlemeni, liderlik tabloları, başarımlar ve bulut kaydı çalışsın diye Google Play Games'e gönderir. Bunu <a href=\"https://policies.google.com/privacy?hl=tr\">Google Gizlilik Politikası</a> kapsamında Google yürütür. Giriş yapmazsan bunların hiçbiri gönderilmez.",
        "stats": "Oyun Google Analytics for Firebase'e \"duvar bitti\" gibi anonim olaylar gönderir (duvar, temizlenip temizlenmediği, yıldız, süre, kaçan top sayısı ve skor). Ayrıca diğer oyunlarıma yapılan dokunuşları ve reklam sorunlarını gidermek için teknik reklam olaylarını (örneğin bir reklamın gösterildiği ya da yüklenemediği) kaydeder. Çökme raporları Firebase Crashlytics'e gönderilir. Olaylar sana değil, rastgele bir kurulum kimliğine bağlıdır; istatistikler için reklam kimliği toplanmaz.",
        "more_h": "Diğer oyunlarım",
        "more": "Oyun, diğer oyunlarımın listesini ve simgelerini sitem nesimapps.com'dan indirir. Her web isteğinde olduğu gibi barındırma sağlayıcısı IP adresini alır. Bir oyuna dokunmak onun Google Play sayfasını açar.",
    },
    "es": {
        "intro": "Plonklings («el juego») es un rompeladrillos con ladrillos de gelatina e imágenes pintadas a mano. Lo ha creado Nesim Razon, desarrollador independiente. El juego no tiene cuentas; no vendo ningún dato y no utilizo servidores para el juego.",
        "progress": "Tu progreso (estrellas, récords, estadísticas, logros) y tus ajustes se guardan en tu teléfono. Si inicias sesión en Google Play Games, tu progreso también se guarda en la nube de Google con Saved Games de Play Games, vinculado a tu perfil de Google Play Games, para que puedas continuar en otro teléfono; yo no puedo verlo. «Reiniciar progreso», en Ajustes, lo elimina del teléfono y, si has iniciado sesión, también del guardado en la nube. Si la copia de seguridad de Android está activada, Android también puede incluir tus datos en la copia de tu cuenta de Google. Desinstalar el juego o borrar sus datos elimina los datos del teléfono.",
        "ads": "El juego es gratuito y muestra anuncios de Google AdMob: un anuncio ocasional entre muros (nunca mientras juegas). Para mostrar y medir anuncios y prevenir el fraude, Google puede recopilar y tratar información como el ID de publicidad, la dirección IP, la ubicación aproximada derivada de la IP, datos del dispositivo y de la app, y tu interacción con los anuncios. Más información: <a href=\"https://policies.google.com/technologies/partner-sites?hl=es\">Cómo utiliza Google la información de sitios web o aplicaciones que utilizan sus servicios</a> y la <a href=\"https://policies.google.com/privacy?hl=es\">Política de privacidad de Google</a>. En el Espacio Económico Europeo, el Reino Unido y Suiza el juego pide antes tu consentimiento; puedes cambiarlo en <strong>Ajustes → Privacidad (aparece donde se requiere consentimiento)</strong>.",
        "pgs": "Si decides usar Google Play Games, el juego envía tu puntuación del Muro Diario, tus estrellas totales, el número de muros superados, los logros que desbloqueas y tu progreso guardado a Google Play Games para que funcionen las clasificaciones, los logros y el guardado en la nube. Google lo gestiona según la <a href=\"https://policies.google.com/privacy?hl=es\">Política de Privacidad de Google</a>. Si no inicias sesión, no se envía nada de esto.",
        "stats": "El juego envía eventos anónimos a Google Analytics para Firebase, como «muro terminado» con el muro, si se superó, las estrellas, la duración, las bolas perdidas y la puntuación. También registra los toques en mis otros juegos y eventos técnicos de anuncios (por ejemplo, que un anuncio se mostró o no se pudo cargar) para ayudar a corregir problemas con los anuncios. Los informes de fallos se envían a Firebase Crashlytics. Se vinculan a un ID de instalación aleatorio y no se recopila el ID de publicidad para las estadísticas.",
        "more_h": "Mis otros juegos",
        "more": "El juego descarga la lista de mis otros juegos y sus iconos desde mi sitio web, nesimapps.com. Como en cualquier petición web, el proveedor de alojamiento recibe tu dirección IP. Al tocar un juego se abre su página de Google Play.",
    },
    "pt": {
        "intro": 'Plonklings ("o jogo") é um quebra-tijolos com tijolos de gelatina e imagens pintadas à mão. Foi criado por Nesim Razon, desenvolvedor independente. O jogo não tem contas; eu não vendo nenhum dado e não uso servidores para o jogo.',
        "progress": "Seu progresso (estrelas, recordes, estatísticas, conquistas) e suas configurações ficam no seu celular. Se você entrar no Google Play Games, seu progresso também é salvo na nuvem do Google com o Saved Games do Play Games, ligado ao seu perfil do Google Play Games, para você continuar em outro celular; eu não consigo ver isso. \"Apagar progresso\", nos Ajustes, apaga tudo no celular e, se você tiver entrado, também no salvamento na nuvem. Se o backup do Android estiver ativado, o Android também pode incluir seus dados no backup da sua conta Google. Desinstalar o jogo ou apagar seus dados remove os dados do celular.",
        "ads": "O jogo é gratuito e mostra anúncios do Google AdMob: um anúncio ocasional entre os muros (nunca enquanto você joga). Para exibir e medir anúncios e evitar fraudes, o Google pode coletar e processar informações como o ID de publicidade, o endereço IP, a localização aproximada obtida do IP, dados do aparelho e do app e sua interação com os anúncios. Saiba mais em <a href=\"https://policies.google.com/technologies/partner-sites?hl=pt-BR\">Como o Google usa informações de sites ou apps que utilizam nossos serviços</a> e na <a href=\"https://policies.google.com/privacy?hl=pt-BR\">Política de Privacidade do Google</a>. No Espaço Econômico Europeu, no Reino Unido e na Suíça o jogo pede seu consentimento antes; você pode mudar a escolha em <strong>Ajustes → Privacidade (aparece onde o consentimento é exigido)</strong>.",
        "pgs": "Se você optar por usar o Google Play Games, o jogo envia sua pontuação do Muro Diário, suas estrelas totais, o número de muros concluídos, as conquistas que você desbloqueia e seu progresso salvo ao Google Play Games para que placares, conquistas e salvamento na nuvem funcionem. Isso é tratado pelo Google conforme a <a href=\"https://policies.google.com/privacy?hl=pt-BR\">Política de Privacidade do Google</a>. Se você não entrar, nada disso é enviado.",
        "stats": "O jogo envia eventos anônimos ao Google Analytics para Firebase, como \"muro encerrado\" com o muro, se foi concluído, as estrelas, a duração, as bolas perdidas e a pontuação. Também registra os toques nos meus outros jogos e eventos técnicos de anúncios (por exemplo, que um anúncio foi exibido ou não pôde ser carregado) para ajudar a corrigir problemas com anúncios. Os relatórios de falhas vão para o Firebase Crashlytics. Eles ficam ligados a um ID de instalação aleatório e o ID de publicidade não é coletado para as estatísticas.",
        "more_h": "Meus outros jogos",
        "more": "O jogo baixa a lista dos meus outros jogos e seus ícones do meu site, nesimapps.com. Como em qualquer pedido na web, o provedor de hospedagem recebe seu endereço IP. Tocar em um jogo abre a página dele no Google Play.",
    },
}

# iPhone (Game Center/iCloud) paragrafi iOS surumu gelince eklenir.


def section(lang, body):
    t = P[lang]
    body = body.replace("Slinglings", "Plonklings")
    body = re.sub(r'(<p class="meta">[^:<]+: )[^<]+', lambda m: m.group(1) + DATE[lang], body, count=1)
    # parcalar: [giris + ] h3 basliklari; sira: ilerleme, reklam, Play Games, satin alma, istatistik, cokme, cocuklar, haklar, iletisim
    parts = re.split(r"(?=<h3>)", body)
    assert len(parts) == 10, (lang, len(parts))
    head, progress, ads, pgs, buy, stats, crash, kids, rights, contact = parts

    def para(block, text):
        return re.sub(r"(</h3>\s*<p>).*?(</p>)", lambda m: m.group(1) + text + m.group(2), block, count=1, flags=re.S)

    head, n = re.subn(r"<p>(?!<).*?</p>", lambda m: "<p>" + t["intro"] + "</p>", head, count=1, flags=re.S)
    assert n == 1, lang
    more = "<h3>%s</h3>\n    <p>%s</p>\n    " % (t["more_h"], t["more"])
    return "".join([head, para(progress, t["progress"]), para(ads, t["ads"]), para(pgs, t["pgs"]), buy, para(stats, t["stats"]), crash, more, kids, rights, contact])


out = src.replace("--bg:#1B2540; --card:#27345A; --text:#F6F1E6; --dim:#D9DFF0; --accent:#FFD84D; --link:#9CC3FF;",
                  "--bg:#1E1A3F; --card:#2B2660; --text:#FFF6E5; --dim:#D8D6F2; --accent:#FFD23F; --link:#A9B8FF;")
for lang in ("en", "tr", "es", "pt"):
    a = out.index('<section id="%s"' % lang)
    b = out.index("</section>", a)
    out = out[:a] + section(lang, out[a:b]) + out[b:]
out = out.replace("Slinglings", "Plonklings")
for bad in ("courier", "postacı", "cartero", "carteiro", "shots", "atış sayı", "tiros", "level", "bölüm numarası", "nivel", "fase", "planet", "gezegen"):
    for m in re.finditer(bad, out, flags=re.I):
        print("UYARI: kalan Slinglings ifadesi:", out[max(0, m.start() - 60):m.end() + 60].replace("\n", " "))

dst = os.path.join(G, "plonklings")
os.makedirs(dst, exist_ok=True)
io.open(os.path.join(dst, "privacy.html"), "w", encoding="utf-8", newline="\n").write(out)
print("ok", os.path.join(dst, "privacy.html"))
ios_privacy.apply("plonklings")
