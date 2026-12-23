# -*- coding: utf-8 -*-
"""Castlelings gizlilik (castlelings/privacy.html) ve kullanim sartlari (terms.html) sayfalari.
Koddan dogrulandi 23.12.2026: Progress.kt, Services.kt (reklam kurali), Game.kt (match_end / hint_used), analytics/Analytics.kt,
ads/AdMobAds.kt, games/PlayGamesHub.kt, billing/PlayBilling.kt, AndroidManifest.xml (allowBackup=false), iosApp + IosServices.kt.
Simge castlelings/icon.png (uygulama baslatici simgesi). Stil tablelings/privacy.html'den, renkler oyunun.
Calistir: py -3 -X utf8 tools/gen_privacy_castlelings.py   Yururluk tarihi yayin gununde gen_terms.DATE_OWN'da guncellenir."""
import re
from pathlib import Path

import gen_terms
from inject_cf_beacon import inject
from seo_fix import fix

ROOT = Path(__file__).resolve().parents[1]
SLUG = "castlelings"
LANGS = ("en", "tr", "es", "pt")
THEME = "--bg:#180F29; --card:#2B1D45; --text:#FFF4DC; --dim:#DCD0EA; --accent:#F5C869; --link:#6FE0E0;"
MAIL = f'<a href="mailto:{gen_terms.MAIL}">{gen_terms.MAIL}</a>'
GOOGLE = "https://policies.google.com/privacy"
PARTNER = "https://policies.google.com/technologies/partner-sites"

TITLE = {"en": "Privacy Policy", "tr": "Gizlilik Politikası", "es": "Política de privacidad", "pt": "Política de Privacidade"}
EFFECTIVE = {"en": "Effective date", "tr": "Yürürlük tarihi", "es": "Fecha de entrada en vigor", "pt": "Data de vigência"}

