# -*- coding: utf-8 -*-
"""Gloplings gizlilik sayfasini (gloplings/privacy.html) uretir. Kalip: okeylings/privacy.html (bolumler ve stil); Gloplings'e uyarlanir.
Koddan dogrulandi 19.12.2026: Analytics.kt olaylari game_start / game_over / tier_unlocked + reklam teshis (ad_event), Crashlytics, AdMob gecis reklami
(oyunlar arasinda), remove_ads (yalniz Android), yerel ilerleme (SharedPreferences). "Diger oyunlarim" listesi 19.12.2026 eklendi (more bolumu + olay cumlesi); Play Games 19.12.2026 EKLENDI (Saved Games, 2 tablo, 10 basarim; kod: PlayGamesHub.kt). Eski not: o bolum cikarildi,
eklenince bu dosyadaki metinler ve sayfa guncellenir.
Calistir: py -3 -X utf8 tools/gen_privacy_gloplings.py   Yururluk tarihi yayin gununde guncellenir."""
import io, os, re
import ios_privacy

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = io.open(os.path.join(G, "okeylings", "privacy.html"), encoding="utf-8").read()
src = ios_privacy.strip(src)
DATE = {"en": "19 December 2026", "tr": "19 Aralık 2026", "es": "19 de diciembre de 2026", "pt": "19 de dezembro de 2026"}

