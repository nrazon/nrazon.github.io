# -*- coding: utf-8 -*-
"""Pinlings gizlilik sayfasini (pinlings/privacy.html) uretir; stil ve ortak bolumler Slinglings'inkinden alinir.
Oyuna ozgu bolumler asagida (koddan dogrulandi 7.12.2026: Analytics.kt, AdMobAds.kt, PlayGamesHub.kt, Progress.kt, MoreGames.kt).
Calistir: py -3 tools/gen_privacy_pinlings.py   Yururluk tarihi yayin gununde guncellenir."""
import io, os, re

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = io.open(os.path.join(G, "slinglings", "privacy.html"), encoding="utf-8").read()

DATE = {"en": "9 December 2026", "tr": "9 Aralık 2026", "es": "9 de diciembre de 2026", "pt": "9 de dezembro de 2026"}

# Bolum sirasi Slinglings sayfasiyla ayni (koddan dogrulandi 8.12.2026: Analytics.kt, AdMobAds.kt, PlayGamesHub.kt, Progress, MoreGames.kt).
P = {
    "en": {
        "intro": 'Pinlings ("the game") is a bowling game with little pin characters, neon salons, rivals to beat and a new puzzle every day. It is made by Nesim Razon, an individual developer ("I", "me"). The game has no accounts; I do not sell any data and I do not operate servers for the game.',
        "progress": "Your career results and stars, best score, puzzle results, daily puzzle result and streak, remaining free hints, ball color, achievements and settings are stored on your phone. If you sign in to Google Play Games, your progress is also saved to Google's cloud with Play Games Saved Games, tied to your Google Play Games profile, so you can continue on another phone; I cannot see it. \"Reset progress\" in Settings erases it on the phone and, when you are signed in, in the cloud save. If Android backup is turned on, Android may also include your data in your device backup to your Google account. Uninstalling the game or clearing its data deletes the data on your phone.",
        "ads": 'The game is free and shows ads provided by Google AdMob: an occasional ad after a match (never while you are playing) and an optional ad you can choose to watch to get a hint. To serve and measure ads and to prevent fraud, Google may collect and process information such as your device\'s advertising ID, IP address, approximate location derived from the IP address, device and app information, and how you interact with ads. Learn more in <a href="https://policies.google.com/technologies/partner-sites">How Google uses information from sites or apps that use its services</a> and the <a href="https://policies.google.com/privacy">Google Privacy Policy</a>. In the European Economic Area, the United Kingdom and Switzerland the game asks for your consent first; you can change your choice in the game under <strong>Settings → Privacy options (shown where consent is required)</strong>.',
        "pgs": "If you choose to use Google Play Games, the game sends your best score, your daily puzzle result and your longest streak, the achievements you unlock and your saved progress to Google Play Games so that leaderboards, achievements and cloud save work. This is handled by Google under the <a href=\"https://policies.google.com/privacy\">Google Privacy Policy</a>. If you do not sign in, none of this is sent.",
        "stats": "The game sends anonymous events to Google Analytics for Firebase, such as \"match finished\" with the mode, the rival, the result, the number of throws and the stars, \"hint used\" and \"daily puzzle solved\" with your streak. It also records taps on my other games and technical ad events (for example that an ad was shown or failed to load) to help fix ad problems. They are linked to a random installation ID, not to you, and the advertising ID is not collected for analytics.",
        "more_h": "My other games",
        "more": "The game downloads the list of my other games and their icons from my website, nesimapps.com. As with any web request, the hosting provider receives your IP address. Tapping a game opens its Google Play page.",
    },
    "tr": {
        "intro": 'Pinlings ("oyun") sevimli lobut karakterleri, neon salonları, yenilecek rakipleri ve her gün yeni bir bulmacası olan bir bowling oyunudur. Bağımsız geliştirici Nesim Razon ("ben") tarafından yapılmıştır. Oyunda hesap yoktur; hiçbir veriyi satmam ve oyun için sunucu işletmem.',
        "progress": "Kariyer sonuçların ve yıldızların, en iyi skorun, bulmaca sonuçların, günlük bulmaca sonucun ve serin, kalan ücretsiz ipuçların, top rengin, başarımların ve ayarların telefonunda saklanır. Google Play Games'e giriş yaparsan ilerlemen Play Games Kayıtlı Oyunlar ile Google'ın bulutuna da kaydedilir, Google Play Games profiline bağlıdır ve başka bir telefonda devam edebilirsin; ben göremem. Ayarlar'daki \"İlerlemeyi sıfırla\" bunu telefonda ve giriş yaptıysan bulut kaydında siler. Android yedekleme açıksa Android verilerini Google hesabına cihaz yedeğinin içine de alabilir. Oyunu kaldırmak veya verilerini temizlemek telefondaki verileri siler.",
        "ads": 'Oyun ücretsizdir ve Google AdMob reklamları gösterir: bir maçtan sonra ara sıra bir reklam (oynarken asla) ve ipucu kazanmak için izlemeyi seçebileceğin isteğe bağlı bir reklam. Reklamları göstermek, ölçmek ve sahtekârlığı önlemek için Google cihazının reklam kimliği, IP adresi, IP adresinden türetilen yaklaşık konum, cihaz ve uygulama bilgileri ve reklamlarla etkileşimin gibi bilgileri toplayıp işleyebilir. Ayrıntılar için <a href="https://policies.google.com/technologies/partner-sites">Google, hizmetlerini kullanan sitelerden veya uygulamalardan elde edilen bilgileri nasıl kullanır</a> ve <a href="https://policies.google.com/privacy">Google Gizlilik Politikası</a>. Avrupa Ekonomik Alanı, Birleşik Krallık ve İsviçre\'de oyun önce onayını ister; seçimini oyunda <strong>Ayarlar → Gizlilik seçenekleri (onay gereken yerlerde görünür)</strong> bölümünden değiştirebilirsin.',
        "pgs": "Google Play Games'i kullanmayı seçersen oyun en iyi skorunu, günlük bulmaca sonucunu ve en uzun serini, açtığın başarımları ve kayıtlı ilerlemeni, liderlik tabloları, başarımlar ve bulut kaydı çalışsın diye Google Play Games'e gönderir. Bunu Google, <a href=\"https://policies.google.com/privacy\">Google Gizlilik Politikası</a> kapsamında yürütür. Giriş yapmazsan bunların hiçbiri gönderilmez.",
        "stats": "Oyun Google Analytics for Firebase'e \"maç bitti\" (mod, rakip, sonuç, atış sayısı ve yıldızlar), \"ipucu kullanıldı\" ve serinle birlikte \"günlük bulmaca çözüldü\" gibi anonim olaylar gönderir. Ayrıca diğer oyunlarıma yapılan dokunuşları ve reklam sorunlarını çözmeye yardım eden teknik reklam olaylarını (örneğin bir reklamın gösterildiğini ya da yüklenemediğini) kaydeder. Bunlar sana değil, rastgele bir kurulum kimliğine bağlıdır ve reklam kimliği analiz için toplanmaz.",
        "more_h": "Diğer oyunlarım",
        "more": "Oyun, diğer oyunlarımın listesini ve simgelerini sitem nesimapps.com'dan indirir. Her web isteğinde olduğu gibi barındırma sağlayıcısı IP adresini alır. Bir oyuna dokunmak onun Google Play sayfasını açar.",
    },
    "es": {
        "intro": "Pinlings («el juego») es un juego de bolos con pequeños personajes-bolo, salones de neón, rivales a los que vencer y un puzle nuevo cada día. Lo ha creado Nesim Razon, desarrollador independiente. El juego no tiene cuentas; no vendo ningún dato y no gestiono servidores para el juego.",
        "progress": "Tus resultados de la carrera y estrellas, tu mejor puntuación, los resultados de los puzles, el resultado y la racha del puzle diario, las pistas gratuitas que te quedan, el color de la bola, tus logros y tus ajustes se guardan en tu teléfono. Si inicias sesión en Google Play Games, tu progreso también se guarda en la nube de Google con Partidas guardadas de Play Games, vinculado a tu perfil de Google Play Games, para que puedas continuar en otro teléfono; yo no puedo verlo. «Restablecer progreso» en Ajustes lo borra en el teléfono y, si has iniciado sesión, en la nube. Si la copia de seguridad de Android está activada, Android también puede incluir tus datos en la copia de tu dispositivo en tu cuenta de Google. Desinstalar el juego o borrar sus datos elimina los datos del teléfono.",
        "ads": 'El juego es gratuito y muestra anuncios de Google AdMob: un anuncio ocasional después de una partida (nunca mientras juegas) y un anuncio opcional que puedes decidir ver para conseguir una pista. Para mostrar y medir anuncios y prevenir el fraude, Google puede recopilar y procesar información como el ID de publicidad de tu dispositivo, la dirección IP, la ubicación aproximada derivada de la IP, información del dispositivo y de la app y cómo interactúas con los anuncios. Más información en <a href="https://policies.google.com/technologies/partner-sites">Cómo usa Google la información de sitios o apps que usan sus servicios</a> y la <a href="https://policies.google.com/privacy">Política de Privacidad de Google</a>. En el Espacio Económico Europeo, el Reino Unido y Suiza el juego pide tu consentimiento primero; puedes cambiar tu elección en el juego en <strong>Ajustes → Opciones de privacidad (visible donde se requiere consentimiento)</strong>.',
        "pgs": "Si decides usar Google Play Games, el juego envía tu mejor puntuación, tu resultado del puzle diario y tu racha más larga, los logros que desbloqueas y tu progreso guardado a Google Play Games para que funcionen las tablas de clasificación, los logros y la nube. Esto lo gestiona Google según la <a href=\"https://policies.google.com/privacy\">Política de Privacidad de Google</a>. Si no inicias sesión, nada de esto se envía.",
        "stats": "El juego envía eventos anónimos a Google Analytics para Firebase, como «partida terminada» con el modo, el rival, el resultado, el número de tiros y las estrellas, «pista usada» y «puzle diario resuelto» con tu racha. También registra los toques en mis otros juegos y eventos técnicos de anuncios (por ejemplo, que un anuncio se mostró o no se pudo cargar) para ayudar a resolver problemas con los anuncios. Están vinculados a un ID de instalación aleatorio, no a ti, y el ID de publicidad no se recopila para analítica.",
        "more_h": "Mis otros juegos",
        "more": "El juego descarga la lista de mis otros juegos y sus iconos desde mi sitio web, nesimapps.com. Como en cualquier petición web, el proveedor de alojamiento recibe tu dirección IP. Al tocar un juego se abre su página de Google Play.",
    },
    "pt": {
        "intro": 'Pinlings ("o jogo") é um jogo de boliche com pequenos personagens-pino, salões de neon, rivais para vencer e um desafio novo todo dia. Foi criado por Nesim Razon, desenvolvedor independente. O jogo não tem contas; eu não vendo nenhum dado e não opero servidores para o jogo.',
        "progress": "Seus resultados da carreira e estrelas, sua melhor pontuação, os resultados dos quebra-cabeças, o resultado e a sequência do desafio diário, as dicas grátis restantes, a cor da bola, suas conquistas e suas configurações ficam no seu celular. Se você entrar no Google Play Games, seu progresso também é salvo na nuvem do Google com Jogos salvos do Play Games, vinculado ao seu perfil do Google Play Games, para você continuar em outro celular; eu não consigo ver. \"Redefinir progresso\" nas Configurações apaga isso no celular e, se você estiver conectado, na nuvem. Se o backup do Android estiver ativado, o Android também pode incluir seus dados no backup do dispositivo na sua conta Google. Desinstalar o jogo ou limpar seus dados apaga os dados do celular.",
        "ads": 'O jogo é gratuito e mostra anúncios do Google AdMob: um anúncio ocasional depois de uma partida (nunca enquanto você joga) e um anúncio opcional que você pode escolher assistir para ganhar uma dica. Para exibir e medir anúncios e prevenir fraudes, o Google pode coletar e processar informações como o ID de publicidade do seu dispositivo, endereço IP, localização aproximada derivada do IP, informações do dispositivo e do app e como você interage com os anúncios. Saiba mais em <a href="https://policies.google.com/technologies/partner-sites">Como o Google usa informações de sites ou apps que usam seus serviços</a> e na <a href="https://policies.google.com/privacy">Política de Privacidade do Google</a>. No Espaço Econômico Europeu, no Reino Unido e na Suíça o jogo pede seu consentimento primeiro; você pode mudar sua escolha no jogo em <strong>Configurações → Opções de privacidade (exibido onde o consentimento é exigido)</strong>.',
        "pgs": "Se você optar por usar o Google Play Games, o jogo envia sua melhor pontuação, seu resultado do desafio diário e sua maior sequência, as conquistas que você desbloqueia e seu progresso salvo ao Google Play Games para que placares, conquistas e salvamento na nuvem funcionem. Isso é tratado pelo Google conforme a <a href=\"https://policies.google.com/privacy\">Política de Privacidade do Google</a>. Se você não entrar, nada disso é enviado.",
        "stats": "O jogo envia eventos anônimos ao Google Analytics para Firebase, como \"partida concluída\" com o modo, o rival, o resultado, o número de arremessos e as estrelas, \"dica usada\" e \"desafio diário resolvido\" com a sua sequência. Também registra toques nos meus outros jogos e eventos técnicos de anúncios (por exemplo, que um anúncio foi exibido ou falhou ao carregar) para ajudar a resolver problemas com anúncios. Eles são vinculados a um ID de instalação aleatório, não a você, e o ID de publicidade não é coletado para análise.",
        "more_h": "Meus outros jogos",
        "more": "O jogo baixa a lista dos meus outros jogos e seus ícones do meu site, nesimapps.com. Como em qualquer pedido na web, o provedor de hospedagem recebe seu endereço IP. Tocar em um jogo abre a página dele no Google Play.",
    },
}

