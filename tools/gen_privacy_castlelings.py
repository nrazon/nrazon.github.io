"""Generate the four-language Castlelings privacy page and matching terms."""

import re
from pathlib import Path

import gen_terms
from inject_cf_beacon import inject
from seo_fix import fix

ROOT = Path(__file__).resolve().parents[1]
SLUG = "castlelings"
GOOGLE_PRIVACY = "https://policies.google.com/privacy"
CONTACT = f'<a href="mailto:{gen_terms.MAIL}">{gen_terms.MAIL}</a>'

COPY = {
    "en": (
        "Privacy Policy",
        "Castlelings is a dots-and-boxes game made by Nesim Razon, an independent developer. You can play against the game or against another person on the same device.",
        "Your game and progress",
        "The game stores adventure progress, match statistics, records, sound, vibration, reduced motion and language settings on your device. Reset progress in Settings clears local progress and statistics while keeping your settings. Clearing the game's data or uninstalling it removes the device's copy.",
        "When Google Play Games is enabled on Android, the game checks whether you are signed in and uses your Play Games player ID to associate your sharing choice with the right account. With your approval it sends your highest number of houses in one match and earned achievements to Google Play Games. Other players may see leaderboard results under your Play Games name. Resetting local progress does not remove results already sent to Google.",
        "Other games and external links",
        "On Android, the game downloads and caches the Nesim Apps catalog and its icons from nesimapps.com. The hosting provider receives your IP address with these requests. Selecting a game opens its Google Play page with a referral tag identifying Castlelings. When you open a website or Google Play, that service handles the request under its own policies.",
        "Questions and changes",
        "Contact me if you have questions about this policy or your data. If the policy changes, I publish the updated version here with a new effective date.",
    ),
    "tr": (
        "Gizlilik Politikası",
        "Castlelings, bağımsız geliştirici Nesim Razon’un geliştirdiği bir kutu kapmaca oyunudur. Oyuna karşı veya aynı cihazda başka biriyle oynayabilirsin.",
        "Oyunun ve ilerlemen",
        "Oyun macera ilerlemeni, maç istatistiklerini, rekorunu, ses, titreşim, hareketi azaltma ve dil ayarlarını cihazında saklar. Ayarlar’daki İlerlemeyi sıfırla seçeneği yerel ilerlemeyi ve istatistikleri siler, tercihlerini korur. Uygulama verilerini temizlemek veya oyunu kaldırmak cihazdaki kopyayı siler.",
        "Android’de Google Play Games etkin olduğunda oyun, oturumunun açık olup olmadığını kontrol eder ve paylaşma tercihini doğru hesapla eşleştirmek için Play Games oyuncu kimliğini kullanır. Onay verirsen bir maçta yaptığın en yüksek ev sayısını ve kazandığın başarımları Google Play Games’e gönderir. Diğer oyuncular skor tablosundaki sonucu Play Games adınla görebilir. Yerel ilerlemeyi sıfırlamak Google’a önceden gönderilmiş sonuçları silmez.",
        "Diğer oyunlar ve harici bağlantılar",
        "Android’de oyun, Nesim Apps oyun kataloğunu ve ikonlarını nesimapps.com üzerinden indirip önbelleğe alır. Barındırma hizmeti bu isteklerle birlikte IP adresini alır. Bir oyun seçtiğinde Google Play sayfası, yönlendirme kaynağının Castlelings olduğunu belirten bir etiketle açılır. Bir web sitesini veya Google Play’i açtığında isteği ilgili hizmet kendi politikalarına göre işler.",
        "Sorular ve değişiklikler",
        "Bu politika veya verilerin hakkında soruların varsa benimle iletişime geçebilirsin. Politika değişirse güncel sürümünü yeni yürürlük tarihiyle bu sayfada yayımlarım.",
    ),
    "es": (
        "Política de privacidad",
        "Castlelings es un juego de puntos y cajas creado por Nesim Razon, desarrollador independiente. Puedes jugar contra el juego o contra otra persona en el mismo dispositivo.",
        "Tu partida y tu progreso",
        "El juego guarda en tu dispositivo el progreso de la aventura, las estadísticas de partidas, tu récord y los ajustes de sonido, vibración, movimiento reducido e idioma. Reiniciar progreso en Ajustes borra el progreso y las estadísticas locales y conserva tus ajustes. Borrar los datos de la aplicación o desinstalarla elimina la copia del dispositivo.",
        "Cuando Google Play Juegos está habilitado en Android, el juego comprueba si has iniciado sesión y usa tu identificador de jugador para asociar tu decisión de compartir con la cuenta correcta. Con tu permiso, envía a Google Play Juegos tu mayor número de casas en una partida y los logros obtenidos. Otros jugadores pueden ver los resultados de la clasificación con tu nombre de Play Juegos. Reiniciar el progreso local no elimina los resultados que ya se enviaron a Google.",
        "Otros juegos y enlaces externos",
        "En Android, el juego descarga y guarda en caché el catálogo de Nesim Apps y sus iconos desde nesimapps.com. El proveedor de alojamiento recibe tu dirección IP con estas solicitudes. Al seleccionar un juego, su página de Google Play se abre con una etiqueta que identifica a Castlelings como origen de la visita. Al abrir un sitio web o Google Play, ese servicio procesa la solicitud según sus propias políticas.",
        "Preguntas y cambios",
        "Puedes contactar conmigo si tienes preguntas sobre esta política o tus datos. Si la política cambia, publicaré aquí la versión actualizada con una nueva fecha de entrada en vigor.",
    ),
    "pt": (
        "Política de Privacidade",
        "Castlelings é um jogo de pontos e caixas criado por Nesim Razon, desenvolvedor independente. Você pode jogar contra o jogo ou contra outra pessoa no mesmo dispositivo.",
        "Seu jogo e seu progresso",
        "O jogo armazena no dispositivo o progresso da aventura, as estatísticas das partidas, seu recorde e as configurações de som, vibração, redução de movimento e idioma. Redefinir progresso nas configurações apaga o progresso e as estatísticas locais e mantém suas preferências. Limpar os dados do app ou desinstalá-lo remove a cópia do dispositivo.",
        "Quando o Google Play Games está ativado no Android, o jogo verifica se você fez login e usa seu identificador de jogador para associar sua escolha de compartilhar à conta correta. Com sua autorização, o jogo envia ao Google Play Games seu maior número de casas em uma partida e as conquistas obtidas. Outros jogadores podem ver os resultados do placar com seu nome do Play Games. Redefinir o progresso local não exclui os resultados já enviados ao Google.",
        "Outros jogos e links externos",
        "No Android, o jogo baixa e armazena em cache o catálogo da Nesim Apps e seus ícones, obtidos de nesimapps.com. O provedor de hospedagem recebe seu endereço IP com essas solicitações. Ao escolher um jogo, a página dele no Google Play é aberta com uma etiqueta que identifica Castlelings como a origem da visita. Ao abrir um site ou o Google Play, o serviço correspondente processa a solicitação conforme suas próprias políticas.",
        "Dúvidas e alterações",
        "Entre em contato se tiver dúvidas sobre esta política ou seus dados. Se a política mudar, publicarei a versão atualizada aqui com uma nova data de vigência.",
    ),
}

