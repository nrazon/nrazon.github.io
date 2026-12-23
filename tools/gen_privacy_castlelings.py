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

# Android altyapisi ve iOS (koddan 23.12.2026): bulut kaydi metni, Play Games metni, ek bolumler.
EXTRA = {'en': ('If you sign in to Google Play Games, your progress is also saved to Google\'s cloud with Saved Games, tied to your Play Games profile, so you can continue on another phone; I cannot see it. "Reset progress" also resets the cloud save.', 'If you are signed in to Google Play Games on Android, the game sends your total stars, the achievements you unlock and your saved progress to Google Play Games so that the leaderboard, achievements and cloud save work. Other players may see leaderboard results under your Play Games name. Resetting does not remove results already sent. If you do not sign in, none of this is sent.', [('Ads', 'The game is free and shows ads provided by Google AdMob: an occasional full-screen ad between matches (never while you are playing) and an optional ad you can choose to watch to get extra hints or undos. To serve and measure ads and to prevent fraud, Google may collect and process information such as your device\'s advertising ID, IP address, approximate location derived from the IP address, device and app information, and how you interact with ads. Learn more in <a href="https://policies.google.com/technologies/partner-sites">How Google uses information from sites or apps that use its services</a> and the <a href="https://policies.google.com/privacy">Google Privacy Policy</a>. In the European Economic Area, the United Kingdom and Switzerland the game asks for your consent first; you can change your choice in the game under <strong>Settings → Privacy options (shown where consent is required)</strong>. On iPhone the game also asks for your permission to track (App Tracking Transparency) before ads; it works the same if you decline.'), ('Purchases', 'On Android you can buy "Remove ads" once through Google Play. Google processes the payment; I never see your card details. The game only learns whether you own it.'), ('Usage statistics and crash reports', 'The game sends anonymous events to Google Analytics for Firebase, such as "match finished" with the mode, stage, result and stars, "hint used" and technical ad events. Crash reports go to Firebase Crashlytics. They are linked to a random installation ID, not to you, and the advertising ID is not collected for analytics.'), ('iPhone', "On iPhone the game uses Apple's services instead of the Google Play ones described above, and it has no in-app purchases. If you are signed in to Game Center, your total stars, best scores and the achievements you unlock are sent to Apple's Game Center. When iCloud is turned on, your progress is also stored in your iCloud key-value storage, tied to your Apple Account, so it comes back on your other devices; I cannot see it. Ads (Google AdMob), usage statistics and crash reports work as described above.")]), 'tr': ('Google Play Games\'e giriş yaparsan ilerlemen Kayıtlı Oyunlar ile Google\'ın bulutuna da kaydedilir, Play Games profiline bağlıdır ve başka bir telefonda devam edebilirsin; ben göremem. "İlerlemeyi sıfırla" bulut kaydını da sıfırlar.', "Android'de Google Play Games'te oturum açıksa oyun toplam yıldızını, açtığın başarımları ve kayıtlı ilerlemeni liderlik tablosu, başarımlar ve bulut kaydı çalışsın diye Google Play Games'e gönderir. Diğer oyuncular tablodaki sonucu Play Games adınla görebilir. Sıfırlamak önceden gönderilmiş sonuçları silmez. Oturum açmazsan bunların hiçbiri gönderilmez.", [('Reklamlar', 'Oyun ücretsizdir ve Google AdMob reklamları gösterir: maçlar arasında ara sıra tam ekran bir reklam (oynarken asla) ve ek ipucu ya da geri alma hakkı için izlemeyi seçebileceğin isteğe bağlı bir reklam. Reklamları göstermek, ölçmek ve sahtekârlığı önlemek için Google cihazının reklam kimliği, IP adresi, IP adresinden türetilen yaklaşık konum, cihaz ve uygulama bilgileri ve reklamlarla etkileşimin gibi bilgileri toplayıp işleyebilir. Ayrıntılar için <a href="https://policies.google.com/technologies/partner-sites">Google, hizmetlerini kullanan sitelerden veya uygulamalardan elde edilen bilgileri nasıl kullanır</a> ve <a href="https://policies.google.com/privacy">Google Gizlilik Politikası</a>. Avrupa Ekonomik Alanı, Birleşik Krallık ve İsviçre\'de oyun önce onayını ister; seçimini oyunda <strong>Ayarlar → Gizlilik seçenekleri (onay gereken yerlerde görünür)</strong> bölümünden değiştirebilirsin. iPhone\'da oyun reklamlardan önce ayrıca izleme izni sorar (App Tracking Transparency); izin vermezsen oyun aynı çalışır.'), ('Satın alma', 'Android\'de "Reklamları kaldır" Google Play üzerinden bir kez satın alınabilir. Ödemeyi Google işler; kart bilgilerini hiç görmem. Oyun yalnız ürüne sahip olup olmadığını öğrenir.'), ('Kullanım istatistikleri ve çökme raporları', 'Oyun Google Analytics for Firebase\'e "maç bitti" (mod, bölüm, sonuç, yıldız), "ipucu kullanıldı" ve teknik reklam olayları gibi anonim olaylar gönderir. Çökme raporları Firebase Crashlytics\'e gider. Bunlar sana değil rastgele bir kurulum kimliğine bağlıdır ve reklam kimliği analiz için toplanmaz.'), ('iPhone', "iPhone'da oyun, yukarıda anlatılan Google Play hizmetleri yerine Apple'ın hizmetlerini kullanır; uygulama içi satın alma yoktur. Game Center'da oturum açıksa toplam yıldızların, en iyi skorların ve açtığın başarımlar Apple'ın Game Center'ına gönderilir. iCloud açıksa ilerlemen Apple Hesabına bağlı iCloud anahtar-değer depolamanda da saklanır ve diğer cihazlarında geri gelir; ben göremem. Reklamlar (Google AdMob), kullanım istatistikleri ve çökme raporları yukarıda anlatıldığı gibi çalışır.")]), 'es': ('Si inicias sesión en Google Play Games, tu progreso también se guarda en la nube de Google con Partidas guardadas, vinculado a tu perfil de Play Games, para que puedas continuar en otro teléfono; yo no puedo verlo. «Reiniciar progreso» también reinicia la partida en la nube.', 'Si has iniciado sesión en Google Play Games en Android, el juego envía tus estrellas totales, los logros que desbloqueas y tu progreso guardado a Google Play Games para que funcionen la clasificación, los logros y la nube. Otros jugadores pueden ver los resultados con tu nombre de Play Games. Reiniciar no elimina los resultados ya enviados. Si no inicias sesión, nada de esto se envía.', [('Anuncios', 'El juego es gratuito y muestra anuncios de Google AdMob: un anuncio ocasional a pantalla completa entre partidas (nunca mientras juegas) y un anuncio opcional que puedes ver para conseguir más pistas o deshacer. Para mostrar y medir anuncios y prevenir el fraude, Google puede recopilar y procesar información como el ID de publicidad de tu dispositivo, la dirección IP, la ubicación aproximada derivada de la IP, información del dispositivo y de la app y cómo interactúas con los anuncios. Más información en <a href="https://policies.google.com/technologies/partner-sites">Cómo usa Google la información de sitios o apps que usan sus servicios</a> y la <a href="https://policies.google.com/privacy">Política de Privacidad de Google</a>. En el Espacio Económico Europeo, el Reino Unido y Suiza el juego pide tu consentimiento primero; puedes cambiar tu elección en el juego en <strong>Ajustes → Opciones de privacidad (visible donde se requiere consentimiento)</strong>. En iPhone el juego además pide permiso de seguimiento (App Tracking Transparency) antes de los anuncios; funciona igual si lo rechazas.'), ('Compras', 'En Android puedes comprar una vez «Quitar anuncios» a través de Google Play. Google procesa el pago; nunca veo los datos de tu tarjeta. El juego solo sabe si lo tienes.'), ('Estadísticas de uso e informes de fallos', 'El juego envía eventos anónimos a Google Analytics para Firebase, como «partida terminada» con el modo, el nivel, el resultado y las estrellas, «pista usada» y eventos técnicos de anuncios. Los informes de fallos van a Firebase Crashlytics. Están vinculados a un ID de instalación aleatorio, no a ti, y el ID de publicidad no se recopila para analítica.'), ('iPhone', 'En iPhone el juego usa los servicios de Apple en lugar de los de Google Play descritos arriba, y no tiene compras dentro de la app. Si has iniciado sesión en Game Center, tus estrellas totales, tus mejores puntuaciones y los logros que desbloqueas se envían al Game Center de Apple. Si iCloud está activado, tu progreso también se guarda en tu almacenamiento clave-valor de iCloud, vinculado a tu cuenta de Apple, y vuelve a tus otros dispositivos; yo no puedo verlo. Los anuncios (Google AdMob), las estadísticas de uso y los informes de fallos funcionan como se describe arriba.')]), 'pt': ('Se você entrar no Google Play Games, seu progresso também é salvo na nuvem do Google com Jogos salvos, vinculado ao seu perfil do Play Games, para continuar em outro celular; eu não consigo ver. "Redefinir progresso" também redefine o salvamento na nuvem.', 'Se você estiver conectado ao Google Play Games no Android, o jogo envia suas estrelas totais, as conquistas desbloqueadas e seu progresso salvo ao Google Play Games para que o placar, as conquistas e a nuvem funcionem. Outros jogadores podem ver os resultados com seu nome do Play Games. Redefinir não exclui resultados já enviados. Se você não entrar, nada disso é enviado.', [('Anúncios', 'O jogo é gratuito e mostra anúncios do Google AdMob: um anúncio ocasional em tela cheia entre partidas (nunca enquanto você joga) e um anúncio opcional que você pode assistir para ganhar mais dicas ou desfazer. Para exibir e medir anúncios e prevenir fraudes, o Google pode coletar e processar informações como o ID de publicidade do seu dispositivo, endereço IP, localização aproximada derivada do IP, informações do dispositivo e do app e como você interage com os anúncios. Saiba mais em <a href="https://policies.google.com/technologies/partner-sites">Como o Google usa informações de sites ou apps que usam seus serviços</a> e na <a href="https://policies.google.com/privacy">Política de Privacidade do Google</a>. No Espaço Econômico Europeu, no Reino Unido e na Suíça o jogo pede seu consentimento primeiro; você pode mudar sua escolha no jogo em <strong>Configurações → Opções de privacidade (exibido onde o consentimento é exigido)</strong>. No iPhone o jogo também pede permissão de rastreamento (App Tracking Transparency) antes dos anúncios; funciona igual se você recusar.'), ('Compras', 'No Android você pode comprar uma vez "Remover anúncios" pelo Google Play. O Google processa o pagamento; eu nunca vejo os dados do seu cartão. O jogo só sabe se você possui o item.'), ('Estatísticas de uso e relatórios de falhas', 'O jogo envia eventos anônimos ao Google Analytics para Firebase, como "partida concluída" com o modo, a fase, o resultado e as estrelas, "dica usada" e eventos técnicos de anúncios. Os relatórios de falhas vão para o Firebase Crashlytics. Eles são vinculados a um ID de instalação aleatório, não a você, e o ID de publicidade não é coletado para análise.'), ('iPhone', 'No iPhone o jogo usa os serviços da Apple em vez dos do Google Play descritos acima, e não tem compras no app. Se você estiver conectado ao Game Center, suas estrelas totais, suas melhores pontuações e as conquistas que você desbloqueia são enviadas ao Game Center da Apple. Quando o iCloud está ativado, seu progresso também é guardado no armazenamento chave-valor do iCloud, vinculado à sua Conta Apple, e volta nos seus outros dispositivos; eu não consigo ver. Os anúncios (Google AdMob), as estatísticas de uso e os relatórios de falhas funcionam como descrito acima.')])}