IOS = {
    "en": "On iPhone the game uses Apple's services instead of the Google Play ones described above, and it has no in-app purchases. If you are signed in to Game Center, your total stars, best scores and the achievements you unlock are sent to Apple's Game Center. When iCloud is turned on, your progress is also stored in your iCloud key-value storage, tied to your Apple Account, so it comes back on your other devices; I cannot see it. Ads (Google AdMob), usage statistics and crash reports work as described above.",
    "tr": "iPhone'da oyun, yukarıda anlatılan Google Play hizmetleri yerine Apple'ın hizmetlerini kullanır; uygulama içi satın alma yoktur. Game Center'da oturum açıksa toplam yıldızların, en iyi skorların ve açtığın başarımlar Apple'ın Game Center'ına gönderilir. iCloud açıksa ilerlemen Apple Hesabına bağlı iCloud anahtar-değer depolamanda da saklanır ve diğer cihazlarında geri gelir; ben göremem. Reklamlar (Google AdMob), kullanım istatistikleri ve çökme raporları yukarıda anlatıldığı gibi çalışır.",
    "es": "En iPhone el juego usa los servicios de Apple en lugar de los de Google Play descritos arriba, y no tiene compras dentro de la app. Si has iniciado sesión en Game Center, tus estrellas totales, tus mejores puntuaciones y los logros que desbloqueas se envían al Game Center de Apple. Si iCloud está activado, tu progreso también se guarda en tu almacenamiento clave-valor de iCloud, vinculado a tu cuenta de Apple, y vuelve a tus otros dispositivos; yo no puedo verlo. Los anuncios (Google AdMob), las estadísticas de uso y los informes de fallos funcionan como se describe arriba.",
    "pt": "No iPhone o jogo usa os serviços da Apple em vez dos do Google Play descritos acima, e não tem compras no app. Se você estiver conectado ao Game Center, suas estrelas totais, suas melhores pontuações e as conquistas que você desbloqueia são enviadas ao Game Center da Apple. Quando o iCloud está ativado, seu progresso também é guardado no armazenamento chave-valor do iCloud, vinculado à sua Conta Apple, e volta nos seus outros dispositivos; eu não consigo ver. Os anúncios (Google AdMob), as estatísticas de uso e os relatórios de falhas funcionam como descrito acima.",
}


def section(lang, body):
    t = P[lang]
    body = body.replace("Slinglings", "Pinlings")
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
                  "--bg:#150C3C; --card:#241659; --text:#F4F0FF; --dim:#CFC6F0; --accent:#3CE6F5; --link:#7FD8FF;")
for lang in ("en", "tr", "es", "pt"):
    a = out.index('<section id="%s"' % lang)
    b = out.index("</section>", a)
    out = out[:a] + section(lang, out[a:b]) + out[b:]
out = out.replace("Slinglings", "Pinlings")
for bad in ("courier", "postacı", "cartero", "carteiro", "hole", "delik", "hoyo", "buraco", "golf", "level", "bölüm numarası", "nivel", "fase"):
    for m in re.finditer(bad, out, flags=re.I):
        print("UYARI: kalan Slinglings ifadesi:", out[max(0, m.start() - 60):m.end() + 60].replace("\n", " "))

dst = os.path.join(G, "pinlings")
os.makedirs(dst, exist_ok=True)
io.open(os.path.join(dst, "privacy.html"), "w", encoding="utf-8", newline="\n").write(out)
print("ok", os.path.join(dst, "privacy.html"))
