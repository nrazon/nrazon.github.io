# -*- coding: utf-8 -*-
"""Holelings gizlilik sayfasini (holelings/privacy.html) uretir; stil ve ortak bolumler Slinglings'inkinden alinir.
Oyuna ozgu bolumler asagida (koddan dogrulandi 7.12.2026: Analytics.kt, AdMobAds.kt, PlayGamesHub.kt, Progress.kt, MoreGames.kt).
Calistir: py -3 tools/gen_privacy_holelings.py   Yururluk tarihi yayin gununde guncellenir."""
import io, os, re

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = io.open(os.path.join(G, "slinglings", "privacy.html"), encoding="utf-8").read()

DATE = {"en": "7 December 2026", "tr": "7 Aralık 2026", "es": "7 de diciembre de 2026", "pt": "7 de dezembro de 2026"}

# Bolum sirasi Slinglings sayfasiyla ayni; None = Slinglings metni aynen (oyun adi degisir).
P = {
    "en": {
        "intro": 'Holelings ("the game") is a top-down mini golf game with themed courses and little ball characters. It is made by Nesim Razon, an individual developer ("I", "me"). The game has no accounts; I do not sell any data and I do not operate servers for the game.',
        "progress": "Your best result on each hole, stars, hints left, daily streak, chosen ball character, achievements and settings are stored on your phone. If you sign in to Google Play Games, your progress (best results, stars and streak) is also saved to Google's cloud with Play Games Saved Games, tied to your Google Play Games profile, so you can continue on another phone; I cannot see it. \"Reset progress\" in Settings erases it on the phone and, when you are signed in, in the cloud save. If Android backup is turned on, Android may also include your data in your device backup to your Google account. Uninstalling the game or clearing its data deletes the data on your phone.",
        "ads": "The game is free and shows ads provided by Google AdMob: an occasional ad between holes (never while you are playing) and an optional ad you can choose to watch to get extra hints. To serve and measure ads and to prevent fraud, Google may collect and process information such as your device's advertising ID, IP address, approximate location derived from the IP address, device and app information, and how you interact with ads. Learn more in <a href=\"https://policies.google.com/technologies/partner-sites\">How Google uses information from sites or apps that use its services</a> and the <a href=\"https://policies.google.com/privacy\">Google Privacy Policy</a>. In the European Economic Area, the United Kingdom and Switzerland the game asks for your consent first; you can change your choice in the game under <strong>Settings → Privacy options (shown where consent is required)</strong>.",
        "pgs": "If you choose to use Google Play Games, the game sends your total stars, completed holes and daily streak, the achievements you unlock and your saved progress to Google Play Games so that leaderboards, achievements and cloud save work. This is handled by Google under the <a href=\"https://policies.google.com/privacy\">Google Privacy Policy</a>. If you do not sign in, none of this is sent.",
        "stats": "The game sends anonymous events to Google Analytics for Firebase, such as \"hole finished\" with the hole, the number of strokes, the par and the hints used, \"hint used\" (and whether it came from an ad) and \"daily hole completed\" with your streak. It also records taps on my other games and technical ad events (for example that an ad was shown or failed to load) to help fix ad problems. They are linked to a random installation ID, not to you, and the advertising ID is not collected for analytics.",
        "more_h": "My other games",
        "more": "The game downloads the list of my other games and their icons from my website, nesimapps.com. As with any web request, the hosting provider receives your IP address. Tapping a game opens its Google Play page.",
    },
    "tr": {
        "intro": 'Holelings ("oyun") temalı parkurları ve sevimli top karakterleri olan, üstten görünümlü bir mini golf oyunudur. Bağımsız geliştirici Nesim Razon ("ben") tarafından yapılmıştır. Oyunda hesap yoktur; hiçbir veri satmıyorum ve oyun için sunucu kullanmıyorum.',
        "progress": "Her delikteki en iyi sonucun, yıldızların, kalan ipuçların, günlük serin, seçtiğin top karakteri, başarımların ve ayarların telefonunda saklanır. Google Play Games'e giriş yaparsan ilerlemen (en iyi sonuçlar, yıldızlar ve seri) ayrıca Play Games Saved Games ile Google'ın bulutuna, Google Play Games profiline bağlı olarak kaydedilir; böylece başka bir telefonda devam edebilirsin. Bunu ben göremem. Ayarlar'daki \"İlerlemeyi sıfırla\" bunları telefonda, giriş yapmışsan bulut kaydında da siler. Android yedeklemesi açıksa Android verilerini Google hesabındaki cihaz yedeğine de ekleyebilir. Oyunu kaldırmak ya da verilerini silmek telefondaki verileri siler.",
        "ads": "Oyun ücretsizdir ve Google AdMob reklamları gösterir: deliklerin arasında ara sıra bir reklam (oynarken asla) ve ek ipucu kazanmak için izlemeyi seçebileceğin isteğe bağlı bir reklam. Reklamları sunmak, ölçmek ve dolandırıcılığı önlemek için Google, cihazının reklam kimliği, IP adresi, IP adresinden çıkarılan yaklaşık konum, cihaz ve uygulama bilgileri ile reklamlarla etkileşimin gibi bilgileri toplayıp işleyebilir. Ayrıntılar: <a href=\"https://policies.google.com/technologies/partner-sites?hl=tr\">Google, hizmetlerini kullanan sitelerden veya uygulamalardan gelen bilgileri nasıl kullanır</a> ve <a href=\"https://policies.google.com/privacy?hl=tr\">Google Gizlilik Politikası</a>. Avrupa Ekonomik Alanı, Birleşik Krallık ve İsviçre'de oyun önce iznini ister; seçimini oyunda <strong>Ayarlar → Gizlilik seçenekleri (izin gereken yerlerde görünür)</strong> bölümünden değiştirebilirsin.",
        "pgs": "Google Play Games'i kullanmayı seçersen oyun toplam yıldız sayını, tamamladığın delikleri ve günlük serini, açtığın başarımları ve kayıtlı ilerlemeni, liderlik tabloları, başarımlar ve bulut kaydı çalışsın diye Google Play Games'e gönderir. Bunu <a href=\"https://policies.google.com/privacy?hl=tr\">Google Gizlilik Politikası</a> kapsamında Google yürütür. Giriş yapmazsan bunların hiçbiri gönderilmez.",
        "stats": "Oyun Google Analytics for Firebase'e \"delik bitti\" (delik, vuruş sayısı, par ve kullanılan ipucu), \"ipucu kullanıldı\" (reklamla gelip gelmediği dahil) ve serinle birlikte \"günlük delik tamamlandı\" gibi anonim olaylar gönderir. Ayrıca diğer oyunlarıma yapılan dokunuşları ve reklam sorunlarını gidermek için teknik reklam olaylarını (örneğin bir reklamın gösterildiği ya da yüklenemediği) kaydeder. Olaylar sana değil, rastgele bir kurulum kimliğine bağlıdır; istatistikler için reklam kimliği toplanmaz.",
        "more_h": "Diğer oyunlarım",
        "more": "Oyun, diğer oyunlarımın listesini ve simgelerini sitem nesimapps.com'dan indirir. Her web isteğinde olduğu gibi barındırma sağlayıcısı IP adresini alır. Bir oyuna dokunmak onun Google Play sayfasını açar.",
    },
    "es": {
        "intro": "Holelings («el juego») es un minigolf con vista desde arriba, con campos temáticos y pequeños personajes-bola. Lo ha creado Nesim Razon, desarrollador independiente. El juego no tiene cuentas; no vendo ningún dato y no utilizo servidores para el juego.",
        "progress": "Tu mejor resultado en cada hoyo, tus estrellas, las pistas que te quedan, tu racha diaria, el personaje elegido, tus logros y tus ajustes se guardan en tu teléfono. Si inicias sesión en Google Play Games, tu progreso (mejores resultados, estrellas y racha) también se guarda en la nube de Google con Saved Games de Play Games, vinculado a tu perfil de Google Play Games, para que puedas continuar en otro teléfono; yo no puedo verlo. «Borrar progreso», en Ajustes, lo elimina del teléfono y, si has iniciado sesión, también del guardado en la nube. Si la copia de seguridad de Android está activada, Android también puede incluir tus datos en la copia de tu cuenta de Google. Desinstalar el juego o borrar sus datos elimina los datos del teléfono.",
        "ads": "El juego es gratuito y muestra anuncios de Google AdMob: un anuncio ocasional entre hoyos (nunca mientras juegas) y un anuncio opcional que puedes decidir ver para conseguir pistas extra. Para mostrar y medir anuncios y prevenir el fraude, Google puede recopilar y tratar información como el ID de publicidad, la dirección IP, la ubicación aproximada derivada de la IP, datos del dispositivo y de la app, y tu interacción con los anuncios. Más información: <a href=\"https://policies.google.com/technologies/partner-sites?hl=es\">Cómo utiliza Google la información de sitios web o aplicaciones que utilizan sus servicios</a> y la <a href=\"https://policies.google.com/privacy?hl=es\">Política de privacidad de Google</a>. En el Espacio Económico Europeo, el Reino Unido y Suiza el juego pide antes tu consentimiento; puedes cambiarlo en <strong>Ajustes → Opciones de privacidad (aparece donde se requiere consentimiento)</strong>.",
        "pgs": "Si decides usar Google Play Games, el juego envía tus estrellas totales, los hoyos completados y tu racha diaria, los logros que desbloqueas y tu progreso guardado a Google Play Games para que funcionen las clasificaciones, los logros y el guardado en la nube. Google lo gestiona según la <a href=\"https://policies.google.com/privacy?hl=es\">Política de Privacidad de Google</a>. Si no inicias sesión, no se envía nada de esto.",
        "stats": "El juego envía eventos anónimos a Google Analytics para Firebase, como «hoyo terminado» con el hoyo, el número de golpes, el par y las pistas usadas, «pista usada» (y si vino de un anuncio) y «hoyo diario completado» con tu racha. También registra los toques en mis otros juegos y eventos técnicos de anuncios (por ejemplo, que un anuncio se mostró o no se pudo cargar) para ayudar a corregir problemas con los anuncios. Se vinculan a un ID de instalación aleatorio y no se recopila el ID de publicidad para las estadísticas.",
        "more_h": "Mis otros juegos",
        "more": "El juego descarga la lista de mis otros juegos y sus iconos desde mi sitio web, nesimapps.com. Como en cualquier petición web, el proveedor de alojamiento recibe tu dirección IP. Al tocar un juego se abre su página de Google Play.",
    },
    "pt": {
        "intro": 'Holelings ("o jogo") é um minigolfe com visão de cima, com campos temáticos e pequenos personagens-bolinha. Foi criado por Nesim Razon, desenvolvedor independente. O jogo não tem contas; eu não vendo nenhum dado e não uso servidores para o jogo.',
        "progress": "Seu melhor resultado em cada buraco, suas estrelas, as dicas restantes, sua sequência diária, o personagem escolhido, suas conquistas e suas configurações ficam no seu celular. Se você entrar no Google Play Games, seu progresso (melhores resultados, estrelas e sequência) também é salvo na nuvem do Google com o Saved Games do Play Games, ligado ao seu perfil do Google Play Games, para você continuar em outro celular; eu não consigo ver isso. \"Apagar progresso\", nos Ajustes, apaga tudo no celular e, se você tiver entrado, também no salvamento na nuvem. Se o backup do Android estiver ativado, o Android também pode incluir seus dados no backup da sua conta Google. Desinstalar o jogo ou apagar seus dados remove os dados do celular.",
        "ads": "O jogo é gratuito e mostra anúncios do Google AdMob: um anúncio ocasional entre os buracos (nunca enquanto você joga) e um anúncio opcional que você pode escolher assistir para ganhar dicas extras. Para exibir e medir anúncios e evitar fraudes, o Google pode coletar e processar informações como o ID de publicidade, o endereço IP, a localização aproximada obtida do IP, dados do aparelho e do app e sua interação com os anúncios. Saiba mais em <a href=\"https://policies.google.com/technologies/partner-sites?hl=pt-BR\">Como o Google usa informações de sites ou apps que utilizam nossos serviços</a> e na <a href=\"https://policies.google.com/privacy?hl=pt-BR\">Política de Privacidade do Google</a>. No Espaço Econômico Europeu, no Reino Unido e na Suíça o jogo pede seu consentimento antes; você pode mudar a escolha em <strong>Ajustes → Opções de privacidade (aparece onde o consentimento é exigido)</strong>.",
        "pgs": "Se você optar por usar o Google Play Games, o jogo envia suas estrelas totais, os buracos concluídos e sua sequência diária, as conquistas que você desbloqueia e seu progresso salvo ao Google Play Games para que placares, conquistas e salvamento na nuvem funcionem. Isso é tratado pelo Google conforme a <a href=\"https://policies.google.com/privacy?hl=pt-BR\">Política de Privacidade do Google</a>. Se você não entrar, nada disso é enviado.",
        "stats": "O jogo envia eventos anônimos ao Google Analytics para Firebase, como \"buraco concluído\" com o buraco, o número de tacadas, o par e as dicas usadas, \"dica usada\" (e se veio de um anúncio) e \"buraco do dia concluído\" com sua sequência. Também registra os toques nos meus outros jogos e eventos técnicos de anúncios (por exemplo, que um anúncio foi exibido ou não pôde ser carregado) para ajudar a corrigir problemas com anúncios. Eles ficam ligados a um ID de instalação aleatório e o ID de publicidade não é coletado para as estatísticas.",
        "more_h": "Meus outros jogos",
        "more": "O jogo baixa a lista dos meus outros jogos e seus ícones do meu site, nesimapps.com. Como em qualquer pedido na web, o provedor de hospedagem recebe seu endereço IP. Tocar em um jogo abre a página dele no Google Play.",
    },
}

