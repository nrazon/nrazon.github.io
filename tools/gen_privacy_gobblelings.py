# -*- coding: utf-8 -*-
"""Gobblelings gizlilik sayfasi (gobblelings/privacy.html). Kalip: gloplings/privacy.html. Koddan: Analytics.kt match_start / match_end /
cross_promo_click + ad_event, Crashlytics, AdMob gecis + odullu (buyuk baslama), yerel ilerleme, Play Games (kapali; acilinca bulut + tablolar).
Calistir: py -3 -X utf8 tools/gen_privacy_gobblelings.py"""
import io, os, re
import ios_privacy

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = io.open(os.path.join(G, "gloplings", "privacy.html"), encoding="utf-8").read()
src = ios_privacy.strip(src)
DATE = {"en": "30 December 2026", "tr": "30 Aralık 2026", "es": "30 de diciembre de 2026", "pt": "30 de dezembro de 2026"}

P = {
 "en": {
  "intro": 'Gobblelings ("the game") is a game where you steer a hungry creature around a toy town and compete with computer opponents. It is made by Nesim Razon, an individual developer ("I", "me"). The game has no accounts of its own and no online play with other people; I do not sell any data and I do not operate servers for the game.',
  "progress": 'Your best score, rounds won and lost and your settings (sound, music, vibration, language) are stored on your phone. If Android backup is turned on, Android may include your data in your device backup to your Google account. "Reset progress" in Settings erases the progress on the phone. Uninstalling the game or clearing its data deletes the data on your phone.',
  "pgs": 'If you choose to sign in to Google Play Games (optional, when available in your version), the game saves your progress (best score, rounds won and lost) to Google\'s Play Games cloud so you can continue on another device. It can also send your best score and total wins to leaderboards and unlock achievements, which other players can see under your Play Games name. This data is handled by Google under the <a href="https://policies.google.com/privacy">Google Privacy Policy</a>; you can delete it from your Google account. If you do not sign in, nothing is sent.',
  "ads_b": 'an occasional ad between rounds (never during a round), and optional video ads that you choose to watch to start the next round bigger',
  "stats": 'The game sends anonymous events to Google Analytics for Firebase: "tutorial finished", "round started" and "round ended" (the game mode, map, whether you won, lost or left, your place, the score and how long it took). It also records technical ad events (for example that an ad was shown or failed to load) to help fix ad problems. They are linked to a random installation ID, not to you, and the advertising ID is not collected for analytics. It also records when you tap one of my other games in the More games list of the game.',
 },
 "tr": {
  "intro": 'Gobblelings ("oyun"), aç bir yaratığı oyuncak bir şehirde gezdirip bilgisayar rakiplerle yarıştığın bir oyundur. Bağımsız geliştirici Nesim Razon ("ben") tarafından yapılmıştır. Oyunun kendi hesap sistemi ve başka insanlarla çevrimiçi oyun yoktur; hiçbir veriyi satmam ve oyun için sunucu işletmem.',
  "progress": 'En iyi puanın, kazandığın ve kaybettiğin turlar ile ayarların (ses, müzik, titreşim, dil) telefonunda saklanır. Android yedekleme açıksa Android verilerini Google hesabına cihaz yedeğinin içine alabilir. Ayarlar\'daki "İlerlemeyi sıfırla" ilerlemeni telefonda siler. Oyunu kaldırmak veya verilerini temizlemek telefondaki verileri siler.',
  "pgs": 'Google Play Games\'e giriş yapmayı seçersen (isteğe bağlı, sürümünde sunuluyorsa) oyun ilerlemeni (en iyi puan, kazanılan ve kaybedilen turlar) başka bir cihazda devam edebilmen için Google\'ın Play Games bulutuna kaydeder. Ayrıca en iyi puanını ve toplam galibiyetini liderlik tablolarına gönderebilir ve başarımların kilidini açabilir; bunları diğer oyuncular Play Games adınla görebilir. Bu veriyi Google, <a href="https://policies.google.com/privacy">Google Gizlilik Politikası</a> kapsamında yönetir; Google hesabından silebilirsin. Giriş yapmazsan hiçbir şey gönderilmez.',
  "ads_b": 'turlar arasında ara sıra bir reklam (tur sırasında asla) ve sonraki tura daha büyük başlamak için izlemeyi sen seçersen isteğe bağlı video reklamlar',
  "stats": 'Oyun Google Analytics for Firebase\'e anonim olaylar gönderir: "öğretici tamamlandı", "tur başladı" ve "tur bitti" (oyun modu, harita, kazanıp kaybettiğin ya da yarıda bıraktığın, sıralaman, puan ve ne kadar sürdüğü). Ayrıca reklam sorunlarını çözmeye yardım eden teknik reklam olaylarını kaydeder. Bunlar sana değil, rastgele bir kurulum kimliğine bağlıdır ve reklam kimliği analiz için toplanmaz. Oyundaki Diğer oyunlar listesinden başka bir oyuna dokunduğunda bunu da kaydeder.',
 },
 "es": {
  "intro": 'Gobblelings («el juego») es un juego en el que guías a una criatura hambrienta por una ciudad de juguete y compites contra rivales controlados por el ordenador. Lo ha creado Nesim Razon, desarrollador independiente. El juego no tiene cuentas propias ni juego en línea con otras personas; no vendo ningún dato y no gestiono servidores para el juego.',
  "progress": 'Tu mejor puntuación, las partidas ganadas y perdidas y tus ajustes (sonido, música, vibración, idioma) se guardan en tu teléfono. Si la copia de seguridad de Android está activada, Android puede incluir tus datos en la copia de tu dispositivo en tu cuenta de Google. «Borrar progreso» en Ajustes elimina el progreso del teléfono. Desinstalar el juego o borrar sus datos elimina los datos del teléfono.',
  "pgs": 'Si decides iniciar sesión en Google Play Games (opcional, si tu versión lo ofrece), el juego guarda tu progreso (mejor puntuación, partidas ganadas y perdidas) en la nube de Play Games de Google para que puedas continuar en otro dispositivo. También puede enviar tu mejor puntuación y tu total de victorias a las clasificaciones y desbloquear logros, que otros jugadores pueden ver con tu nombre de Play Games. Google gestiona estos datos según la <a href="https://policies.google.com/privacy">Política de Privacidad de Google</a>; puedes eliminarlos desde tu cuenta de Google. Si no inicias sesión, no se envía nada.',
  "ads_b": 'un anuncio ocasional entre partidas (nunca durante una partida) y anuncios en vídeo opcionales que decides ver para empezar la siguiente partida más grande',
  "stats": 'El juego envía eventos anónimos a Google Analytics para Firebase: «tutorial completado», «partida empezada» y «partida terminada» (el modo de juego, el mapa, si ganaste, perdiste o saliste, tu puesto, la puntuación y cuánto duró). También registra eventos técnicos de anuncios para ayudar a resolver problemas con los anuncios. Están vinculados a un ID de instalación aleatorio, no a ti, y el ID de publicidad no se recopila para analítica. También registra cuando tocas uno de mis otros juegos en la lista Más juegos del juego.',
 },
 "pt": {
  "intro": 'Gobblelings ("o jogo") é um jogo em que você guia uma criatura faminta por uma cidade de brinquedo e disputa com adversários controlados pelo computador. Foi criado por Nesim Razon, desenvolvedor independente. O jogo não tem contas próprias nem partidas online com outras pessoas; eu não vendo nenhum dado e não opero servidores para o jogo.',
  "progress": 'Sua melhor pontuação, as partidas vencidas e perdidas e suas configurações (som, música, vibração, idioma) ficam no seu celular. Se o backup do Android estiver ativado, o Android pode incluir seus dados no backup do dispositivo na sua conta Google. "Apagar progresso" em Ajustes apaga o progresso no celular. Desinstalar o jogo ou limpar seus dados apaga os dados do celular.',
  "pgs": 'Se você optar por entrar no Google Play Games (opcional, quando disponível na sua versão), o jogo salva seu progresso (melhor pontuação, partidas vencidas e perdidas) na nuvem do Play Games do Google para você continuar em outro dispositivo. Ele também pode enviar sua melhor pontuação e seu total de vitórias para os placares e desbloquear conquistas, que outros jogadores podem ver com seu nome do Play Games. Esses dados são tratados pelo Google conforme a <a href="https://policies.google.com/privacy">Política de Privacidade do Google</a>; você pode excluí-los da sua conta Google. Se você não entrar, nada é enviado.',
  "ads_b": 'um anúncio ocasional entre as partidas (nunca durante uma partida) e anúncios em vídeo opcionais que você escolhe assistir para começar a próxima partida maior',
  "stats": 'O jogo envia eventos anônimos ao Google Analytics para Firebase: "tutorial concluído", "partida iniciada" e "partida terminada" (o modo de jogo, o mapa, se você venceu, perdeu ou saiu, sua colocação, a pontuação e quanto tempo levou). Também registra eventos técnicos de anúncios para ajudar a resolver problemas com anúncios. Eles são vinculados a um ID de instalação aleatório, não a você, e o ID de publicidade não é coletado para análise. Também registra quando você toca em um dos meus outros jogos na lista Mais jogos do jogo.',
 },
}


PATH = {"en": ("Settings → Privacy options", "Settings → Ad choices"),
        "tr": ("Ayarlar → Gizlilik seçenekleri", "Ayarlar → Reklam tercihleri"),
        "es": ("Ajustes → Opciones de privacidad", "Ajustes → Opciones de anuncios"),
        "pt": ("Ajustes → Opções de privacidade", "Ajustes → Opções de anúncios")}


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
out = out.replace("--bg:#16213A; --card:#233358;", "--bg:#10304A; --card:#1B4766;").replace("Gloplings", "Gobblelings").replace("gloplings", "gobblelings")
for bad in ("creature", "yaratık", "criatura", "power-up"):
    for m in re.finditer(bad, out):
        print("UYARI:", out[max(0, m.start() - 70):m.end() + 40].replace("\n", " "))

dst = os.path.join(G, "gobblelings")
os.makedirs(dst, exist_ok=True)
io.open(os.path.join(dst, "privacy.html"), "w", encoding="utf-8", newline="\n").write(out)
print("ok", os.path.join(dst, "privacy.html"))
ios_privacy.apply("gobblelings")
