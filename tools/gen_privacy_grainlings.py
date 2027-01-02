# -*- coding: utf-8 -*-
"""grainlings/privacy.html uretir (kalip: heaplings/privacy.html, bolum bolum degistirilir).
Koddan dogrulandi 01.01.2027: Analytics level_end / reward_ad / ad_event / cross_promo_click, Crashlytics,
AdMob gecis + odullu (5. yuva), Android reklam kaldirma satin almasi, yerel ilerleme. Play Games ACIK (02.01.2027; iOS cikinca iPhone paragraflari eklenir).
Calistir: py -3 -X utf8 tools/gen_privacy_grainlings.py"""
import io, os, re

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = io.open(os.path.join(G, "heaplings", "privacy.html"), encoding="utf-8").read()
import ios_privacy
src = ios_privacy.strip(src)

P = {
 "en": ("2 January 2027",
  'Grainlings ("the game") is a puzzle: you place jars on the work table and each one collects its own colour of sand from a picture. It is made by Nesim Razon, an individual developer ("I", "me"). The game has no accounts and no online play with other people; I do not sell any data and I do not operate servers for the game.',
  'Your level progress and stars, unfinished games and your settings (sound, music, vibration, language) are stored on your phone only. If Android backup is turned on, Android may include your data in your device backup to your Google account. "Reset progress" in Settings erases the progress on the phone. Uninstalling the game or clearing its data deletes the data on your phone.',
  'an occasional ad between levels (never while you are playing a level), and optional video ads that you choose to watch to get an extra jar slot or a helper (take back, shake, shuffle), to double a star gift or to open a missed day in the daily calendar. If you turn on the reminder (the bell on the calendar), your phone itself shows one notification in the evening; no data leaves the device for it'),
 "tr": ("2 Ocak 2027",
  'Grainlings ("oyun") bir bulmacadır: kavanozları tezgâha koyarsın, her biri resimden kendi rengindeki kumu toplar. Bağımsız geliştirici Nesim Razon ("ben") tarafından yapılmıştır. Oyunda hesap ve başka insanlarla çevrimiçi oyun yoktur; hiçbir veriyi satmam ve oyun için sunucu işletmem.',
  'Bölüm ilerlemen ve yıldızların, yarım kalan oyunların ve ayarların (ses, müzik, titreşim, dil) yalnızca telefonunda saklanır. Android yedekleme açıksa Android verilerini Google hesabına cihaz yedeğinin içine alabilir. Ayarlar\'daki "İlerlemeyi sıfırla" ilerlemeni telefonda siler. Oyunu kaldırmak veya verilerini temizlemek telefondaki verileri siler.',
  'bölümler arasında ara sıra bir reklam (bölüm oynanırken asla) ve ek bir kavanoz yuvası ya da bir yardımcı (geri al, salla, karıştır), yıldız hediyesini ikiye katlamak veya günlük takvimde kaçırdığın günü açmak için izlemeyi sen seçersen isteğe bağlı video reklamlar. Hatırlatıcıyı açarsan (takvimdeki zil) akşam tek bir bildirimi telefonun kendisi gösterir; bunun için cihazdan veri çıkmaz'),
 "es": ("2 de enero de 2027",
  'Grainlings («el juego») es un rompecabezas: colocas frascos en la mesa de trabajo y cada uno recoge del dibujo la arena de su color. Lo ha creado Nesim Razon, desarrollador independiente. El juego no tiene cuentas ni juego en línea con otras personas; no vendo ningún dato y no gestiono servidores para el juego.',
  'Tus niveles y estrellas, las partidas sin terminar y tus ajustes (sonido, música, vibración, idioma) se guardan solo en tu teléfono. Si la copia de seguridad de Android está activada, Android puede incluir tus datos en la copia de tu dispositivo en tu cuenta de Google. «Borrar progreso» en Ajustes elimina el progreso del teléfono. Desinstalar el juego o borrar sus datos elimina los datos del teléfono.',
  'un anuncio ocasional entre niveles (nunca mientras juegas un nivel) y anuncios de vídeo opcionales que decides ver para conseguir un hueco más para frascos o una ayuda (recuperar, sacudir, mezclar), duplicar un regalo de estrellas o abrir un día perdido del calendario diario. Si activas el recordatorio (la campana del calendario), tu propio teléfono muestra una notificación por la tarde; para ello no sale ningún dato del dispositivo'),
 "pt": ("2 de janeiro de 2027",
  'Grainlings ("o jogo") é um quebra-cabeça: você coloca potes na bancada e cada um recolhe do desenho a areia da sua cor. Foi criado por Nesim Razon, desenvolvedor independente. O jogo não tem contas nem partidas online com outras pessoas; eu não vendo nenhum dado e não opero servidores para o jogo.',
  'Suas fases e estrelas, as partidas não terminadas e suas configurações (som, música, vibração, idioma) ficam somente no seu celular. Se o backup do Android estiver ativado, o Android pode incluir seus dados no backup do dispositivo na sua conta Google. "Apagar progresso" em Ajustes apaga o progresso no celular. Desinstalar o jogo ou limpar seus dados apaga os dados do celular.',
  'um anúncio ocasional entre as fases (nunca enquanto você joga uma fase) e anúncios em vídeo opcionais que você escolhe assistir para ganhar mais um espaço para potes ou uma ajuda (devolver, sacudir, embaralhar), dobrar um presente de estrelas ou abrir um dia perdido no calendário diário. Se você ativar o lembrete (o sino do calendário), o próprio celular mostra uma notificação à noite; nenhum dado sai do aparelho para isso'),
}
# Play Games (02.01.2027 acildi): oyunun gercekten gonderdikleri
GAMES = {
 "en": 'If you choose to sign in to Google Play Games (optional), the game saves your progress (levels and stars, daily streak) to Google\'s Play Games cloud so you can restore it on another device. It can also send your total stars and your daily picture score to leaderboards and unlock achievements, which other players can see under your Play Games name. This data is handled by Google under the <a href="https://policies.google.com/privacy">Google Privacy Policy</a>; you can delete it from your Google account (Play Games settings). If you do not sign in, the game sends nothing to Play Games.',
 "tr": 'Google Play Games\'e giriş yapmayı seçersen (isteğe bağlı) oyun ilerlemeni (bölümler ve yıldızlar, günlük seri) başka bir cihazda geri yükleyebilmen için Google\'ın Play Games bulutuna kaydeder. Ayrıca toplam yıldızını ve günün resmi puanını liderlik tablolarına gönderebilir ve başarımların kilidini açabilir; bunları diğer oyuncular Play Games adınla görebilir. Bu veriyi Google, <a href="https://policies.google.com/privacy">Google Gizlilik Politikası</a> kapsamında yönetir; Google hesabından (Play Games ayarları) silebilirsin. Giriş yapmazsan oyun Play Games\'e hiçbir şey göndermez.',
 "es": 'Si decides iniciar sesión en Google Play Games (opcional), el juego guarda tu progreso (niveles y estrellas, racha diaria) en la nube de Play Games de Google para que puedas restaurarlo en otro dispositivo. También puede enviar tu total de estrellas y tu puntuación del dibujo del día a las clasificaciones y desbloquear logros, que otros jugadores pueden ver con tu nombre de Play Games. Google gestiona estos datos según la <a href="https://policies.google.com/privacy">Política de Privacidad de Google</a>; puedes eliminarlos desde tu cuenta de Google (ajustes de Play Games). Si no inicias sesión, el juego no envía nada a Play Games.',
 "pt": 'Se você optar por entrar no Google Play Games (opcional), o jogo salva seu progresso (fases e estrelas, sequência diária) na nuvem do Play Games do Google para você restaurá-lo em outro dispositivo. Ele também pode enviar seu total de estrelas e sua pontuação do desenho do dia para os placares e desbloquear conquistas, que outros jogadores podem ver com seu nome do Play Games. Esses dados são tratados pelo Google conforme a <a href="https://policies.google.com/privacy">Política de Privacidade do Google</a>; você pode excluí-los da sua conta Google (configurações do Play Games). Se você não entrar, o jogo não envia nada ao Play Games.',
}
CHOICES = {"en": ("Settings → Ad choices (shown where consent is required)", "Settings → Privacy choices (shown where consent is required)"),
           "tr": ("Ayarlar → Reklam tercihleri (onay gereken yerlerde görünür)", "Ayarlar → Gizlilik tercihleri (onay gereken yerlerde görünür)"),
           "es": ("Ajustes → Opciones de anuncios (visible donde se requiere consentimiento)", "Ajustes → Opciones de privacidad (visible donde se requiere consentimiento)"),
           "pt": ("Ajustes → Opções de anúncios (exibido onde o consentimento é exigido)", "Ajustes → Opções de privacidade (exibido onde o consentimento é exigido)")}