# iPhone: yukaridaki metin Google Play surumunu anlatir; iOS'ta farkli olanlar ayri bolumde (cocuklar basligindan once).
IOS = {
    "en": "On iPhone the game uses Apple's services instead of the Google Play ones described above, and it has no in-app purchases. If you are signed in to Game Center, your total stars, completed holes, daily streak and the achievements you unlock are sent to Apple's Game Center. When iCloud is turned on, your progress (best results, stars and streak) is also stored in your iCloud key-value storage, tied to your Apple Account, so it comes back on your other devices; I cannot see it. Ads (Google AdMob), usage statistics and crash reports work as described above.",
    "tr": "iPhone'da oyun, yukarıda anlatılan Google Play hizmetleri yerine Apple'ın hizmetlerini kullanır; uygulama içi satın alma yoktur. Game Center'da oturum açıksa toplam yıldızların, tamamladığın delikler, günlük serin ve açtığın başarımlar Apple'ın Game Center'ına gönderilir. iCloud açıksa ilerlemen (en iyi sonuçlar, yıldızlar ve seri) ayrıca Apple Kimliğine bağlı iCloud anahtar-değer deposunda saklanır, böylece diğer cihazlarında geri gelir; bunları ben göremem. Reklamlar (Google AdMob), kullanım istatistikleri ve çökme raporları yukarıda anlatıldığı gibi çalışır.",
    "es": "En iPhone el juego usa los servicios de Apple en lugar de los de Google Play descritos arriba, y no tiene compras dentro de la app. Si has iniciado sesión en Game Center, tus estrellas totales, los hoyos completados, tu racha diaria y los logros que desbloqueas se envían a Game Center de Apple. Si iCloud está activado, tu progreso (mejores resultados, estrellas y racha) también se guarda en el almacenamiento clave-valor de iCloud, vinculado a tu cuenta de Apple, así vuelve en tus otros dispositivos; yo no puedo verlo. Los anuncios (Google AdMob), las estadísticas de uso y los informes de fallos funcionan como se describe arriba.",
    "pt": "No iPhone o jogo usa os serviços da Apple em vez dos do Google Play descritos acima, e não tem compras no app. Se você estiver conectado ao Game Center, suas estrelas totais, os buracos concluídos, sua sequência diária e as conquistas desbloqueadas são enviadas ao Game Center da Apple. Com o iCloud ativado, seu progresso (melhores resultados, estrelas e sequência) também fica no armazenamento chave-valor do iCloud, vinculado à sua conta Apple, e volta nos seus outros aparelhos; eu não consigo vê-lo. Os anúncios (Google AdMob), as estatísticas de uso e os relatórios de falhas funcionam como descrito acima.",
}