P = {
 "en": {
  "pgs": 'If you choose to sign in to Google Play Games (optional), the game saves your progress (best score, mission stars, daily streak, power-ups, creatures met) to Google\'s Play Games cloud so you can restore it and continue on another device. It can also send your best score and mission stars to leaderboards and unlock achievements, which other players can see under your Play Games name. This data is handled by Google under the <a href="https://policies.google.com/privacy">Google Privacy Policy</a>; you can delete it from your Google account (Play Games settings). If you do not sign in, nothing is sent.',
  "intro": 'Gloplings ("the game") is a physics puzzle: you drop small round creatures into a box and merge matching ones into bigger ones. It is made by Nesim Razon, an individual developer ("I", "me"). The game has no accounts and no online play with other people; I do not sell any data and I do not operate servers for the game.',
  "progress": 'Your best score, games played, the creatures you have met, your trophy progress, ads-removed status, your power-up counts, your daily-challenge best score and streak, and your settings (sound, vibration, fall speed, language) are stored on your phone only. If Android backup is turned on, Android may include your data in your device backup to your Google account. "Reset progress" in Settings erases the progress on the phone. Uninstalling the game or clearing its data deletes the data on your phone.',
  "ads_a": "an occasional ad between hands (never during a hand)", "ads_b": "an occasional ad between games (never during a game), and optional video ads that you choose to watch to get a second chance in a game or more power-ups",
  "stats": 'The game sends anonymous events to Google Analytics for Firebase: "game started" and "game finished" (the game mode, your score, the highest creature reached, how long it took and how many creatures you dropped) and "new creature met". It also records technical ad events (for example that an ad was shown or failed to load) to help fix ad problems. They are linked to a random installation ID, not to you, and the advertising ID is not collected for analytics. It also records when you tap one of my other games in the More games list of the game.',
 },
 "tr": {
  "pgs": 'Google Play Games\'e giriş yapmayı seçersen (isteğe bağlı) oyun ilerlemeni (en iyi skor, görev yıldızları, günlük seri, güçlendiriciler, tanıştığın yaratıklar) başka bir cihazda geri yükleyip devam edebilmen için Google\'ın Play Games bulutuna kaydeder. Ayrıca en iyi skorunu ve görev yıldızlarını liderlik tablolarına gönderebilir ve başarımların kilidini açabilir; bunları diğer oyuncular Play Games adınla görebilir. Bu veriyi Google, <a href="https://policies.google.com/privacy">Google Gizlilik Politikası</a> kapsamında yönetir; Google hesabından (Play Games ayarları) silebilirsin. Giriş yapmazsan hiçbir şey gönderilmez.',
  "intro": 'Gloplings ("oyun"), küçük yuvarlak yaratıkları bir kutuya bırakıp aynı olanları birleştirerek daha büyük yaratıklar elde ettiğin bir fizik bulmacasıdır. Bağımsız geliştirici Nesim Razon ("ben") tarafından yapılmıştır. Oyunda hesap ve başka insanlarla çevrimiçi oyun yoktur; hiçbir veriyi satmam ve oyun için sunucu işletmem.',
  "progress": 'En iyi skorun, oynadığın oyun sayısı, tanıştığın yaratıklar, kupa ilerlemen, reklamların kaldırılmış olup olmadığı, güçlendirici adetlerin, günlük meydan okumadaki en iyi skorun ve serin ve ayarların (ses, titreşim, düşüş hızı, dil) yalnızca telefonunda saklanır. Android yedekleme açıksa Android verilerini Google hesabına cihaz yedeğinin içine alabilir. Ayarlar\'daki "İlerlemeyi sıfırla" ilerlemeni telefonda siler. Oyunu kaldırmak veya verilerini temizlemek telefondaki verileri siler.',
  "ads_a": "eller arasında ara sıra bir reklam (el sırasında asla)", "ads_b": "oyunlar arasında ara sıra bir reklam (oyun sırasında asla) ve oyunda ikinci bir şans ya da daha fazla güçlendirici için izlemeyi sen seçersen isteğe bağlı video reklamlar",
  "stats": 'Oyun Google Analytics for Firebase\'e anonim olaylar gönderir: "oyun başladı" ve "oyun bitti" (oyun modu, skorun, ulaştığın en yüksek yaratık, ne kadar sürdüğü ve kaç yaratık bıraktığın) ile "yeni yaratıkla tanışıldı". Ayrıca reklam sorunlarını çözmeye yardım eden teknik reklam olaylarını (örneğin bir reklamın gösterildiğini ya da yüklenemediğini) kaydeder. Bunlar sana değil, rastgele bir kurulum kimliğine bağlıdır ve reklam kimliği analiz için toplanmaz. Oyundaki Diğer oyunlarım listesinden başka bir oyuna dokunduğunda bunu da kaydeder.',
 },
 "es": {
  "pgs": 'Si decides iniciar sesión en Google Play Games (opcional), el juego guarda tu progreso (mejor puntuación, estrellas de misiones, racha diaria, potenciadores, criaturas conocidas) en la nube de Play Games de Google para que puedas restaurarlo y continuar en otro dispositivo. También puede enviar tu mejor puntuación y tus estrellas de misiones a las clasificaciones y desbloquear logros, que otros jugadores pueden ver con tu nombre de Play Games. Google gestiona estos datos según la <a href="https://policies.google.com/privacy">Política de Privacidad de Google</a>; puedes eliminarlos desde tu cuenta de Google (ajustes de Play Games). Si no inicias sesión, no se envía nada.',
  "intro": 'Gloplings («el juego») es un rompecabezas de física: sueltas pequeñas criaturas redondas en una caja y unes las iguales para obtener otras más grandes. Lo ha creado Nesim Razon, desarrollador independiente. El juego no tiene cuentas ni juego en línea con otras personas; no vendo ningún dato y no gestiono servidores para el juego.',
  "progress": 'Tu mejor puntuación, las partidas jugadas, las criaturas que has conocido, tu progreso en los trofeos, si has quitado los anuncios, tus potenciadores, tu mejor puntuación y tu racha del reto diario y tus ajustes (sonido, vibración, velocidad de caída, idioma) se guardan solo en tu teléfono. Si la copia de seguridad de Android está activada, Android puede incluir tus datos en la copia de tu dispositivo en tu cuenta de Google. «Reiniciar progreso» en Ajustes borra el progreso del teléfono. Desinstalar el juego o borrar sus datos elimina los datos del teléfono.',
  "ads_a": "un anuncio ocasional entre manos (nunca durante una mano)", "ads_b": "un anuncio ocasional entre partidas (nunca durante una partida) y anuncios en vídeo opcionales que decides ver para tener una segunda oportunidad en una partida o más potenciadores",
  "stats": 'El juego envía eventos anónimos a Google Analytics para Firebase: «partida empezada» y «partida terminada» (el modo de juego, tu puntuación, la criatura más alta alcanzada, cuánto duró y cuántas criaturas soltaste) y «nueva criatura conocida». También registra eventos técnicos de anuncios (por ejemplo, que un anuncio se mostró o no se pudo cargar) para ayudar a resolver problemas con los anuncios. Están vinculados a un ID de instalación aleatorio, no a ti, y el ID de publicidad no se recopila para analítica. También registra cuando tocas uno de mis otros juegos en la lista Más juegos del juego.',
 },
 "pt": {
  "pgs": 'Se você optar por entrar no Google Play Games (opcional), o jogo salva seu progresso (melhor pontuação, estrelas das missões, sequência diária, power-ups, criaturas conhecidas) na nuvem do Play Games do Google para você restaurá-lo e continuar em outro dispositivo. Ele também pode enviar sua melhor pontuação e suas estrelas das missões para os placares e desbloquear conquistas, que outros jogadores podem ver com seu nome do Play Games. Esses dados são tratados pelo Google conforme a <a href="https://policies.google.com/privacy">Política de Privacidade do Google</a>; você pode excluí-los da sua conta Google (configurações do Play Games). Se você não entrar, nada é enviado.',
  "intro": 'Gloplings ("o jogo") é um quebra-cabeça de física: você solta pequenas criaturas redondas em uma caixa e junta as iguais para formar criaturas maiores. Foi criado por Nesim Razon, desenvolvedor independente. O jogo não tem contas nem partidas online com outras pessoas; eu não vendo nenhum dado e não opero servidores para o jogo.',
  "progress": 'Sua melhor pontuação, as partidas jogadas, as criaturas que você conheceu, seu progresso nos troféus, se os anúncios foram removidos, seus power-ups, sua melhor pontuação e sequência do desafio diário e suas configurações (som, vibração, velocidade de queda, idioma) ficam somente no seu celular. Se o backup do Android estiver ativado, o Android pode incluir seus dados no backup do dispositivo na sua conta Google. "Reiniciar progresso" em Ajustes apaga o progresso no celular. Desinstalar o jogo ou limpar seus dados apaga os dados do celular.',
  "ads_a": "um anúncio ocasional entre as mãos (nunca durante uma mão)", "ads_b": "um anúncio ocasional entre as partidas (nunca durante uma partida) e anúncios em vídeo opcionais que você escolhe assistir para ter uma segunda chance em uma partida ou mais power-ups",
  "stats": 'O jogo envia eventos anônimos ao Google Analytics para Firebase: "partida iniciada" e "partida terminada" (o modo de jogo, sua pontuação, a criatura mais alta alcançada, quanto tempo levou e quantas criaturas você soltou) e "nova criatura conhecida". Também registra eventos técnicos de anúncios (por exemplo, que um anúncio foi exibido ou falhou ao carregar) para ajudar a resolver problemas com anúncios. Eles são vinculados a um ID de instalação aleatório, não a você, e o ID de publicidade não é coletado para análise. Também registra quando você toca em um dos meus outros jogos na lista Mais jogos do jogo.',
 },
}