def section(html, lang):
    date, intro, progress, ads = P[lang]
    paras = lambda s: list(re.finditer(r"<p(?: class=\"meta\")?>(.*?)</p>", s, re.S))
    ps = paras(html)  # 0 tarih, 1 giris, 2 ilerleme, 3 reklam, 4 Play Games
    ad = ps[3].group(1)
    a, b = ad.index(": "), ad.index(". ")
    ad = ad[:a + 2] + ads + ad[b:]
    for old, new in [(ps[3], ad), (ps[2], progress), (ps[1], intro)]:
        html = html[:old.start(1)] + new + html[old.end(1):]
    html, n = re.subn(r"(<h3>Google Play Games</h3>\s*<p>).*?(</p>)", lambda m: m.group(1) + GAMES[lang] + m.group(2), html, flags=re.S)
    assert n == 1, lang
    html = re.sub(r'(<p class="meta">[^<:]*: )[^<]*(</p>)', lambda m: m.group(1) + date + m.group(2), html, count=1)
    old, new = CHOICES[lang]
    assert old in html, lang
    return html.replace(old, new)


for lang in P:
    m = re.search(r'<section id="%s".*?</section>' % lang, src, re.S)
    src = src[:m.start()] + section(m.group(0), lang) + src[m.end():]
src = src.replace("Heaplings", "Grainlings").replace("heaplings", "grainlings")
src = src.replace("--bg:#21331F; --card:#34502C", "--bg:#0F3236; --card:#17494D")
for word in ("hexagon", "altıgen", "hexagonal", "Endless", "Sonsuz", "Infinita", "booster", "güçlendirici", "potenciador", "impulso"):
    assert word not in src, word
io.open(os.path.join(G, "grainlings", "privacy.html"), "w", encoding="utf-8", newline="\n").write(src)
print("ok")