# Her dil: giris + (baslik, paragraf) listesi. Sira butun dillerde ayni.
TEXT = {
    "en": (
        'Castlelings ("the game") is a dots and boxes game: draw lines, close boxes and win houses against plush rivals in five worlds, solve a new puzzle every day or play a friend on the same phone. It is made by Nesim Razon, an independent developer ("I", "me"). The game has no accounts of its own, I do not sell any data and I do not run servers for the game.',
        [
            ("Your game and progress", "Your adventure stars, match statistics, records, daily puzzle streak, remaining hints and undos, whether you have seen the lesson and your settings (sound, music, vibration, reduced motion, language) are stored on your phone. The Android version is excluded from Android's automatic backup. \"Reset progress\" in Settings erases your progress and statistics and keeps your settings. Uninstalling the game or clearing its data deletes what is on the phone."),
            ("Ads (Google AdMob)", f'The game is free and shows ads from Google AdMob: an occasional full-screen ad between matches (never during a match, the lesson, the daily puzzle or a two-player game) and an optional ad you can choose to watch for more hints or undos. To show and measure ads and to prevent fraud, Google may collect and process information such as your device\'s advertising ID, IP address, approximate location derived from the IP address, device and app information and how you interact with ads. See <a href="{PARTNER}">how Google uses information from apps that use its services</a> and the <a href="{GOOGLE}">Google Privacy Policy</a>. In the European Economic Area, the United Kingdom and Switzerland the game asks for your consent first, and you can change your choice later under <strong>Settings → Privacy options</strong> (shown where consent is required).'),
            ("Google Play Games (Android)", f'If you are signed in to Google Play Games, the game sends your total stars, the achievements you unlock and a copy of your progress to Google, so that the leaderboard, achievements and cloud save work and you can continue on another phone. Other players may see your leaderboard result under your Play Games name. I cannot see your cloud save. "Reset progress" also resets it; results already sent to the leaderboard stay there. If you are not signed in, none of this is sent. Google handles this data under its <a href="{GOOGLE}">Privacy Policy</a>.'),
            ("Purchases (Android)", 'You can buy "Remove ads" once. Google Play handles the payment and I never receive your card details; the game only learns whether you own it. Optional ads that give hints stay available.'),
            ("Usage statistics and crash reports", "The game sends anonymous events to Google Analytics for Firebase, such as \"match finished\" (mode, level, result, stars and whether help was used), \"hint used\" and technical ad events. If the game crashes, Firebase Crashlytics sends a report with the error, device model and system and app version. Both are linked to a random installation ID, not to your name, and the advertising ID is not collected for statistics."),
            ("My other games (Android)", "The game downloads the list of my other games and their icons from my website, nesimapps.com. As with any web request, the hosting provider receives your IP address. Tapping a game opens its Google Play page with a tag saying you came from Castlelings."),
            ("iPhone and iPad", "The Apple version has no in-app purchases and no list of other games. Instead of Google Play Games it uses Game Center for the leaderboard and achievements and, when iCloud is on, your own iCloud storage for your progress. Before showing personalised ads it asks for Apple's tracking permission; the game works the same if you decline. Ads, statistics and crash reports work as described above."),
            ("Children", "The game is not directed to children under 13 and I do not knowingly collect personal information from children. Ads are limited to content suitable for general audiences (maximum rating PG)."),
            ("Your rights and changes", "Depending on where you live (for example under the GDPR, Brazil's LGPD or Turkey's KVKK) you may have rights over your personal data. I hold no personal data about you; for data processed by Google or Apple you can use their privacy tools, and you can reset or delete the advertising ID in your phone's settings. If this policy changes, the new version is published on this page with a new effective date."),
        ],
        "Contact",
    ),
    "tr": (
        'Castlelings ("oyun") bir kutu kapmaca oyunudur: çizgi çek, kutuları kapat, beş dünyada peluş rakiplere karşı evleri kazan, her gün yeni bir bulmaca çöz ya da aynı telefonda bir arkadaşınla oyna. Bağımsız geliştirici Nesim Razon ("ben") tarafından yapılmıştır. Oyunun kendi hesap sistemi yoktur; hiçbir veriyi satmam ve oyun için sunucu işletmem.',
        [
            ("Oyunun ve ilerlemen", "Macera yıldızların, maç istatistiklerin, rekorun, günlük bulmaca serin, kalan ipucu ve geri alma hakların, dersi görüp görmediğin ve ayarların (ses, müzik, titreşim, hareketi azaltma, dil) telefonunda saklanır. Android sürümü Android'in otomatik yedeklemesine dahil edilmez. Ayarlar'daki \"İlerlemeyi sıfırla\" ilerlemeni ve istatistiklerini siler, ayarlarını korur. Oyunu kaldırmak veya verilerini temizlemek telefondakileri siler."),
            ("Reklamlar (Google AdMob)", f'Oyun ücretsizdir ve Google AdMob reklamları gösterir: maçlar arasında ara sıra tam ekran bir reklam (maç sırasında, derste, günlük bulmacada ve iki kişilik oyunda asla) ve ek ipucu ya da geri alma hakkı için izlemeyi seçebileceğin isteğe bağlı bir reklam. Reklamları göstermek, ölçmek ve sahtekârlığı önlemek için Google cihazının reklam kimliği, IP adresi, IP adresinden türetilen yaklaşık konum, cihaz ve uygulama bilgileri ve reklamlarla etkileşimin gibi bilgileri toplayıp işleyebilir. Ayrıntılar: <a href="{PARTNER}">Google, hizmetlerini kullanan uygulamalardaki bilgileri nasıl kullanır</a> ve <a href="{GOOGLE}">Google Gizlilik Politikası</a>. Avrupa Ekonomik Alanı, Birleşik Krallık ve İsviçre\'de oyun önce onayını ister; seçimini sonradan <strong>Ayarlar → Gizlilik seçenekleri</strong> bölümünden değiştirebilirsin (onay gereken yerlerde görünür).'),
            ("Google Play Games (Android)", f'Google Play Games\'te oturum açıksa oyun, liderlik tablosu, başarımlar ve bulut kaydı çalışsın ve başka bir telefonda devam edebilesin diye toplam yıldızını, açtığın başarımları ve ilerlemenin bir kopyasını Google\'a gönderir. Diğer oyuncular tablodaki sonucunu Play Games adınla görebilir. Bulut kaydını ben göremem. "İlerlemeyi sıfırla" onu da sıfırlar; tabloya gönderilmiş sonuçlar orada kalır. Oturum açık değilse bunların hiçbiri gönderilmez. Google bu veriyi <a href="{GOOGLE}">Gizlilik Politikası</a> kapsamında işler.'),
            ("Satın alma (Android)", '"Reklamsız" bir kez satın alınabilir. Ödemeyi Google Play işler, kart bilgilerin bana hiç ulaşmaz; oyun yalnız ürüne sahip olup olmadığını öğrenir. İpucu veren isteğe bağlı reklamlar kullanılabilir kalır.'),
            ("Kullanım istatistikleri ve çökme raporları", "Oyun Google Analytics for Firebase'e \"maç bitti\" (mod, bölüm, sonuç, yıldız ve yardım kullanılıp kullanılmadığı), \"ipucu kullanıldı\" ve teknik reklam olayları gibi anonim olaylar gönderir. Oyun çökerse Firebase Crashlytics hatayı, cihaz modelini, sistem ve uygulama sürümünü içeren bir rapor gönderir. İkisi de adına değil rastgele bir kurulum kimliğine bağlıdır ve reklam kimliği istatistik için toplanmaz."),
            ("Diğer oyunlarım (Android)", "Oyun, diğer oyunlarımın listesini ve simgelerini sitem nesimapps.com'dan indirir. Her web isteğinde olduğu gibi barındırma sağlayıcısı IP adresini alır. Bir oyuna dokunmak, Castlelings'ten geldiğini belirten bir etiketle onun Google Play sayfasını açar."),
            ("iPhone ve iPad", "Apple sürümünde uygulama içi satın alma ve diğer oyunlar listesi yoktur. Google Play Games yerine liderlik tablosu ve başarımlar için Game Center'ı, iCloud açıksa ilerlemen için kendi iCloud alanını kullanır. Kişiselleştirilmiş reklamdan önce Apple'ın izleme iznini sorar; izin vermezsen oyun aynı çalışır. Reklamlar, istatistikler ve çökme raporları yukarıda anlatıldığı gibidir."),
            ("Çocuklar", "Oyun 13 yaşından küçük çocuklara yönelik değildir ve çocuklardan bilerek kişisel bilgi toplamam. Reklamlar genel izleyiciye uygun içerikle sınırlıdır (en fazla PG)."),
            ("Hakların ve değişiklikler", "Yaşadığın yere göre (örneğin KVKK, GDPR veya Brezilya'nın LGPD'si) kişisel verilerin üzerinde hakların olabilir. Bende sana ait kişisel veri yoktur; Google ya da Apple'ın işlediği veriler için onların gizlilik araçlarını kullanabilir, reklam kimliğini telefonunun ayarlarından sıfırlayabilir veya silebilirsin. Bu politika değişirse yeni sürüm, yeni yürürlük tarihiyle bu sayfada yayımlanır."),
        ],
        "İletişim",
    ),
    "es": (
        'Castlelings («el juego») es un juego de puntos y cajas: traza líneas, cierra cajas y gana casas contra rivales de peluche en cinco mundos, resuelve un puzle nuevo cada día o juega con un amigo en el mismo teléfono. Lo ha creado Nesim Razon, desarrollador independiente («yo»). El juego no tiene cuentas propias, no vendo ningún dato y no gestiono servidores para el juego.',
        [
            ("Tu partida y tu progreso", "Tus estrellas de la aventura, las estadísticas de partidas, tu récord, la racha del puzle diario, las pistas y deshacer que te quedan, si ya has visto la lección y tus ajustes (sonido, música, vibración, movimiento reducido, idioma) se guardan en tu teléfono. La versión de Android queda fuera de la copia de seguridad automática de Android. «Reiniciar progreso» en Ajustes borra tu progreso y estadísticas y conserva tus ajustes. Desinstalar el juego o borrar sus datos elimina lo que hay en el teléfono."),
            ("Anuncios (Google AdMob)", f'El juego es gratuito y muestra anuncios de Google AdMob: un anuncio ocasional a pantalla completa entre partidas (nunca durante una partida, la lección, el puzle diario o una partida de dos jugadores) y un anuncio opcional que puedes ver para conseguir más pistas o deshacer. Para mostrar y medir anuncios y prevenir el fraude, Google puede recopilar y procesar información como el ID de publicidad del dispositivo, la dirección IP, la ubicación aproximada derivada de la IP, datos del dispositivo y de la app y cómo interactúas con los anuncios. Consulta <a href="{PARTNER}">cómo usa Google la información de las apps que usan sus servicios</a> y la <a href="{GOOGLE}">Política de Privacidad de Google</a>. En el Espacio Económico Europeo, el Reino Unido y Suiza el juego pide antes tu consentimiento, y puedes cambiar tu elección en <strong>Ajustes → Opciones de privacidad</strong> (visible donde se requiere consentimiento).'),
            ("Google Play Juegos (Android)", f'Si has iniciado sesión en Google Play Juegos, el juego envía a Google tus estrellas totales, los logros que desbloqueas y una copia de tu progreso para que funcionen la clasificación, los logros y el guardado en la nube y puedas continuar en otro teléfono. Otros jugadores pueden ver tu resultado con tu nombre de Play Juegos. Yo no puedo ver tu partida guardada. «Reiniciar progreso» también la reinicia; los resultados ya enviados a la clasificación permanecen. Si no has iniciado sesión, nada de esto se envía. Google trata estos datos según su <a href="{GOOGLE}">Política de Privacidad</a>.'),
            ("Compras (Android)", "Puedes comprar «Sin anuncios» una sola vez. Google Play gestiona el pago y yo nunca recibo los datos de tu tarjeta; el juego solo sabe si lo tienes. Los anuncios opcionales que dan pistas siguen disponibles."),
            ("Estadísticas de uso e informes de fallos", "El juego envía eventos anónimos a Google Analytics para Firebase, como «partida terminada» (modo, nivel, resultado, estrellas y si se usó ayuda), «pista usada» y eventos técnicos de anuncios. Si el juego falla, Firebase Crashlytics envía un informe con el error, el modelo del dispositivo y la versión del sistema y de la app. Ambos están vinculados a un ID de instalación aleatorio, no a tu nombre, y el ID de publicidad no se recopila para estadísticas."),
            ("Mis otros juegos (Android)", "El juego descarga la lista de mis otros juegos y sus iconos desde mi sitio web, nesimapps.com. Como en cualquier petición web, el proveedor de alojamiento recibe tu dirección IP. Al tocar un juego se abre su página de Google Play con una etiqueta que indica que llegas desde Castlelings."),
            ("iPhone y iPad", "La versión de Apple no tiene compras dentro de la app ni lista de otros juegos. En lugar de Google Play Juegos usa Game Center para la clasificación y los logros y, si iCloud está activado, tu propio espacio de iCloud para tu progreso. Antes de mostrar anuncios personalizados pide el permiso de seguimiento de Apple; el juego funciona igual si lo rechazas. Los anuncios, las estadísticas y los informes de fallos funcionan como se describe arriba."),
            ("Menores", "El juego no está dirigido a menores de 13 años y no recopilo a sabiendas información personal de menores. Los anuncios se limitan a contenido apto para todos los públicos (clasificación máxima PG)."),
            ("Tus derechos y cambios", "Según dónde vivas (por ejemplo, con el RGPD, la LGPD de Brasil o la KVKK de Turquía) puedes tener derechos sobre tus datos personales. Yo no guardo datos personales tuyos; para los datos que tratan Google o Apple puedes usar sus herramientas de privacidad, y puedes restablecer o eliminar el ID de publicidad en los ajustes del teléfono. Si esta política cambia, la nueva versión se publicará en esta página con una nueva fecha de entrada en vigor."),
        ],
        "Contacto",
    ),
    "pt": (
        'Castlelings ("o jogo") é um jogo de pontos e caixas: trace linhas, feche caixas e ganhe casas contra rivais de pelúcia em cinco mundos, resolva um desafio novo todo dia ou jogue com um amigo no mesmo celular. Foi criado por Nesim Razon, desenvolvedor independente ("eu"). O jogo não tem contas próprias, eu não vendo nenhum dado e não mantenho servidores para o jogo.',
        [
            ("Seu jogo e seu progresso", "Suas estrelas da aventura, as estatísticas das partidas, seu recorde, a sequência do desafio diário, as dicas e os desfazer restantes, se você já viu a lição e suas configurações (som, música, vibração, redução de movimento, idioma) ficam no seu celular. A versão Android fica fora do backup automático do Android. \"Redefinir progresso\" nas Configurações apaga seu progresso e estatísticas e mantém suas preferências. Desinstalar o jogo ou limpar seus dados apaga o que está no celular."),
            ("Anúncios (Google AdMob)", f'O jogo é gratuito e mostra anúncios do Google AdMob: um anúncio ocasional em tela cheia entre partidas (nunca durante uma partida, a lição, o desafio diário ou um jogo para dois) e um anúncio opcional que você pode assistir para ganhar mais dicas ou desfazer. Para exibir e medir anúncios e prevenir fraudes, o Google pode coletar e processar informações como o ID de publicidade do aparelho, endereço IP, localização aproximada derivada do IP, dados do aparelho e do app e como você interage com os anúncios. Veja <a href="{PARTNER}">como o Google usa informações de apps que usam seus serviços</a> e a <a href="{GOOGLE}">Política de Privacidade do Google</a>. No Espaço Econômico Europeu, no Reino Unido e na Suíça o jogo pede antes o seu consentimento, e você pode mudar sua escolha em <strong>Configurações → Opções de privacidade</strong> (exibido onde o consentimento é exigido).'),
            ("Google Play Games (Android)", f'Se você estiver conectado ao Google Play Games, o jogo envia ao Google suas estrelas totais, as conquistas que você desbloqueia e uma cópia do seu progresso para que o placar, as conquistas e o salvamento na nuvem funcionem e você continue em outro celular. Outros jogadores podem ver seu resultado com seu nome do Play Games. Eu não consigo ver seu jogo salvo. "Redefinir progresso" também o redefine; os resultados já enviados ao placar permanecem. Sem estar conectado, nada disso é enviado. O Google trata esses dados conforme a sua <a href="{GOOGLE}">Política de Privacidade</a>.'),
            ("Compras (Android)", 'Você pode comprar "Sem anúncios" uma única vez. O Google Play processa o pagamento e eu nunca recebo os dados do seu cartão; o jogo só sabe se você tem o item. Os anúncios opcionais que dão dicas continuam disponíveis.'),
            ("Estatísticas de uso e relatórios de falhas", "O jogo envia eventos anônimos ao Google Analytics para Firebase, como \"partida concluída\" (modo, fase, resultado, estrelas e se houve ajuda), \"dica usada\" e eventos técnicos de anúncios. Se o jogo falhar, o Firebase Crashlytics envia um relatório com o erro, o modelo do aparelho e a versão do sistema e do app. Ambos são vinculados a um ID de instalação aleatório, não ao seu nome, e o ID de publicidade não é coletado para estatísticas."),
            ("Meus outros jogos (Android)", "O jogo baixa a lista dos meus outros jogos e seus ícones do meu site, nesimapps.com. Como em qualquer pedido na web, o provedor de hospedagem recebe seu endereço IP. Tocar em um jogo abre a página dele no Google Play com uma etiqueta indicando que você veio do Castlelings."),
            ("iPhone e iPad", "A versão da Apple não tem compras no app nem lista de outros jogos. No lugar do Google Play Games usa o Game Center para o placar e as conquistas e, com o iCloud ativado, o seu próprio espaço no iCloud para o progresso. Antes de mostrar anúncios personalizados pede a permissão de rastreamento da Apple; o jogo funciona igual se você recusar. Anúncios, estatísticas e relatórios de falhas funcionam como descrito acima."),
            ("Crianças", "O jogo não é direcionado a menores de 13 anos e não coleto intencionalmente informações pessoais de crianças. Os anúncios se limitam a conteúdo adequado ao público geral (classificação máxima PG)."),
            ("Seus direitos e alterações", "Dependendo de onde você mora (por exemplo, pela LGPD, pelo RGPD ou pela KVKK da Turquia), você pode ter direitos sobre seus dados pessoais. Eu não guardo dados pessoais seus; para os dados tratados pelo Google ou pela Apple você pode usar as ferramentas de privacidade deles, e pode redefinir ou excluir o ID de publicidade nas configurações do celular. Se esta política mudar, a nova versão será publicada nesta página com uma nova data de vigência."),
        ],
        "Contato",
    ),
}


