# -*- coding: utf-8 -*-
"""Knotlings gizlilik sayfasini (knotlings/privacy.html) uretir; ortak bolumler (satin alma, cokme, cocuklar, haklar, iletisim)
ve stil pinlings/privacy.html'den alinir (once o sayfa uretilmis olmali). Oyuna ozgu bolumler asagida
(Dioralings iskeletinden; koddan dogrulandi 11.12.2026: ui/Events.kt olaylari sceneStart/sceneComplete/hintUsed/crossPromoClick, Crashlytics, AdMob gecis + odullu, remove_ads, Play Games Saved Games istege bagli).
Calistir: py -3 -X utf8 tools/gen_privacy_knotlings.py   Yururluk tarihi yayin gununde guncellenir."""
import io, os, re

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = io.open(os.path.join(G, "pinlings", "privacy.html"), encoding="utf-8").read()

DATE = {"en": "11 December 2026", "tr": "11 Aralık 2026", "es": "11 de diciembre de 2026", "pt": "11 de dezembro de 2026"}

P = {
    "en": {
        "intro": "Knotlings (\"the game\") is a relaxing rope untangling puzzle: you drag cute characters around the board until no ropes cross. It is made by Nesim Razon, an individual developer (\"I\", \"me\"). The game has no accounts; I do not sell any data and I do not operate servers for the game.",
        "progress": "Your stars, the levels you have finished, your Daily Knot streak, the friend you chose as leader, ads-removed status and your settings (sound, vibration, language) are stored on your phone. If you choose to sign in to Google Play Games, this progress is also backed up to Google's Play Games cloud (Saved Games) and synced across your devices; I cannot see it. If Android backup is turned on, Android may include your data in your device backup to your Google account. \"Reset progress\" in Settings erases the progress on the phone. Uninstalling the game or clearing its data deletes the data on your phone.",
        "pgs": "If you choose to sign in to Google Play Games (optional), the game saves your progress (stars, finished levels, streak, settings) to Google's Play Games cloud so you can restore it and continue on another device, and it can show achievements and leaderboards. This data is handled by Google under the <a href=\"https://policies.google.com/privacy\">Google Privacy Policy</a>; you can delete it from your Google account (Play Games settings). If you do not sign in, nothing is sent.",
        "ads": 'The game is free and shows ads provided by Google AdMob: an occasional ad between levels (never while you are playing) and an optional ad you can choose to watch to get an extra hint. To serve and measure ads and to prevent fraud, Google may collect and process information such as your device\'s advertising ID, IP address, approximate location derived from the IP address, device and app information, and how you interact with ads. Learn more in <a href="https://policies.google.com/technologies/partner-sites">How Google uses information from sites or apps that use its services</a> and the <a href="https://policies.google.com/privacy">Google Privacy Policy</a>. In the European Economic Area, the United Kingdom and Switzerland the game asks for your consent first (Google\'s consent form); you can change your choice in the game under <strong>Settings → Privacy options (shown where consent is required)</strong>.',
        "stats": "The game sends anonymous events to Google Analytics for Firebase, such as \"level started\" and \"level completed\" (regular level or Daily Knot) with the level, the time taken and the stars, and \"hint used\" (free or from an ad). It also records taps on my other games and technical ad events (for example that an ad was shown or failed to load) to help fix ad problems. They are linked to a random installation ID, not to you, and the advertising ID is not collected for analytics.",
        "more_h": "My other games",
        "more": "The game downloads the list of my other games and their icons from my website, nesimapps.com. As with any web request, the hosting provider receives your IP address. Tapping a game opens its Google Play page.",
    },
    "tr": {
        "intro": "Knotlings (\"oyun\"), rahatlatıcı bir ip çözme bulmacasıdır: sevimli karakterleri, hiçbir ip kesişmeyene kadar tahtada sürüklersin. Bağımsız geliştirici Nesim Razon (\"ben\") tarafından yapılmıştır. Oyunda hesap yoktur; hiçbir veriyi satmam ve oyun için sunucu işletmem.",
        "progress": "Yıldızların, bitirdiğin bölümler, Günün Düğümü serin, lider seçtiğin arkadaş, reklamların kaldırılmış olup olmadığı ve ayarların (ses, titreşim, dil) telefonunda saklanır. İsteğe bağlı olarak Google Play Games'e giriş yaparsan bu ilerleme Google'ın Play Games bulutuna da (Kayıtlı Oyunlar) yedeklenir ve cihazların arasında eşitlenir; ben göremem. Android yedekleme açıksa Android verilerini Google hesabına cihaz yedeğinin içine alabilir. Ayarlar'daki \"İlerlemeyi sıfırla\" ilerlemeni telefonda siler. Oyunu kaldırmak veya verilerini temizlemek telefondaki verileri siler.",
        "pgs": "Google Play Games'e giriş yapmayı seçersen (isteğe bağlı) oyun ilerlemeni (yıldızlar, bitirilen bölümler, seri, ayarlar) geri yükleyip başka bir cihazda devam edebilmen için Google'ın Play Games bulutuna kaydeder; başarımları ve liderlik tablolarını da gösterebilir. Bu veriyi Google, <a href=\"https://policies.google.com/privacy\">Google Gizlilik Politikası</a> kapsamında yönetir; Google hesabından (Play Games ayarları) silebilirsin. Giriş yapmazsan hiçbir şey gönderilmez.",
        "ads": 'Oyun ücretsizdir ve Google AdMob reklamları gösterir: bölümler arasında ara sıra bir reklam (oynarken asla) ve ekstra ipucu kazanmak için izlemeyi seçebileceğin isteğe bağlı bir reklam. Reklamları göstermek, ölçmek ve sahtekârlığı önlemek için Google cihazının reklam kimliği, IP adresi, IP adresinden türetilen yaklaşık konum, cihaz ve uygulama bilgileri ve reklamlarla etkileşimin gibi bilgileri toplayıp işleyebilir. Ayrıntılar için <a href="https://policies.google.com/technologies/partner-sites">Google, hizmetlerini kullanan sitelerden veya uygulamalardan elde edilen bilgileri nasıl kullanır</a> ve <a href="https://policies.google.com/privacy">Google Gizlilik Politikası</a>. Avrupa Ekonomik Alanı, Birleşik Krallık ve İsviçre\'de oyun önce onayını ister (Google\'ın onay formu); seçimini oyunda <strong>Ayarlar → Gizlilik seçenekleri (onay gereken yerlerde görünür)</strong> bölümünden değiştirebilirsin.',
        "stats": "Oyun Google Analytics for Firebase'e, bölümü (normal bölüm ya da Günün Düğümü), süreyi ve yıldızı içeren \"bölüm başladı\" ve \"bölüm tamamlandı\" ile \"ipucu kullanıldı\" (ücretsiz ya da reklamdan) gibi anonim olaylar gönderir. Ayrıca diğer oyunlarıma yapılan dokunuşları ve reklam sorunlarını çözmeye yardım eden teknik reklam olaylarını (örneğin bir reklamın gösterildiğini ya da yüklenemediğini) kaydeder. Bunlar sana değil, rastgele bir kurulum kimliğine bağlıdır ve reklam kimliği analiz için toplanmaz.",
        "more_h": "Diğer oyunlarım",
        "more": "Oyun, diğer oyunlarımın listesini ve simgelerini sitem nesimapps.com'dan indirir. Her web isteğinde olduğu gibi barındırma sağlayıcısı IP adresini alır. Bir oyuna dokunmak onun Google Play sayfasını açar.",
    },
    "es": {
        "intro": "Knotlings («el juego») es un relajante puzle de desenredar cuerdas: arrastras adorables personajes por el tablero hasta que ninguna cuerda se cruce. Lo ha creado Nesim Razon, desarrollador independiente. El juego no tiene cuentas; no vendo ningún dato y no gestiono servidores para el juego.",
        "progress": "Tus estrellas, los niveles que has terminado, tu racha del Nudo del día, el amigo que elegiste como líder, si has quitado los anuncios y tus ajustes (sonido, vibración, idioma) se guardan en tu teléfono. Si decides iniciar sesión en Google Play Games (opcional), este progreso también se copia en la nube de Play Games de Google (Partidas guardadas) y se sincroniza entre tus dispositivos; yo no puedo verlo. Si la copia de seguridad de Android está activada, Android puede incluir tus datos en la copia de tu dispositivo en tu cuenta de Google. «Reiniciar progreso» en Ajustes borra el progreso del teléfono. Desinstalar el juego o borrar sus datos elimina los datos del teléfono.",
        "pgs": "Si decides iniciar sesión en Google Play Games (opcional), el juego guarda tu progreso (estrellas, niveles terminados, racha, ajustes) en la nube de Play Games de Google para que puedas restaurarlo y continuar en otro dispositivo, y puede mostrar logros y tablas de clasificación. Google gestiona estos datos según la <a href=\"https://policies.google.com/privacy\">Política de Privacidad de Google</a>; puedes eliminarlos desde tu cuenta de Google (ajustes de Play Games). Si no inicias sesión, no se envía nada.",
        "ads": 'El juego es gratuito y muestra anuncios de Google AdMob: un anuncio ocasional entre niveles (nunca mientras juegas) y un anuncio opcional que puedes decidir ver para conseguir una pista extra. Para mostrar y medir anuncios y prevenir el fraude, Google puede recopilar y procesar información como el ID de publicidad de tu dispositivo, la dirección IP, la ubicación aproximada derivada de la IP, información del dispositivo y de la app y cómo interactúas con los anuncios. Más información en <a href="https://policies.google.com/technologies/partner-sites">Cómo usa Google la información de sitios o apps que usan sus servicios</a> y la <a href="https://policies.google.com/privacy">Política de Privacidad de Google</a>. En el Espacio Económico Europeo, el Reino Unido y Suiza el juego pide tu consentimiento primero (formulario de consentimiento de Google); puedes cambiar tu elección en el juego en <strong>Ajustes → Opciones de privacidad (visible donde se requiere consentimiento)</strong>.',
        "stats": "El juego envía eventos anónimos a Google Analytics para Firebase, como «nivel iniciado» y «nivel completado» (nivel normal o Nudo del día) con el nivel, el tiempo empleado y las estrellas, y «pista usada» (gratuita o de un anuncio). También registra los toques en mis otros juegos y eventos técnicos de anuncios (por ejemplo, que un anuncio se mostró o no se pudo cargar) para ayudar a resolver problemas con los anuncios. Están vinculados a un ID de instalación aleatorio, no a ti, y el ID de publicidad no se recopila para analítica.",
        "more_h": "Mis otros juegos",
        "more": "El juego descarga la lista de mis otros juegos y sus iconos desde mi sitio web, nesimapps.com. Como en cualquier petición web, el proveedor de alojamiento recibe tu dirección IP. Al tocar un juego se abre su página de Google Play.",
    },
    "pt": {
        "intro": "Knotlings (\"o jogo\") é um quebra-cabeça relaxante de desembaraçar cordas: você arrasta personagens fofos pelo tabuleiro até que nenhuma corda se cruze. Foi criado por Nesim Razon, desenvolvedor independente. O jogo não tem contas; eu não vendo nenhum dado e não opero servidores para o jogo.",
        "progress": "Suas estrelas, as fases que você terminou, sua sequência do Nó do dia, o amigo que você escolheu como líder, se os anúncios foram removidos e suas configurações (som, vibração, idioma) ficam no seu celular. Se você optar por entrar no Google Play Games (opcional), esse progresso também é copiado para a nuvem do Play Games do Google (Jogos salvos) e sincronizado entre seus dispositivos; eu não consigo ver. Se o backup do Android estiver ativado, o Android pode incluir seus dados no backup do dispositivo na sua conta Google. \"Reiniciar progresso\" em Ajustes apaga o progresso no celular. Desinstalar o jogo ou limpar seus dados apaga os dados do celular.",
        "pgs": "Se você optar por entrar no Google Play Games (opcional), o jogo salva seu progresso (estrelas, fases terminadas, sequência, configurações) na nuvem do Play Games do Google para você restaurá-lo e continuar em outro dispositivo, e pode mostrar conquistas e placares. Esses dados são tratados pelo Google conforme a <a href=\"https://policies.google.com/privacy\">Política de Privacidade do Google</a>; você pode excluí-los da sua conta Google (configurações do Play Games). Se você não entrar, nada é enviado.",
        "ads": 'O jogo é gratuito e mostra anúncios do Google AdMob: um anúncio ocasional entre as fases (nunca enquanto você joga) e um anúncio opcional que você pode escolher assistir para ganhar uma dica extra. Para exibir e medir anúncios e prevenir fraudes, o Google pode coletar e processar informações como o ID de publicidade do seu dispositivo, endereço IP, localização aproximada derivada do IP, informações do dispositivo e do app e como você interage com os anúncios. Saiba mais em <a href="https://policies.google.com/technologies/partner-sites">Como o Google usa informações de sites ou apps que usam seus serviços</a> e na <a href="https://policies.google.com/privacy">Política de Privacidade do Google</a>. No Espaço Econômico Europeu, no Reino Unido e na Suíça o jogo pede seu consentimento primeiro (formulário de consentimento do Google); você pode mudar sua escolha no jogo em <strong>Ajustes → Opções de privacidade (exibido onde o consentimento é exigido)</strong>.',
        "stats": "O jogo envia eventos anônimos ao Google Analytics para Firebase, como \"fase iniciada\" e \"fase concluída\" (fase normal ou Nó do dia) com a fase, o tempo gasto e as estrelas, e \"dica usada\" (grátis ou de um anúncio). Também registra toques nos meus outros jogos e eventos técnicos de anúncios (por exemplo, que um anúncio foi exibido ou falhou ao carregar) para ajudar a resolver problemas com anúncios. Eles são vinculados a um ID de instalação aleatório, não a você, e o ID de publicidade não é coletado para análise.",
        "more_h": "Meus outros jogos",
        "more": "O jogo baixa a lista dos meus outros jogos e seus ícones do meu site, nesimapps.com. Como em qualquer pedido na web, o provedor de hospedagem recebe seu endereço IP. Tocar em um jogo abre a página dele no Google Play.",
    },
}


