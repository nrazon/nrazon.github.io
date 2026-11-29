# -*- coding: utf-8 -*-
"""Lumisprigs gizlilik sayfasini (lumisprigs/privacy.html) Flowlings'inkinden turetir: ayni hizmetler (AdMob+UMP, Firebase Analytics/Crashlytics,
Play Games, Play Billing). Lumisprigs'e ozgu: banner harita/rozet ekraninda, ipucu yok (ek parca/geri alma/yardimci odullu reklami),
analiz olaylari. Calistir: py -3 tools/gen_privacy_lumisprigs.py   (once flowlings/privacy.html uretilmis olmali)
YAYINDAN ONCE: Play Games kaydi/basarimlar/liderlik, iCloud ve Game Center kodda yoksa metinden cikar. Yururluk tarihi yayin gununde guncellenir."""
import io, os, re

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = io.open(os.path.join(G, "flowlings", "privacy.html"), encoding="utf-8").read()


def sub(text, old, new):
    assert old in text, old
    return text.replace(old, new)


out = src
for a, b in (
    ("--bg:#12433F; --card:#1C5A54; --text:#F6F1E6; --dim:#CFE9E2; --accent:#FFD84D; --link:#8FE0D0;",
     "--bg:#173F63; --card:#22567F; --text:#FFF8EA; --dim:#D6E9F8; --accent:#FFD36A; --link:#A5E3FF;"),
    ("Flowlings", "Lumisprigs"),
    ("Effective date: 26 November 2026", "Effective date: 29 November 2026"),
    ("Yürürlük tarihi: 26 Kasım 2026", "Yürürlük tarihi: 29 Kasım 2026"),
    ("Fecha de entrada en vigor: 26 de noviembre de 2026", "Fecha de entrada en vigor: 29 de noviembre de 2026"),
    ("Data de vigência: 26 de novembro de 2026", "Data de vigência: 29 de novembro de 2026"),
    ("is a pipe puzzle in which you lay pipes to bring energy to sleeping plant creatures", "is a puzzle game in which you merge cute little pieces to finish each level"),
    ("uyuyan sevimli bitki yaratıklarına enerji ulaştırmak için boru döşediğin bir bulmaca oyunudur", "bölümleri bitirmek için sevimli küçük parçaları birleştirdiğin bir bulmaca oyunudur"),
    ("un juego de puzles en el que colocas tuberías para llevar energía a criaturas vegetales dormidas", "un juego de puzles en el que fusionas piezas adorables para superar cada nivel"),
    ("um jogo de quebra-cabeças em que você posiciona canos para levar energia a criaturas vegetais adormecidas", "um jogo de quebra-cabeças em que você combina pecinhas fofas para concluir cada nível"),
):
    out = sub(out, a, b)


def paragraph(text, lang, head, body):
    """[lang] bolumunde <h3>head</h3> altindaki paragrafi body(eski) ile degistirir."""
    a = text.index('<section id="%s"' % lang)
    b = text.index('</section>', a)
    h = text.index('<h3>%s</h3>' % head, a, b)
    p = text.index('<p>', h)
    q = text.index('</p>', p)
    return text[:p + 3] + body(text[p + 3:q]) + text[q:]


def fixed(new):
    return lambda old: new


