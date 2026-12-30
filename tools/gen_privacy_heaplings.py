# -*- coding: utf-8 -*-
"""Heaplings gizlilik sayfasini (heaplings/privacy.html) uretir. Kalip: gloplings/privacy.html.
Koddan dogrulandi 24.12.2026: Analytics olaylari level_end / reward_ad / ad_event / cross_promo_click, Crashlytics,
AdMob gecis (bolumler arasi) + odullu (guclendirici, devam), yerel ilerleme, game/Save.kt bulut kaydi, Awards.kt tablolari.
Calistir: py -3 -X utf8 tools/gen_privacy_heaplings.py"""
import io, os, re

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = io.open(os.path.join(G, "gloplings", "privacy.html"), encoding="utf-8").read()
import ios_privacy
src = ios_privacy.strip(src)
DATE = {"en": "24 December 2026", "tr": "24 Aralık 2026", "es": "24 de diciembre de 2026", "pt": "24 de dezembro de 2026"}

P = {
 "en": {
  "pgs": 'If you choose to sign in to Google Play Games (optional), the game saves your progress (levels and stars, best Endless score, Daily streak and score, booster counts) to Google\'s Play Games cloud so you can restore it and continue on another device. It can also send your total stars, best Endless score and Daily score to leaderboards and unlock achievements, which other players can see under your Play Games name. This data is handled by Google under the <a href="https://policies.google.com/privacy">Google Privacy Policy</a>; you can delete it from your Google account (Play Games settings). If you do not sign in, the game sends nothing to Play Games.',
  "intro": 'Heaplings ("the game") is a puzzle: you place stacks of hexagon tiles on a table, matching colours flow together and groups of ten clear. It is made by Nesim Razon, an individual developer ("I", "me"). The game has no accounts and no online play with other people; I do not sell any data and I do not operate servers for the game.',
  "progress": 'Your level progress and stars, the Daily streak and score, unfinished games, your best Endless score, your booster counts and your settings (sound, music, vibration, language) are stored on your phone only. If Android backup is turned on, Android may include your data in your device backup to your Google account. "Reset" in Settings erases the progress on the phone. Uninstalling the game or clearing its data deletes the data on your phone.',
  "ads_b": 'an occasional ad between levels (never while you are playing a level), and optional video ads that you choose to watch to get a booster or to continue when the table is full',
  "stats": 'The game sends anonymous events to Google Analytics for Firebase: "level finished" (the level or game mode, whether you won and whether you continued after a video ad) and the offer and result of optional video ads. It also records technical ad events (for example that an ad was shown or failed to load) to help fix ad problems. They are linked to a random installation ID, not to you, and the advertising ID is not collected for analytics. It also records when you tap one of my other games in the More games list of the game.',
 },
 "tr": {
  "pgs": 'Google Play Games\'e giriş yapmayı seçersen (isteğe bağlı) oyun ilerlemeni (bölümler ve yıldızlar, en iyi Sonsuz skorun, Günlük serin ve skorun, güçlendirici adetlerin) başka bir cihazda geri yükleyip devam edebilmen için Google\'ın Play Games bulutuna kaydeder. Ayrıca toplam yıldızını, en iyi Sonsuz skorunu ve Günlük skorunu liderlik tablolarına gönderebilir ve başarımların kilidini açabilir; bunları diğer oyuncular Play Games adınla görebilir. Bu veriyi Google, <a href="https://policies.google.com/privacy">Google Gizlilik Politikası</a> kapsamında yönetir; Google hesabından (Play Games ayarları) silebilirsin. Giriş yapmazsan oyun Play Games\'e hiçbir şey göndermez.',
  "intro": 'Heaplings ("oyun") bir bulmacadır: altıgen karo yığınlarını masaya koyarsın, aynı renkler bir araya akar ve onluk gruplar temizlenir. Bağımsız geliştirici Nesim Razon ("ben") tarafından yapılmıştır. Oyunda hesap ve başka insanlarla çevrimiçi oyun yoktur; hiçbir veriyi satmam ve oyun için sunucu işletmem.',
  "progress": 'Bölüm ilerlemen ve yıldızların, Günlük serin ve skorun, yarım kalan oyunların, en iyi Sonsuz skorun, güçlendirici adetlerin ve ayarların (ses, müzik, titreşim, dil) yalnızca telefonunda saklanır. Android yedekleme açıksa Android verilerini Google hesabına cihaz yedeğinin içine alabilir. Ayarlar\'daki "Sıfırla" ilerlemeni telefonda siler. Oyunu kaldırmak veya verilerini temizlemek telefondaki verileri siler.',
  "ads_b": 'bölümler arasında ara sıra bir reklam (bölüm oynanırken asla) ve bir güçlendirici almak ya da masa dolduğunda devam etmek için izlemeyi sen seçersen isteğe bağlı video reklamlar',
  "stats": 'Oyun Google Analytics for Firebase\'e anonim olaylar gönderir: "bölüm bitti" (bölüm ya da oyun modu, kazanıp kazanmadığın ve video reklamdan sonra devam edip etmediğin) ile isteğe bağlı video reklam teklifinin sonucu. Ayrıca reklam sorunlarını çözmeye yardım eden teknik reklam olaylarını (örneğin bir reklamın gösterildiğini ya da yüklenemediğini) kaydeder. Bunlar sana değil, rastgele bir kurulum kimliğine bağlıdır ve reklam kimliği analiz için toplanmaz. Oyundaki Diğer oyunlar listesinden başka bir oyuna dokunduğunda bunu da kaydeder.',
 },
 "es": {
  "pgs": 'Si decides iniciar sesión en Google Play Games (opcional), el juego guarda tu progreso (niveles y estrellas, mejor puntuación Infinita, racha y puntuación Diaria, potenciadores) en la nube de Play Games de Google para que puedas restaurarlo y continuar en otro dispositivo. También puede enviar tu total de estrellas, tu mejor puntuación Infinita y tu puntuación Diaria a las clasificaciones y desbloquear logros, que otros jugadores pueden ver con tu nombre de Play Games. Google gestiona estos datos según la <a href="https://policies.google.com/privacy">Política de Privacidad de Google</a>; puedes eliminarlos desde tu cuenta de Google (ajustes de Play Games). Si no inicias sesión, el juego no envía nada a Play Games.',
  "intro": 'Heaplings («el juego») es un rompecabezas: colocas pilas de fichas hexagonales en una mesa, los colores iguales se juntan y los grupos de diez desaparecen. Lo ha creado Nesim Razon, desarrollador independiente. El juego no tiene cuentas ni juego en línea con otras personas; no vendo ningún dato y no gestiono servidores para el juego.',
  "progress": 'Tus niveles y estrellas, la racha y la puntuación del modo Diario, las partidas sin terminar, tu mejor puntuación Infinita, tus potenciadores y tus ajustes (sonido, música, vibración, idioma) se guardan solo en tu teléfono. Si la copia de seguridad de Android está activada, Android puede incluir tus datos en la copia de tu dispositivo en tu cuenta de Google. «Reiniciar» en Ajustes elimina el progreso del teléfono. Desinstalar el juego o borrar sus datos elimina los datos del teléfono.',
  "ads_b": 'un anuncio ocasional entre niveles (nunca mientras juegas un nivel) y anuncios de vídeo opcionales que decides ver para conseguir un potenciador o para continuar cuando la mesa está llena',
  "stats": 'El juego envía eventos anónimos a Google Analytics para Firebase: «nivel terminado» (el nivel o el modo de juego, si ganaste y si continuaste tras un anuncio de vídeo) y la oferta y el resultado de los anuncios de vídeo opcionales. También registra eventos técnicos de anuncios (por ejemplo, que un anuncio se mostró o no se pudo cargar) para ayudar a resolver problemas con los anuncios. Están vinculados a un ID de instalación aleatorio, no a ti, y el ID de publicidad no se recopila para analítica. También registra cuando tocas uno de mis otros juegos en la lista Más juegos del juego.',
 },
 "pt": {
  "pgs": 'Se você optar por entrar no Google Play Games (opcional), o jogo salva seu progresso (fases e estrelas, melhor pontuação Infinita, sequência e pontuação Diária, impulsos) na nuvem do Play Games do Google para você restaurá-lo e continuar em outro dispositivo. Ele também pode enviar seu total de estrelas, sua melhor pontuação Infinita e sua pontuação Diária para os placares e desbloquear conquistas, que outros jogadores podem ver com seu nome do Play Games. Esses dados são tratados pelo Google conforme a <a href="https://policies.google.com/privacy">Política de Privacidade do Google</a>; você pode excluí-los da sua conta Google (configurações do Play Games). Se você não entrar, o jogo não envia nada ao Play Games.',
  "intro": 'Heaplings ("o jogo") é um quebra-cabeça: você coloca pilhas de peças hexagonais numa mesa, as cores iguais se juntam e os grupos de dez somem. Foi criado por Nesim Razon, desenvolvedor independente. O jogo não tem contas nem partidas online com outras pessoas; eu não vendo nenhum dado e não opero servidores para o jogo.',
  "progress": 'Suas fases e estrelas, a sequência e a pontuação do modo Diário, as partidas não terminadas, sua melhor pontuação Infinita, seus impulsos e suas configurações (som, música, vibração, idioma) ficam somente no seu celular. Se o backup do Android estiver ativado, o Android pode incluir seus dados no backup do dispositivo na sua conta Google. "Redefinir" em Ajustes apaga o progresso no celular. Desinstalar o jogo ou limpar seus dados apaga os dados do celular.',
  "ads_b": 'um anúncio ocasional entre as fases (nunca enquanto você joga uma fase) e anúncios em vídeo opcionais que você escolhe assistir para ganhar um impulso ou para continuar quando a mesa está cheia',
  "stats": 'O jogo envia eventos anônimos ao Google Analytics para Firebase: "fase terminada" (a fase ou o modo de jogo, se você venceu e se continuou depois de um anúncio em vídeo) e a oferta e o resultado dos anúncios em vídeo opcionais. Também registra eventos técnicos de anúncios (por exemplo, que um anúncio foi exibido ou falhou ao carregar) para ajudar a resolver problemas com anúncios. Eles são vinculados a um ID de instalação aleatório, não a você, e o ID de publicidade não é coletado para análise. Também registra quando você toca em um dos meus outros jogos na lista Mais jogos do jogo.',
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
    head, n = re.subn(r"<p>(?!<).*?</p>", lambda m: "<p>" + t["intro"] + "</p>", head, count=1, flags=re.S)
    assert n == 1, lang
    ads, n = re.subn(r"(AdMob[.:]? ?[^<]*?</h3>\s*<p>[^.]*?AdMob[^:]*: )[^.]*(\.)", lambda m: m.group(1) + t["ads_b"] + m.group(2), ads, count=1, flags=re.S)
    assert n == 1, (lang, "reklam cumlesi")
    return "".join([head, para(progress, t["progress"]), ads, para(pgs, t["pgs"]), buy, para(stats, t["stats"]), crash, more, kids, rights, contact])


out = src
for lang in ("en", "tr", "es", "pt"):
    a = out.index('<section id="%s"' % lang)
    b = out.index("</section>", a)
    out = out[:a] + section(lang, out[a:b]) + out[b:]
out = re.sub(r"--bg:#[0-9A-Fa-f]{6}; --card:#[0-9A-Fa-f]{6};", "--bg:#21331F; --card:#34502C;", out)
for a, b in (("Settings → Privacy options (shown where consent is required)", "Settings → Ad choices (shown where consent is required)"),
             ("Ayarlar → Gizlilik seçenekleri (onay gereken yerlerde görünür)", "Ayarlar → Reklam tercihleri (onay gereken yerlerde görünür)"),
             ("Ajustes → Opciones de privacidad (visible donde se requiere consentimiento)", "Ajustes → Opciones de anuncios (visible donde se requiere consentimiento)"),
             ("Ajustes → Opções de privacidade (exibido onde o consentimento é exigido)", "Ajustes → Opções de anúncios (exibido onde o consentimento é exigido)")):
    if a not in out:
        print("UYARI etiket bulunamadi:", a)
    out = out.replace(a, b)
out = out.replace("Gloplings", "Heaplings").replace("gloplings", "heaplings")
for bad in ("creature", "yaratık", "criatura"):
    for m in re.finditer(bad, out):
        print("UYARI:", out[max(0, m.start() - 70):m.end() + 40].replace("\n", " "))

dst = os.path.join(G, "heaplings")
os.makedirs(dst, exist_ok=True)
io.open(os.path.join(dst, "privacy.html"), "w", encoding="utf-8", newline="\n").write(out)
print("ok")
