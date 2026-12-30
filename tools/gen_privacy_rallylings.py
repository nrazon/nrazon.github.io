# -*- coding: utf-8 -*-
"""Rallylings gizlilik sayfasini (rallylings/privacy.html) uretir. Kalip: gloplings/privacy.html.
Koddan dogrulandi 30.12.2026: Analytics.kt olaylari match_start / match_end / tutorial_complete / cross_promo_click + ad_event,
Crashlytics, AdMob gecis reklami (maclar arasinda) + odullu (yalniz dunun gunluk maci), yerel ilerleme, Diger oyunlar listesi,
reklamsiz satin alma (yalniz Android). Play Games Android'de KAPALI (kayit yapilinca bu sayfa guncellenir).
Calistir: py -3 -X utf8 tools/gen_privacy_rallylings.py   Yururluk tarihi yayin gununde guncellenir."""
import io, os, re
import ios_privacy

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = io.open(os.path.join(G, "gloplings", "privacy.html"), encoding="utf-8").read()
src = ios_privacy.strip(src)
DATE = {"en": "30 December 2026", "tr": "30 Aralık 2026", "es": "30 de diciembre de 2026", "pt": "30 de dezembro de 2026"}

P = {
 "en": {
  "intro": 'Rallylings ("the game") is a table tennis game you play against computer opponents. It is made by Nesim Razon, an individual developer ("I", "me"). The game has no accounts of its own and no online play with other people; I do not sell any data and I do not operate servers for the game.',
  "progress": 'Matches won and lost, your longest rally, your tournament stars, the paddle and ball you picked, your daily-match streak and your settings (sound, music, vibration, language) are stored on your phone. If Android backup is turned on, Android may include your data in your device backup to your Google account. "Reset progress" in Settings erases the progress on the phone. Uninstalling the game or clearing its data deletes the data on your phone.',
  "pgs": 'The Android version of the game does not use Google Play Games sign-in or cloud save at the moment, so your progress is not sent to it.',
  "ads_b": "an occasional ad between matches (never during a match), and an optional video ad that you choose to watch to play a missed daily match",
  "stats": 'The game sends anonymous events to Google Analytics for Firebase: "match started" and "match ended" (the game mode, the venue, the opponent, whether you won, lost or left, the score and how long it took) "tutorial completed" and, when you unlock a new paddle or ball, which one it is. It also records technical ad events (for example that an ad was shown or failed to load) to help fix ad problems. They are linked to a random installation ID, not to you, and the advertising ID is not collected for analytics. It also records when you tap one of my other games in the More games list of the game.',
 },
 "tr": {
  "intro": 'Rallylings ("oyun"), bilgisayar rakiplere karşı oynadığın bir masa tenisi oyunudur. Bağımsız geliştirici Nesim Razon ("ben") tarafından yapılmıştır. Oyunun kendi hesap sistemi ve başka insanlarla çevrimiçi oyun yoktur; hiçbir veriyi satmam ve oyun için sunucu işletmem.',
  "progress": 'Kazandığın ve kaybettiğin maçlar, en uzun rallin, turnuva yıldızların, seçtiğin raket ve top, günlük maç serin ve ayarların (ses, müzik, titreşim, dil) telefonunda saklanır. Android yedekleme açıksa Android verilerini Google hesabına cihaz yedeğinin içine alabilir. Ayarlar\'daki "İlerlemeyi sıfırla" ilerlemeni telefonda siler. Oyunu kaldırmak veya verilerini temizlemek telefondaki verileri siler.',
  "pgs": 'Oyunun Android sürümü şu anda Google Play Games girişi ya da bulut kaydı kullanmıyor; ilerlemen oraya gönderilmez.',
  "ads_b": "maçlar arasında ara sıra bir reklam (maç sırasında asla) ve kaçırdığın günlük maçı oynamak için izlemeyi sen seçersen isteğe bağlı bir video reklam",
  "stats": 'Oyun Google Analytics for Firebase\'e anonim olaylar gönderir: "maç başladı" ve "maç bitti" (oyun modu, salon, rakip, kazanıp kaybettiğin ya da yarıda bıraktığın, skor ve ne kadar sürdüğü) "öğretici tamamlandı" ve yeni bir raket ya da top açtığında hangisi olduğu. Ayrıca reklam sorunlarını çözmeye yardım eden teknik reklam olaylarını (örneğin bir reklamın gösterildiğini ya da yüklenemediğini) kaydeder. Bunlar sana değil, rastgele bir kurulum kimliğine bağlıdır ve reklam kimliği analiz için toplanmaz. Oyundaki Diğer oyunlar listesinden başka bir oyuna dokunduğunda bunu da kaydeder.',
 },
 "es": {
  "intro": 'Rallylings («el juego») es un juego de tenis de mesa contra rivales controlados por el ordenador. Lo ha creado Nesim Razon, desarrollador independiente. El juego no tiene cuentas propias ni juego en línea con otras personas; no vendo ningún dato y no gestiono servidores para el juego.',
  "progress": 'Los partidos ganados y perdidos, tu peloteo más largo, tus estrellas de la gira, la pala y la bola elegidas, tu racha del partido diario y tus ajustes (sonido, música, vibración, idioma) se guardan en tu teléfono. Si la copia de seguridad de Android está activada, Android puede incluir tus datos en la copia de tu dispositivo en tu cuenta de Google. «Borrar progreso» en Ajustes elimina el progreso del teléfono. Desinstalar el juego o borrar sus datos elimina los datos del teléfono.',
  "pgs": 'La versión de Android del juego no usa por ahora el inicio de sesión ni el guardado en la nube de Google Play Games, así que tu progreso no se envía allí.',
  "ads_b": "un anuncio ocasional entre partidos (nunca durante un partido) y un anuncio en vídeo opcional que decides ver para jugar un partido diario que te saltaste",
  "stats": 'El juego envía eventos anónimos a Google Analytics para Firebase: «partido empezado» y «partido terminado» (el modo de juego, la sala, el rival, si ganaste, perdiste o saliste, el marcador y cuánto duró) «tutorial completado» y, al desbloquear una pala o bola nueva, cuál es. También registra eventos técnicos de anuncios (por ejemplo, que un anuncio se mostró o no se pudo cargar) para ayudar a resolver problemas con los anuncios. Están vinculados a un ID de instalación aleatorio, no a ti, y el ID de publicidad no se recopila para analítica. También registra cuando tocas uno de mis otros juegos en la lista Más juegos del juego.',
 },
 "pt": {
  "intro": 'Rallylings ("o jogo") é um jogo de tênis de mesa contra adversários controlados pelo computador. Foi criado por Nesim Razon, desenvolvedor independente. O jogo não tem contas próprias nem partidas online com outras pessoas; eu não vendo nenhum dado e não opero servidores para o jogo.',
  "progress": 'As partidas vencidas e perdidas, seu rali mais longo, suas estrelas da turnê, a raquete e a bola escolhidas, sua sequência da partida diária e suas configurações (som, música, vibração, idioma) ficam no seu celular. Se o backup do Android estiver ativado, o Android pode incluir seus dados no backup do dispositivo na sua conta Google. "Apagar progresso" em Ajustes apaga o progresso no celular. Desinstalar o jogo ou limpar seus dados apaga os dados do celular.',
  "pgs": 'A versão Android do jogo não usa no momento o login nem o salvamento na nuvem do Google Play Games, então seu progresso não é enviado para lá.',
  "ads_b": "um anúncio ocasional entre as partidas (nunca durante uma partida) e um anúncio em vídeo opcional que você escolhe assistir para jogar uma partida diária perdida",
  "stats": 'O jogo envia eventos anônimos ao Google Analytics para Firebase: "partida iniciada" e "partida terminada" (o modo de jogo, a arena, o adversário, se você venceu, perdeu ou saiu, o placar e quanto tempo levou) "tutorial concluído" e, quando você libera uma raquete ou bola nova, qual é. Também registra eventos técnicos de anúncios (por exemplo, que um anúncio foi exibido ou falhou ao carregar) para ajudar a resolver problemas com anúncios. Eles são vinculados a um ID de instalação aleatório, não a você, e o ID de publicidade não é coletado para análise. Também registra quando você toca em um dos meus outros jogos na lista Mais jogos do jogo.',
 },
}