DATES = {"en": "Effective date", "tr": "Yürürlük tarihi", "es": "Fecha de entrada en vigor", "pt": "Data de vigência"}
GOOGLE_LABEL = {"en": "Google Privacy Policy", "tr": "Google Gizlilik Politikası",
                "es": "Política de Privacidad de Google", "pt": "Política de Privacidade do Google"}


def section(lang, copy):
    title, intro, progress_heading, progress, games, links_heading, links, changes_heading, changes = copy
    terms = gen_terms.T["h"][lang]
    contact_heading = gen_terms.SEC_TAIL[-1][0][lang]
    date = gen_terms.DATE_OWN[SLUG][lang]
    return f'''  <section id="{lang}" lang="{lang}">
    <h2>{title}</h2>
    <p class="meta">{DATES[lang]}: {date}</p>
    <p>{intro}</p>
    <h3>{progress_heading}</h3>
    <p>{progress}</p>
    <h3>Google Play Games</h3>
    <p>{games} <a href="{GOOGLE_PRIVACY}">{GOOGLE_LABEL[lang]}</a>.</p>
    <h3>{links_heading}</h3>
    <p>{links}</p>
    <h3>{changes_heading}</h3>
    <p>{changes}</p>
    <h3>{contact_heading}</h3>
    <p>Nesim Razon · {CONTACT}</p>
    <p><a href="terms.html#{lang}">{terms}</a></p>
  </section>'''


def main():
    example = (ROOT / "gloplings" / "privacy.html").read_text(encoding="utf-8")
    style = re.search(r"<style>.*?</style>", example, flags=re.S).group()
    titles = " · ".join(copy[0] for copy in COPY.values())
    navigation = "\n".join(f'    <a href="#{lang}">{gen_terms.LANG_NAMES[lang]}</a>' for lang in COPY)
    sections = "\n".join(section(lang, copy) for lang, copy in COPY.items())
    output = ROOT / SLUG
    output.mkdir(exist_ok=True)
    (output / "privacy.html").write_text(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Castlelings – Privacy Policy</title>
{style}
</head>
<body>
<main>
  <h1>Castlelings</h1>
  <p class="meta">{titles}</p>
  <nav>
{navigation}
  </nav>

{sections}
</main>
</body>
</html>
''', encoding="utf-8", newline="\n")
    gen_terms.build(SLUG, gen_terms.APPS[SLUG])
    for name in ("privacy.html", "terms.html"):
        fix(str(output / name))
        inject(output / name)


if __name__ == "__main__":
    main()