def section(lang, body):
    t = P[lang]
    body = body.replace("Pinlings", "Knotlings")
    body = re.sub(r'(<p class="meta">[^:<]+: )[^<]+', lambda m: m.group(1) + DATE[lang], body, count=1)
    # parcalar: giris, ilerleme, reklam, Play Games, satin alma, istatistik, cokme, diger oyunlar, iPhone, cocuklar, haklar, iletisim
    parts = re.split(r"(?=<h3>)", body)
    assert len(parts) == 12, (lang, len(parts))
    head, progress, ads, pgs, buy, stats, crash, more, iphone, kids, rights, contact = parts

    def para(block, text):
        return re.sub(r"(</h3>\s*<p>).*?(</p>)", lambda m: m.group(1) + text + m.group(2), block, count=1, flags=re.S)

    head, n = re.subn(r"<p>(?!<).*?</p>", lambda m: "<p>" + t["intro"] + "</p>", head, count=1, flags=re.S)
    assert n == 1, lang
    assert "Play Games" in pgs and "iPhone" in iphone, lang
    return "".join([head, para(progress, t["progress"]), para(ads, t["ads"]), para(pgs, t["pgs"]), buy, para(stats, t["stats"]), crash, para(more, t["more"]), kids, rights, contact])


out = src.replace("--bg:#150C3C; --card:#241659; --text:#F4F0FF; --dim:#CFC6F0; --accent:#3CE6F5; --link:#7FD8FF;",
                  "--bg:#1E1B3A; --card:#2E2A55; --text:#F6F2FF; --dim:#D6CFF0; --accent:#FF8A3D; --link:#FFC38F;")
for lang in ("en", "tr", "es", "pt"):
    a = out.index('<section id="%s"' % lang)
    b = out.index("</section>", a)
    out = out[:a] + section(lang, out[a:b]) + out[b:]
out = out.replace("Pinlings", "Knotlings")
for bad in ("bowling", "bolo", "boliche", "lobut", "pin ", "neon", "Game Center", "iCloud"):
    for m in re.finditer(bad, out, flags=re.I):
        print("UYARI: kalan ifade:", out[max(0, m.start() - 60):m.end() + 60].replace("\n", " "))

dst = os.path.join(G, "knotlings")
os.makedirs(dst, exist_ok=True)
io.open(os.path.join(dst, "privacy.html"), "w", encoding="utf-8", newline="\n").write(out)
print("ok", os.path.join(dst, "privacy.html"))