PROGRESS = {
    "en": ("Your game and progress", "Your level progress, stars, unlocked island decorations, settings, statistics and badges are stored on your phone so you can continue later. If you sign in to Google Play Games, your progress is also saved to Google's cloud with Play Games Saved Games, tied to your Google Play Games profile, so you can continue on another phone; I cannot see it. If Android backup is turned on, Android may also include your data in your device backup to your Google account. Uninstalling the game or clearing its data deletes the data on your phone."),
    "tr": ("Oyunun ve ilerlemen", "Bölüm ilerlemen, yıldızların, açtığın ada süslemeleri, ayarların, istatistiklerin ve rozetlerin sonra devam edebilmen için telefonunda saklanır. Google Play Games'e giriş yaparsan ilerlemen ayrıca Play Games Saved Games ile Google'ın bulutuna, Google Play Games profiline bağlı olarak kaydedilir; böylece başka bir telefonda devam edebilirsin. Bunu ben göremem. Android yedeklemesi açıksa Android verilerini Google hesabındaki cihaz yedeğine de ekleyebilir. Oyunu kaldırmak ya da verilerini silmek telefondaki verileri siler."),
    "es": ("Tu partida y tu progreso", "Tu progreso en los niveles, tus estrellas, las decoraciones de la isla desbloqueadas, tus ajustes, tus estadísticas e insignias se guardan en tu teléfono para que puedas continuar. Si inicias sesión en Google Play Games, tu progreso también se guarda en la nube de Google con Saved Games de Play Games, vinculado a tu perfil de Google Play Games, para que puedas continuar en otro teléfono; yo no puedo verlo. Si la copia de seguridad de Android está activada, Android también puede incluir tus datos en la copia de tu cuenta de Google. Desinstalar el juego o borrar sus datos elimina los datos del teléfono."),
    "pt": ("Seu jogo e seu progresso", "Seu progresso nos níveis, suas estrelas, as decorações da ilha desbloqueadas, suas configurações, estatísticas e insígnias ficam no seu celular para você continuar depois. Se você entrar no Google Play Games, seu progresso também é salvo na nuvem do Google com o Saved Games do Play Games, vinculado ao seu perfil do Google Play Games, para continuar em outro celular; eu não consigo vê-lo. Se o backup do Android estiver ativado, o Android também pode incluir seus dados no backup da sua conta Google. Desinstalar o jogo ou limpar os dados apaga os dados do celular."),
}
for lang, (head, text) in PROGRESS.items():
    out = paragraph(out, lang, head, fixed(text))

# Reklamlar: banner yeri, odullu reklamlarin ne verdigi, izin secenegi yolu. Metnin geri kalani (Google baglantilari) aynen kalir.
ADS = {
    "en": ("Advertising (Google AdMob)", "an occasional ad between levels (never while you are playing a level) and optional ads you choose to watch",
           "a small banner on the level map and badges screens, an occasional ad between levels (never while you are playing a level) and optional ads you choose to watch to get extra pieces, undos or helper charges",
           "Menu → Settings → Ad options", "Settings (the gear on the home screen) → Privacy options"),
    "tr": ("Reklamlar (Google AdMob)", "bölümler arasında ara sıra bir reklam (bölüm oynarken asla) ve izlemeyi seçebileceğin isteğe bağlı reklamlar",
           "bölüm haritası ve rozetler ekranında küçük bir banner, bölümler arasında ara sıra bir reklam (bölüm oynarken asla) ve ek parça, geri alma ya da yardımcı hakkı için izlemeyi seçebileceğin isteğe bağlı reklamlar",
           "Menü → Ayarlar → Reklam seçenekleri", "Ayarlar (ana ekrandaki dişli) → Gizlilik seçenekleri"),
    "es": ("Publicidad (Google AdMob)", "un anuncio ocasional entre niveles (nunca mientras juegas un nivel) y anuncios opcionales que decides ver",
           "un pequeño banner en las pantallas del mapa de niveles y de insignias, un anuncio ocasional entre niveles (nunca mientras juegas un nivel) y anuncios opcionales que decides ver para obtener piezas extra, deshacer o ayuda",
           "Menú → Ajustes → Opciones de anuncios", "Ajustes (el engranaje de la pantalla principal) → Opciones de privacidad"),
}
for lang, (head, old, new, path_old, path_new) in ADS.items():
    out = paragraph(out, lang, head, lambda t, a=old, b=new, c=path_old, d=path_new: sub(sub(t, a, b), c, d))


def pt_ads(text):
    a = text.index("um anúncio")
    b = text.index(". ", a)
    text = text[:a] + "um pequeno banner nas telas do mapa de níveis e de insígnias, um anúncio ocasional entre níveis (nunca enquanto você joga um nível) e anúncios opcionais que você escolhe ver para ganhar peças extras, desfazer ou ajuda" + text[b:]
    path = re.search(r"Menu → [^<]+", text)
    assert path, text
    return text[:path.start()] + "Ajustes (a engrenagem na tela inicial) → Opções de privacidade" + text[path.end():]


out = paragraph(out, "pt", "Publicidade (Google AdMob)", pt_ads)

# Play Games: liderlik tablosu yalniz toplam yildiz
for lang, pattern, new in (
    ("en", r"\(for example[^)]*\)", "(for example your total stars)"),
    ("tr", r"\(örneğin[^)]*\)", "(örneğin toplam yıldızların)"),
    ("es", r"\(por ejemplo[^)]*\)", "(por ejemplo, tu total de estrellas)"),
    ("pt", r"\(por exemplo[^)]*\)", "(por exemplo, seu total de estrelas)"),
):
    def games(t, p=pattern, n=new):
        t, count = re.subn(p, n, t)
        assert count == 1, t
        return t
    out = paragraph(out, lang, "Google Play Games", games)