DATES = {"en": "Effective date", "tr": "Yürürlük tarihi", "es": "Fecha de entrada en vigor", "pt": "Data de vigência"}
GOOGLE_LABEL = {"en": "Google Privacy Policy", "tr": "Google Gizlilik Politikası",
                "es": "Política de Privacidad de Google", "pt": "Política de Privacidade do Google"}


def section(lang, copy):
    title, intro, progress_heading, progress, games, links_heading, links, changes_heading, changes = copy
    terms = gen_terms.T["h"][lang]
    contact_heading = gen_terms.SEC_TAIL[-1][0][lang]
    date = gen_terms.DATE_OWN[SLUG][lang]
    cloud, games, more = EXTRA[lang]
    progress = progress + " " + cloud
    extra = "".join(f"\n    <h3>{h}</h3>\n    <p>{p}</p>" for h, p in more)
    return f'''  <section id="{lang}" lang="{lang}">
    <h2>{title}</h2>
    <p class="meta">{DATES[lang]}: {date}</p>
    <p>{intro}</p>
    <h3>{progress_heading}</h3>
    <p>{progress}</p>
    <h3>Google Play Games</h3>
    <p>{games} <a href="{GOOGLE_PRIVACY}">{GOOGLE_LABEL[lang]}</a>.</p>{extra}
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