def section(lang, body):
    t = P[lang]
    body = re.sub(r'(<p class="meta">[^:<]+: )[^<]+', lambda m: m.group(1) + DATE[lang], body, count=1)
    def para(block, text):
        return re.sub(r"(</h3>\s*<p>).*?(</p>)", lambda m: m.group(1) + text + m.group(2), block, count=1, flags=re.S)

    parts = re.split(r"(?=<h3>)", body)
    assert len(parts) == 11, (lang, len(parts))
    head, progress, ads, pgs, buy, stats, crash, more, kids, rights, contact = parts
    assert "Play Games" in pgs, lang
    pgs = para(pgs, t["pgs"])

    head, n = re.subn(r"<p>(?!<).*?</p>", lambda m: "<p>" + t["intro"] + "</p>", head, count=1, flags=re.S)
    assert n == 1, lang
    assert t["ads_a"] in ads, (lang, "reklam cumlesi bulunamadi")
    ads = ads.replace(t["ads_a"], t["ads_b"])
    return "".join([head, para(progress, t["progress"]), ads, pgs, buy, para(stats, t["stats"]), crash, more, kids, rights, contact])


out = src.replace("--bg:#13241B; --card:#1F3A2B; --text:#F6EEDC; --dim:#D8CDB4; --accent:#E6B65C; --link:#F2CC78;",
                  "--bg:#16213A; --card:#233358; --text:#F4F6FF; --dim:#C9D2EE; --accent:#FF9A8C; --link:#8FD3FF;")
for lang in ("en", "tr", "es", "pt"):
    a = out.index('<section id="%s"' % lang)
    b = out.index("</section>", a)
    out = out[:a] + section(lang, out[a:b]) + out[b:]
out = out.replace("Okeylings", "Gloplings")
for bad in ("Okey", "okey", "tile", "taş", "ficha", "peça"):
    for m in re.finditer(bad, out):
        print("UYARI: kalan ifade:", out[max(0, m.start() - 60):m.end() + 60].replace("\n", " "))

dst = os.path.join(G, "gloplings")
os.makedirs(dst, exist_ok=True)
io.open(os.path.join(dst, "privacy.html"), "w", encoding="utf-8", newline="\n").write(out)
print("ok", os.path.join(dst, "privacy.html"))
ios_privacy.apply("gloplings")