STATS = {
    "en": ("Usage statistics (Google Analytics for Firebase)", "The game sends anonymous events to Google Analytics for Firebase, such as a level being started or completed (level number, stars earned, pieces left and number of extra-piece rewards used), a badge being earned, or an optional reward or the remove-ads button being chosen. It also records technical ad events (for example that an ad was shown or failed to load) to help fix ad problems. They are linked to a random installation ID, not to you, and the advertising ID is not collected for analytics."),
    "tr": ("Kullanım istatistikleri (Google Analytics for Firebase)", "Oyun Google Analytics for Firebase'e anonim olaylar gönderir: bir bölümün başlaması ya da tamamlanması (bölüm numarası, kazanılan yıldız, artan parça ve kullanılan ek parça ödülü sayısı), bir rozetin kazanılması, isteğe bağlı bir ödülün ya da \"reklamları kaldır\" düğmesinin seçilmesi gibi. Reklam sorunlarını gidermek için teknik reklam olaylarını (örneğin bir reklamın gösterildiği ya da yüklenemediği) da kaydeder. Olaylar sana değil, rastgele bir kurulum kimliğine bağlıdır; istatistikler için reklam kimliği toplanmaz."),
    "es": ("Estadísticas de uso (Google Analytics para Firebase)", "El juego envía eventos anónimos a Google Analytics para Firebase, como el inicio o la finalización de un nivel (número de nivel, estrellas obtenidas, piezas sobrantes y número de recompensas de piezas extra usadas), la obtención de una insignia o la elección de una recompensa opcional o del botón para quitar anuncios. También registra eventos técnicos de los anuncios (por ejemplo, que un anuncio se mostró o no se pudo cargar) para corregir problemas. Están vinculados a un identificador de instalación aleatorio, no a ti, y el ID de publicidad no se recopila para las estadísticas."),
    "pt": ("Estatísticas de uso (Google Analytics para Firebase)", "O jogo envia eventos anônimos ao Google Analytics para Firebase, como o início ou a conclusão de um nível (número do nível, estrelas ganhas, peças restantes e quantidade de recompensas de peças extras usadas), a conquista de uma insígnia ou a escolha de uma recompensa opcional ou do botão para remover anúncios. Também registra eventos técnicos de anúncios (por exemplo, que um anúncio foi exibido ou não carregou) para corrigir problemas. Eles são ligados a um identificador de instalação aleatório, não a você, e o ID de publicidade não é coletado para as estatísticas."),
}
for lang, (head, text) in STATS.items():
    out = paragraph(out, lang, head, fixed(text))

for lang, a, b in (
    ("en", "your progress counters (level stars, badges and daily streak)", "your progress (level stars, statistics and badges)"),
    ("tr", "ilerleme sayaçların (bölüm yıldızları, rozetler ve günlük seri)", "ilerlemen (bölüm yıldızları, istatistikler ve rozetler)"),
    ("es", "los contadores de tu progreso (estrellas de nivel, insignias y racha diaria)", "tu progreso (estrellas de nivel, estadísticas e insignias)"),
    ("pt", "os contadores do seu progresso (estrelas dos níveis, insígnias e sequência diária)", "o seu progresso (estrelas dos níveis, estatísticas e insígnias)"),
):
    out = paragraph(out, lang, "iPhone", lambda t, a=a, b=b: sub(t, a, b))

# Tekil ozne: "o seu progresso ... fica ... volta"
out = paragraph(out, "pt", "iPhone", lambda t: sub(sub(sub(t, "também ficam", "também fica"), "vinculado à sua conta Apple, e voltam", "vinculado à sua conta Apple, e volta"), "não consigo vê-los", "não consigo vê-lo"))

for bad in ("Flowlings", "pipe", "boru", "tubería", "canos", "daily streak", "günlük seri", "racha", "sequência diária", "hint", "ipucu", "pistas", "dicas", "tap count", "dokunuş"):
    for m in re.finditer(bad, out, flags=re.I):
        print("UYARI: kalan ifade:", bad, "->", out[max(0, m.start() - 60):m.end() + 60].replace("\n", " "))
dst = os.path.join(G, "lumisprigs")
os.makedirs(dst, exist_ok=True)
io.open(os.path.join(dst, "privacy.html"), "w", encoding="utf-8", newline="\n").write(out)
print("ok", os.path.join(dst, "privacy.html"))