PATH = {"en": ("Settings → Privacy options", "Settings → About → Privacy options"),
        "tr": ("Ayarlar → Gizlilik seçenekleri", "Ayarlar → Hakkında → Gizlilik seçenekleri"),
        "es": ("Ajustes → Opciones de privacidad", "Ajustes → Acerca de → Opciones de privacidad"),
        "pt": ("Ajustes → Opções de privacidade", "Ajustes → Sobre → Opções de privacidade")}


def section(lang, body):
    t = P[lang]
    body = re.sub(r'(<p class="meta">[^:<]+: )[^<]+', lambda m: m.group(1) + DATE[lang], body, count=1)

    def para(block, text):
        return re.sub(r"(</h3>\s*<p>).*?(</p>)", lambda m: m.group(1) + text + m.group(2), block, count=1, flags=re.S)

    parts = re.split(r"(?=<h3>)", body)
    assert len(parts) == 11, (lang, len(parts))
    head, progress, ads, pgs, buy, stats, crash, more, kids, rights, contact = parts
    assert "Play Games" in pgs, lang
    head, n = re.subn(r"<p>(?!<).*?</p>", lambda m: "<p>" + t["intro"] + "</p>", head, count=1, flags=re.S)
    assert n == 1, lang
    # Gloplings'in "oyun arasi + odullu" cumlesi yerine yalniz maclar arasi
    ads, n = re.subn(r"(AdMob[.:]? ?[^<]*?</h3>\s*<p>[^.]*?AdMob[^:]*: )[^.]*(\.)", lambda m: m.group(1) + t["ads_b"] + m.group(2), ads, count=1, flags=re.S)
    assert n == 1, (lang, "reklam cumlesi")
    # oyundaki yol: Ayarlar > Hakkinda > Gizlilik secenekleri
    a, b = PATH[lang]
    assert a in ads, (lang, "ayar yolu")
    ads = ads.replace(a, b)
    return "".join([head, para(progress, t["progress"]), ads, para(pgs, t["pgs"]), buy, para(stats, t["stats"]), crash, more, kids, rights, contact])


out = src
for lang in ("en", "tr", "es", "pt"):
    a = out.index('<section id="%s"' % lang)
    b = out.index("</section>", a)
    out = out[:a] + section(lang, out[a:b]) + out[b:]
out = out.replace("--bg:#16213A; --card:#233358;", "--bg:#1C3A16; --card:#2F5A24;").replace("Gloplings", "Rallylings").replace("gloplings", "rallylings")
for bad in ("creature", "yaratık", "criatura", "power-up"):
    for m in re.finditer(bad, out):
        print("UYARI:", out[max(0, m.start() - 70):m.end() + 40].replace("\n", " "))

dst = os.path.join(G, "rallylings")
os.makedirs(dst, exist_ok=True)
io.open(os.path.join(dst, "privacy.html"), "w", encoding="utf-8", newline="\n").write(out)
print("ok", os.path.join(dst, "privacy.html"))
ios_privacy.apply("rallylings")
