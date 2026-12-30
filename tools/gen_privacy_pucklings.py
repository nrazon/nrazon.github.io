# -*- coding: utf-8 -*-
"""Pucklings gizlilik sayfasini (pucklings/privacy.html) uretir. Kalip: gloplings/privacy.html (stil, reklam/cokme/diger oyunlar/haklar bolumleri).
Koddan dogrulandi 22.12.2026: Analytics.kt olaylari match_start / match_end / tutorial_complete / outfit_unlock / cross_promo_click + ad_event,
Crashlytics, AdMob gecis reklami (maclar arasinda), yerel ilerleme (SharedPreferences), Diger oyunlar listesi.
Play Games (23.12.2026): bulut kaydi, iki liderlik tablosu, basarimlar.
Odullu reklam (dunun gunluk maci, erken parca) ve reklamsiz satin alma (Play Billing, yalniz Android) 23.12.2026.
Calistir: py -3 -X utf8 tools/gen_privacy_pucklings.py   Yururluk tarihi yayin gununde guncellenir."""
import io, os, re
import ios_privacy

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = io.open(os.path.join(G, "gloplings", "privacy.html"), encoding="utf-8").read()
src = ios_privacy.strip(src)
DATE = {"en": "23 December 2026", "tr": "23 Aralık 2026", "es": "23 de diciembre de 2026", "pt": "23 de dezembro de 2026"}