def section(lang):
    intro, parts, contact = TEXT[lang]
    body = "\n".join(f"    <h3>{head}</h3>\n    <p>{text}</p>" for head, text in parts)
    return f'''  <section id="{lang}" lang="{lang}">
    <h2>{TITLE[lang]}</h2>
    <p class="meta">{EFFECTIVE[lang]}: {gen_terms.DATE_OWN[SLUG][lang]}</p>
    <p>{intro}</p>
{body}
    <h3>{contact}</h3>
    <p>Nesim Razon · {MAIL}</p>
    <p><a href="terms.html#{lang}">{gen_terms.T["h"][lang]}</a></p>
  </section>'''


def main():
    assert len({len(TEXT[lang][1]) for lang in LANGS}) == 1
    template = (ROOT / "tablelings" / "privacy.html").read_text(encoding="utf-8")
    style = re.search(r"<style>.*?</style>", template, flags=re.S).group()
    style, count = re.subn(r"--bg:[^}]*?--link:#[0-9A-Fa-f]+;", THEME, style)
    assert count == 1
    navigation = "\n".join(f'    <a href="#{lang}">{gen_terms.LANG_NAMES[lang]}</a>' for lang in LANGS)
    page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Castlelings – Privacy Policy</title>
<link rel="icon" href="icon.png">
{style}
</head>
<body>
<main>
  <div class="brand"><img src="icon.png" alt="Castlelings"><div><h1>Castlelings</h1>
  <p class="meta" style="margin:0">{" · ".join(TITLE[lang] for lang in LANGS)}</p></div></div>
  <nav>
{navigation}
  </nav>

''' + "\n".join(section(lang) for lang in LANGS) + '''
</main>
</body>
</html>
'''
    (ROOT / SLUG / "privacy.html").write_text(page, encoding="utf-8", newline="\n")
    gen_terms.build(SLUG, gen_terms.APPS[SLUG])
    for name in ("privacy.html", "terms.html"):
        fix(str(ROOT / SLUG / name))
        inject(ROOT / SLUG / name)


if __name__ == "__main__":
    main()
