# -*- coding: utf-8 -*-
"""Oyun gizlilik sayfalarina (Gloplings kalibi: 4 dil, <section id=..>) "iPhone ve iPad" bolumunu ekler; tekrar calistirilabilir.
Uretici betik sonunda apply("<slug>") cagirir; baska sayfayi kaynak alan uretici once strip(src) yapar.
Elle: py -3 -X utf8 tools/ios_privacy.py <slug> [<slug>...]"""
import io, os, re, sys

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TEXT = {
    "en": ("iPhone and iPad",
           'On iPhone and iPad the game has no Google Play Games, no in-app purchases and no list of my other games. If you are signed in to Game Center (optional), the game sends your scores to leaderboards and unlocks achievements, which other players can see under your Game Center nickname; if iCloud is on, your game progress is also saved to your own iCloud. Apple handles this data under the <a href="https://www.apple.com/legal/privacy/">Apple Privacy Policy</a>.',
           'Before ads start, iOS may ask whether the app may track you (App Tracking Transparency). If you allow it, Google AdMob may use the advertising identifier to show more relevant ads; if you do not, the game works exactly the same. You can change your choice in the iOS Settings app. Usage statistics and crash reports are the same as described on this page.'),
    "tr": ("iPhone ve iPad",
           'iPhone ve iPad sürümünde Google Play Games, uygulama içi satın alma ve diğer oyunlarımın listesi yoktur. Game Center oturumun açıksa (isteğe bağlı) oyun skorlarını sıralama tablolarına gönderir ve başarımların kilidini açar; bunları diğer oyuncular Game Center takma adınla görebilir. iCloud açıksa oyun ilerlemen kendi iCloud hesabına da kaydedilir. Bu veriyi Apple, <a href="https://www.apple.com/legal/privacy/">Apple Gizlilik Politikası</a> kapsamında yönetir.',
           'Reklamlar başlamadan önce iOS, uygulamanın seni izlemesine izin verip vermediğini sorabilir (App Tracking Transparency). İzin verirsen Google AdMob sana daha uygun reklam göstermek için reklam tanımlayıcısını kullanabilir; vermezsen oyun aynen çalışır. Seçimini iOS Ayarlar uygulamasından değiştirebilirsin. Kullanım istatistikleri ve çökme raporları bu sayfada anlatılanla aynıdır.'),
    "es": ("iPhone y iPad",
           'En iPhone y iPad el juego no tiene Google Play Games, ni compras dentro de la aplicación, ni la lista de mis otros juegos. Si has iniciado sesión en Game Center (opcional), el juego envía tus puntuaciones a las clasificaciones y desbloquea logros, que otros jugadores pueden ver con tu alias de Game Center; si iCloud está activado, tu progreso también se guarda en tu propio iCloud. Apple gestiona estos datos según la <a href="https://www.apple.com/legal/privacy/">Política de privacidad de Apple</a>.',
           'Antes de que empiecen los anuncios, iOS puede preguntar si permites que la aplicación te rastree (App Tracking Transparency). Si lo permites, Google AdMob puede usar el identificador de publicidad para mostrar anuncios más relevantes; si no, el juego funciona exactamente igual. Puedes cambiar tu elección en la app Ajustes de iOS. Las estadísticas de uso y los informes de fallos son los descritos en esta página.'),
    "pt": ("iPhone e iPad",
           'No iPhone e no iPad o jogo não tem Google Play Games, compras no aplicativo nem a lista dos meus outros jogos. Se você estiver conectado ao Game Center (opcional), o jogo envia suas pontuações para os placares e desbloqueia conquistas, que outros jogadores podem ver com seu apelido do Game Center; se o iCloud estiver ativado, seu progresso também é salvo no seu próprio iCloud. A Apple trata esses dados conforme a <a href="https://www.apple.com/legal/privacy/">Política de Privacidade da Apple</a>.',
           'Antes de os anúncios começarem, o iOS pode perguntar se você permite que o aplicativo rastreie você (App Tracking Transparency). Se permitir, o Google AdMob pode usar o identificador de publicidade para mostrar anúncios mais relevantes; se não permitir, o jogo funciona exatamente igual. Você pode mudar sua escolha no app Ajustes do iOS. As estatísticas de uso e os relatórios de falhas são os descritos nesta página.'),
}
# bolum, "Cocuklar" basliginin onune girer
CHILDREN = {"en": "Children", "tr": "Çocuklar", "es": "Niños", "pt": "Crianças"}


def strip(html):
    return re.sub(r"[ \t]*<!--ios-->.*?<!--/ios-->\r?\n", "", html, flags=re.S)


def apply(slug):
    path = os.path.join(G, slug, "privacy.html")
    html = strip(io.open(path, encoding="utf-8").read())
    for lang, (title, first, second) in TEXT.items():
        a = html.index('<section id="%s"' % lang)
        b = html.index("</section>", a)
        sec = html[a:b]
        heads = [m for m in re.finditer(r"[ \t]*<h3>([^<]*)</h3>", sec)]
        assert len(heads) >= 3, (slug, lang)
        at = next((m for m in heads if m.group(1).strip() == CHILDREN[lang]), heads[-3]).start()
        block = "    <!--ios--><h3>%s</h3>\n    <p>%s</p>\n    <p>%s</p><!--/ios-->\n" % (title, first, second)
        html = html[:a] + sec[:at] + block + sec[at:] + html[b:]
    io.open(path, "w", encoding="utf-8", newline="\n").write(html)
    print("iOS bolumu:", slug)


if __name__ == "__main__":
    for s in sys.argv[1:]:
        apply(s)