P = {
 "en": {
  "intro": 'Pucklings ("the game") is an air hockey game you play against computer opponents. It is made by Nesim Razon, an individual developer ("I", "me"). The game has no accounts of its own and no online play with other people; I do not sell any data and I do not operate servers for the game.',
  "progress": 'Your tournament stars, matches won and lost, daily-match streak, unlocked and chosen outfits and pucks, and your settings (sound, music, vibration, language) are stored on your phone. If Android backup is turned on, Android may include your data in your device backup to your Google account. "Reset" in Settings erases the progress on the phone. Uninstalling the game or clearing its data deletes the data on your phone.',
  "pgs": 'If you choose to sign in to Google Play Games (optional), the game saves your progress (tournament stars, matches won, daily-match streak, unlocked and chosen outfits and pucks) to Google\'s Play Games cloud so you can restore it and continue on another device. It can also send your total wins and best daily streak to leaderboards and unlock achievements, which other players can see under your Play Games name. This data is handled by Google under the <a href="https://policies.google.com/privacy">Google Privacy Policy</a>; you can delete it from your Google account (Play Games settings). If you do not sign in, nothing is sent.',
  "ads_b": "an occasional ad between matches (never during a match), and optional video ads that you choose to watch to play a missed daily match or to open an outfit or puck early",
  "stats": 'The game sends anonymous events to Google Analytics for Firebase: "match started" and "match ended" (the game mode, table, opponent, whether you won, lost or left, the score and how long it took), "tutorial completed" and "new outfit unlocked". It also records technical ad events (for example that an ad was shown or failed to load) to help fix ad problems. They are linked to a random installation ID, not to you, and the advertising ID is not collected for analytics. It also records when you tap one of my other games in the More games list of the game.',
 },
 "tr": {
  "intro": 'Pucklings ("oyun"), bilgisayar rakiplere karşı oynadığın bir hava hokeyi oyunudur. Bağımsız geliştirici Nesim Razon ("ben") tarafından yapılmıştır. Oyunun kendi hesap sistemi ve başka insanlarla çevrimiçi oyun yoktur; hiçbir veriyi satmam ve oyun için sunucu işletmem.',
  "progress": 'Turnuva yıldızların, kazandığın ve kaybettiğin maçlar, günlük maç serin, açtığın ve seçtiğin kostümler ve paklar ile ayarların (ses, müzik, titreşim, dil) telefonunda saklanır. Android yedekleme açıksa Android verilerini Google hesabına cihaz yedeğinin içine alabilir. Ayarlar\'daki "Sıfırla" ilerlemeni telefonda siler. Oyunu kaldırmak veya verilerini temizlemek telefondaki verileri siler.',
  "pgs": 'Google Play Games\'e giriş yapmayı seçersen (isteğe bağlı) oyun ilerlemeni (turnuva yıldızları, kazanılan maçlar, günlük maç serisi, açılan ve seçilen kostümler ve paklar) başka bir cihazda geri yükleyip devam edebilmen için Google\'ın Play Games bulutuna kaydeder. Ayrıca toplam galibiyetini ve en uzun günlük serini liderlik tablolarına gönderebilir ve başarımların kilidini açabilir; bunları diğer oyuncular Play Games adınla görebilir. Bu veriyi Google, <a href="https://policies.google.com/privacy">Google Gizlilik Politikası</a> kapsamında yönetir; Google hesabından (Play Games ayarları) silebilirsin. Giriş yapmazsan hiçbir şey gönderilmez.',
  "ads_b": "maçlar arasında ara sıra bir reklam (maç sırasında asla) ve kaçırdığın günlük maçı oynamak ya da bir kostümü veya pakı erken açmak için izlemeyi sen seçersen isteğe bağlı video reklamlar",
  "stats": 'Oyun Google Analytics for Firebase\'e anonim olaylar gönderir: "maç başladı" ve "maç bitti" (oyun modu, masa, rakip, kazanıp kaybettiğin ya da yarıda bıraktığın, skor ve ne kadar sürdüğü), "öğretici tamamlandı" ve "yeni kostüm açıldı". Ayrıca reklam sorunlarını çözmeye yardım eden teknik reklam olaylarını (örneğin bir reklamın gösterildiğini ya da yüklenemediğini) kaydeder. Bunlar sana değil, rastgele bir kurulum kimliğine bağlıdır ve reklam kimliği analiz için toplanmaz. Oyundaki Diğer oyunlar listesinden başka bir oyuna dokunduğunda bunu da kaydeder.',
 },
 "es": {
  "intro": 'Pucklings («el juego») es un juego de hockey de aire contra rivales controlados por el ordenador. Lo ha creado Nesim Razon, desarrollador independiente. El juego no tiene cuentas propias ni juego en línea con otras personas; no vendo ningún dato y no gestiono servidores para el juego.',
  "progress": 'Tus estrellas del torneo, los partidos ganados y perdidos, tu racha del partido diario, los trajes y discos desbloqueados y elegidos y tus ajustes (sonido, música, vibración, idioma) se guardan en tu teléfono. Si la copia de seguridad de Android está activada, Android puede incluir tus datos en la copia de tu dispositivo en tu cuenta de Google. «Borrar» en Ajustes elimina el progreso del teléfono. Desinstalar el juego o borrar sus datos elimina los datos del teléfono.',
  "pgs": 'Si decides iniciar sesión en Google Play Games (opcional), el juego guarda tu progreso (estrellas del torneo, partidos ganados, racha del partido diario, trajes y discos desbloqueados y elegidos) en la nube de Play Games de Google para que puedas restaurarlo y continuar en otro dispositivo. También puede enviar tu total de victorias y tu mejor racha diaria a las clasificaciones y desbloquear logros, que otros jugadores pueden ver con tu nombre de Play Games. Google gestiona estos datos según la <a href="https://policies.google.com/privacy">Política de Privacidad de Google</a>; puedes eliminarlos desde tu cuenta de Google (ajustes de Play Games). Si no inicias sesión, no se envía nada.',
  "ads_b": "un anuncio ocasional entre partidos (nunca durante un partido) y anuncios en vídeo opcionales que decides ver para jugar un partido diario que te saltaste o para abrir antes un traje o un disco",
  "stats": 'El juego envía eventos anónimos a Google Analytics para Firebase: «partido empezado» y «partido terminado» (el modo de juego, la mesa, el rival, si ganaste, perdiste o saliste, el marcador y cuánto duró), «tutorial completado» y «nuevo traje desbloqueado». También registra eventos técnicos de anuncios (por ejemplo, que un anuncio se mostró o no se pudo cargar) para ayudar a resolver problemas con los anuncios. Están vinculados a un ID de instalación aleatorio, no a ti, y el ID de publicidad no se recopila para analítica. También registra cuando tocas uno de mis otros juegos en la lista Más juegos del juego.',
 },
 "pt": {
  "intro": 'Pucklings ("o jogo") é um jogo de hóquei de mesa contra adversários controlados pelo computador. Foi criado por Nesim Razon, desenvolvedor independente. O jogo não tem contas próprias nem partidas online com outras pessoas; eu não vendo nenhum dado e não opero servidores para o jogo.',
  "progress": 'Suas estrelas do torneio, as partidas vencidas e perdidas, sua sequência da partida diária, os trajes e discos desbloqueados e escolhidos e suas configurações (som, música, vibração, idioma) ficam no seu celular. Se o backup do Android estiver ativado, o Android pode incluir seus dados no backup do dispositivo na sua conta Google. "Apagar" em Ajustes apaga o progresso no celular. Desinstalar o jogo ou limpar seus dados apaga os dados do celular.',
  "pgs": 'Se você optar por entrar no Google Play Games (opcional), o jogo salva seu progresso (estrelas do torneio, partidas vencidas, sequência da partida diária, trajes e discos desbloqueados e escolhidos) na nuvem do Play Games do Google para você restaurá-lo e continuar em outro dispositivo. Ele também pode enviar seu total de vitórias e sua melhor sequência diária para os placares e desbloquear conquistas, que outros jogadores podem ver com seu nome do Play Games. Esses dados são tratados pelo Google conforme a <a href="https://policies.google.com/privacy">Política de Privacidade do Google</a>; você pode excluí-los da sua conta Google (configurações do Play Games). Se você não entrar, nada é enviado.',
  "ads_b": "um anúncio ocasional entre as partidas (nunca durante uma partida) e anúncios em vídeo opcionais que você escolhe assistir para jogar uma partida diária perdida ou para abrir antes um traje ou um disco",
  "stats": 'O jogo envia eventos anônimos ao Google Analytics para Firebase: "partida iniciada" e "partida terminada" (o modo de jogo, a mesa, o adversário, se você venceu, perdeu ou saiu, o placar e quanto tempo levou), "tutorial concluído" e "novo traje desbloqueado". Também registra eventos técnicos de anúncios (por exemplo, que um anúncio foi exibido ou falhou ao carregar) para ajudar a resolver problemas com anúncios. Eles são vinculados a um ID de instalação aleatório, não a você, e o ID de publicidade não é coletado para análise. Também registra quando você toca em um dos meus outros jogos na lista Mais jogos do jogo.',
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
out = out.replace("--bg:#16213A; --card:#233358;", "--bg:#10304A; --card:#1B4766;").replace("Gloplings", "Pucklings").replace("gloplings", "pucklings")
for bad in ("creature", "yaratık", "criatura", "power-up"):
    for m in re.finditer(bad, out):
        print("UYARI:", out[max(0, m.start() - 70):m.end() + 40].replace("\n", " "))

dst = os.path.join(G, "pucklings")
os.makedirs(dst, exist_ok=True)
io.open(os.path.join(dst, "privacy.html"), "w", encoding="utf-8", newline="\n").write(out)
print("ok", os.path.join(dst, "privacy.html"))
ios_privacy.apply("pucklings")