def section(lang, body):
    t = P[lang]
    body = body.replace("Slinglings", "Holelings")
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
    iphone = "<h3>iPhone</h3>\n    <p>%s</p>\n    " % IOS[lang]
    return "".join([head, para(progress, t["progress"]), para(ads, t["ads"]), para(pgs, t["pgs"]), buy, para(stats, t["stats"]), crash, more, iphone, kids, rights, contact])


out = src.replace("--bg:#1B2540; --card:#27345A; --text:#F6F1E6; --dim:#D9DFF0; --accent:#FFD84D; --link:#9CC3FF;",
                  "--bg:#12351F; --card:#1D4B2D; --text:#FFF8E1; --dim:#D4E8D6; --accent:#FFD84A; --link:#9ADFB0;")
for lang in ("en", "tr", "es", "pt"):
    a = out.index('<section id="%s"' % lang)
    b = out.index("</section>", a)
    out = out[:a] + section(lang, out[a:b]) + out[b:]
out = out.replace("Slinglings", "Holelings")
for bad in ("courier", "postacı", "cartero", "carteiro", "shots", "atış sayı", "tiros", "level", "bölüm numarası", "nivel", "fase"):
    for m in re.finditer(bad, out, flags=re.I):
        print("UYARI: kalan Slinglings ifadesi:", out[max(0, m.start() - 60):m.end() + 60].replace("\n", " "))

dst = os.path.join(G, "holelings")
os.makedirs(dst, exist_ok=True)
io.open(os.path.join(dst, "privacy.html"), "w", encoding="utf-8", newline="\n").write(out)
print("ok", os.path.join(dst, "privacy.html"))
