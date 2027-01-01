# -*- coding: utf-8 -*-
"""Snugview gizlilik sayfasini (snugview/privacy.html) uretir; stil ve cokme/haklar/iletisim bolumleri Slinglings'ten alinir.
Uygulamaya ozgu bolumler asagida (koddan dogrulandi 29.12.2026: Analytics.kt, AdMobAds.kt, PlayBilling.kt, CastLink.kt, Access.kt).
iPhone bolumu 30.12.2026'da eklendi (NativeServices.swift). Calistir: py -3 tools/gen_privacy_snugview.py"""
import io, os, re, shutil

G = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = io.open(os.path.join(G, "slinglings", "privacy.html"), encoding="utf-8").read()

DATE = {"en": "1 January 2027", "tr": "1 Ocak 2027", "es": "1 de enero de 2027", "pt": "1 de janeiro de 2027"}
LABEL = {"en": ("Privacy Policy", "Effective date"), "tr": ("Gizlilik Politikası", "Yürürlük tarihi"),
         "es": ("Política de privacidad", "Fecha de entrada en vigor"), "pt": ("Política de Privacidade", "Data de vigência")}
CRASH_SWAP = {"en": ("the game", "the app"), "tr": ("Oyun", "Uygulama"), "es": ("el juego", "la app"), "pt": ("o jogo", "o app")}

P = {
    "en": [
        (None, 'Snugview ("the app") plays calm scenes such as a fireplace, an aquarium, a window or a seaside on your phone or your TV. It is made by Nesim Razon, an individual developer ("I", "me"). The app has no accounts and I do not sell any data.'),
        ("Stored on your phone", "Your settings, language and which scenes you have unlocked are stored on your phone. Uninstalling the app or clearing its data deletes them."),
        ("Watching on your TV (Google Cast)", "When you cast a scene, your phone uses Google Cast to tell your TV which video to play, and the TV downloads it from my media server on Amazon CloudFront (Amazon Web Services). As with any web request, Amazon receives the IP address of your home network and basic technical information about the request. The app may ask for permission to find devices on your local network; this is used only to find your TV. Google Cast is handled by Google under the <a href=\"https://policies.google.com/privacy\">Google Privacy Policy</a>. On Android the app can also find smart TVs without Google Cast on your local network (DLNA) when you open the TV list. The TV then downloads the video from the same server over an unencrypted (HTTP) connection, because many TVs do not accept encrypted ones; the request contains only which video is played, plus your IP address. The name and local address of the TV you used are kept only on your phone."),
        ("Ads (Google AdMob)", "Some scenes are locked. You can choose to watch an ad to open one for 24 hours. No ads are shown over the videos. To serve and measure ads and to prevent fraud, Google may collect and process information such as your device's advertising ID, IP address, approximate location derived from the IP address, device and app information, and how you interact with ads. Learn more in <a href=\"https://policies.google.com/technologies/partner-sites\">How Google uses information from sites or apps that use its services</a>. In the European Economic Area, the United Kingdom and Switzerland the app asks for your consent first; you can change your choice in <strong>Settings → Ad privacy choices (shown where consent is required)</strong>."),
        ("In-app purchase", "You can unlock all scenes with a one-time purchase. Payment is handled by Google Play; I do not receive your card or payment details."),
        ("Usage statistics (Google Analytics for Firebase)", "The app sends anonymous events such as which scene was opened, whether playing on a TV started, which theme you wanted on a TV that cannot show themes and technical ad events (for example that an ad failed to load). They are linked to a random installation ID, not to you."),
    ],
    "tr": [
        (None, 'Snugview ("uygulama") telefonunda veya televizyonunda şömine, akvaryum, pencere ve deniz kıyısı gibi sakin sahneler oynatır. Bağımsız geliştirici Nesim Razon ("ben") tarafından yapılmıştır. Uygulamada hesap yoktur ve hiçbir veri satmıyorum.'),
        ("Telefonunda saklananlar", "Ayarların, dil seçimin ve hangi sahneleri açtığın telefonunda saklanır. Uygulamayı kaldırmak ya da verilerini silmek bunları siler."),
        ("Televizyonda izleme (Google Cast)", "Bir sahneyi televizyona gönderdiğinde telefonun, hangi videonun oynatılacağını Google Cast ile televizyona bildirir; televizyon videoyu Amazon CloudFront (Amazon Web Services) üzerindeki medya sunucumdan indirir. Her web isteğinde olduğu gibi Amazon, ev ağının IP adresini ve istekle ilgili temel teknik bilgileri alır. Uygulama yerel ağındaki cihazları bulmak için izin isteyebilir; bu yalnız televizyonunu bulmak için kullanılır. Google Cast'i <a href=\"https://policies.google.com/privacy?hl=tr\">Google Gizlilik Politikası</a> kapsamında Google yürütür. Android'de uygulama, TV listesini açtığında yerel ağındaki Google Cast'siz akıllı televizyonları da bulabilir (DLNA). Bu durumda televizyon videoyu aynı sunucudan şifrelenmemiş (HTTP) bağlantıyla indirir, çünkü pek çok televizyon şifreli bağlantıyı kabul etmez; istekte yalnız hangi videonun oynatıldığı ve IP adresin bulunur. Kullandığın televizyonun adı ve yerel adresi yalnız telefonunda tutulur."),
        ("Reklamlar (Google AdMob)", "Bazı sahneler kilitlidir. Birini 24 saatliğine açmak için reklam izlemeyi seçebilirsin. Videoların üzerinde reklam gösterilmez. Reklamları sunmak, ölçmek ve dolandırıcılığı önlemek için Google, cihazının reklam kimliği, IP adresi, IP adresinden çıkarılan yaklaşık konum, cihaz ve uygulama bilgileri ile reklamlarla etkileşimin gibi bilgileri toplayıp işleyebilir. Ayrıntılar: <a href=\"https://policies.google.com/technologies/partner-sites?hl=tr\">Google, hizmetlerini kullanan sitelerden veya uygulamalardan gelen bilgileri nasıl kullanır</a>. Avrupa Ekonomik Alanı, Birleşik Krallık ve İsviçre'de uygulama önce iznini ister; seçimini <strong>Ayarlar → Reklam gizlilik seçimleri (izin gereken yerlerde görünür)</strong> bölümünden değiştirebilirsin."),
        ("Uygulama içi satın alma", "Tüm sahneleri tek seferlik bir satın almayla açabilirsin. Ödemeyi Google Play yürütür; kart ya da ödeme bilgilerin bana ulaşmaz."),
        ("Kullanım istatistikleri (Google Analytics for Firebase)", "Uygulama hangi sahnenin açıldığı, televizyona yayının başlayıp başlamadığı, tema gösteremeyen bir televizyonda hangi temayı istediğin ve teknik reklam olayları (örneğin bir reklamın yüklenemediği) gibi anonim olaylar gönderir. Olaylar sana değil, rastgele bir kurulum kimliğine bağlıdır."),
    ],
    "es": [
        (None, "Snugview («la app») reproduce escenas tranquilas, como una chimenea, un acuario, una ventana o la orilla del mar, en tu teléfono o en tu televisor. La ha creado Nesim Razon, desarrollador independiente. La app no tiene cuentas y no vendo ningún dato."),
        ("Lo que se guarda en tu teléfono", "Tus ajustes, el idioma y las escenas que has desbloqueado se guardan en tu teléfono. Desinstalar la app o borrar sus datos los elimina."),
        ("Ver en el televisor (Google Cast)", "Cuando envías una escena al televisor, tu teléfono usa Google Cast para indicarle qué vídeo reproducir, y el televisor lo descarga de mi servidor multimedia en Amazon CloudFront (Amazon Web Services). Como en cualquier petición web, Amazon recibe la dirección IP de tu red doméstica y datos técnicos básicos de la petición. La app puede pedir permiso para buscar dispositivos en tu red local; solo se usa para encontrar tu televisor. Google gestiona Google Cast según la <a href=\"https://policies.google.com/privacy?hl=es\">Política de Privacidad de Google</a>. En Android, al abrir la lista de televisores la app también puede encontrar en tu red local Smart TV sin Google Cast (DLNA). En ese caso el televisor descarga el vídeo del mismo servidor por una conexión sin cifrar (HTTP), porque muchos televisores no aceptan conexiones cifradas; la petición solo indica qué vídeo se reproduce, además de tu dirección IP. El nombre y la dirección local del televisor usado se guardan únicamente en tu teléfono."),
        ("Anuncios (Google AdMob)", "Algunas escenas están bloqueadas. Puedes decidir ver un anuncio para abrir una durante 24 horas. No se muestran anuncios sobre los vídeos. Para mostrar y medir anuncios y prevenir el fraude, Google puede recopilar y tratar información como el ID de publicidad, la dirección IP, la ubicación aproximada derivada de la IP, datos del dispositivo y de la app, y tu interacción con los anuncios. Más información: <a href=\"https://policies.google.com/technologies/partner-sites?hl=es\">Cómo utiliza Google la información de sitios web o aplicaciones que utilizan sus servicios</a>. En el Espacio Económico Europeo, el Reino Unido y Suiza la app pide antes tu consentimiento; puedes cambiarlo en <strong>Ajustes → Opciones de privacidad de anuncios (aparece donde se requiere consentimiento)</strong>."),
        ("Compra dentro de la app", "Puedes desbloquear todas las escenas con una compra única. Google Play gestiona el pago; yo no recibo los datos de tu tarjeta ni de pago."),
        ("Estadísticas de uso (Google Analytics para Firebase)", "La app envía eventos anónimos, como qué escena se abrió, si empezó la reproducción en el televisor, qué tema querías en un televisor que no puede mostrar temas y eventos técnicos de anuncios (por ejemplo, que un anuncio no se pudo cargar). Se vinculan a un ID de instalación aleatorio, no a ti."),
    ],
    "pt": [
        (None, 'Snugview ("o app") reproduz cenas tranquilas, como lareira, aquário, janela ou beira-mar, no seu celular ou na sua TV. Foi criado por Nesim Razon, desenvolvedor independente. O app não tem contas e eu não vendo nenhum dado.'),
        ("O que fica no seu celular", "Suas configurações, o idioma e as cenas que você desbloqueou ficam no seu celular. Desinstalar o app ou apagar seus dados remove essas informações."),
        ("Assistir na TV (Google Cast)", "Quando você envia uma cena para a TV, o celular usa o Google Cast para informar qual vídeo reproduzir, e a TV o baixa do meu servidor de mídia no Amazon CloudFront (Amazon Web Services). Como em qualquer pedido na web, a Amazon recebe o endereço IP da sua rede doméstica e dados técnicos básicos do pedido. O app pode pedir permissão para encontrar dispositivos na rede local; isso é usado apenas para achar sua TV. O Google Cast é tratado pelo Google conforme a <a href=\"https://policies.google.com/privacy?hl=pt-BR\">Política de Privacidade do Google</a>. No Android, ao abrir a lista de TVs o app também pode encontrar na rede local Smart TVs sem Google Cast (DLNA). Nesse caso a TV baixa o vídeo do mesmo servidor por uma conexão sem criptografia (HTTP), porque muitas TVs não aceitam conexões criptografadas; o pedido informa apenas qual vídeo é reproduzido, além do seu endereço IP. O nome e o endereço local da TV usada ficam somente no seu celular."),
        ("Anúncios (Google AdMob)", "Algumas cenas ficam bloqueadas. Você pode escolher assistir a um anúncio para abrir uma delas por 24 horas. Não há anúncios sobre os vídeos. Para exibir e medir anúncios e evitar fraudes, o Google pode coletar e processar informações como o ID de publicidade, o endereço IP, a localização aproximada obtida do IP, dados do aparelho e do app e sua interação com os anúncios. Saiba mais em <a href=\"https://policies.google.com/technologies/partner-sites?hl=pt-BR\">Como o Google usa informações de sites ou apps que utilizam nossos serviços</a>. No Espaço Econômico Europeu, no Reino Unido e na Suíça o app pede seu consentimento antes; você pode mudar a escolha em <strong>Ajustes → Opções de privacidade de anúncios (aparece onde o consentimento é exigido)</strong>."),
        ("Compra no app", "Você pode desbloquear todas as cenas com uma compra única. O pagamento é feito pelo Google Play; eu não recebo os dados do seu cartão ou pagamento."),
        ("Estatísticas de uso (Google Analytics para Firebase)", "O app envia eventos anônimos, como qual cena foi aberta, se a reprodução na TV começou, qual tema você queria em uma TV que não mostra temas e eventos técnicos de anúncios (por exemplo, que um anúncio não pôde ser carregado). Eles ficam ligados a um ID de instalação aleatório, não a você."),
    ],
}

IPHONE = {
    "en": ("On iPhone", "The iPhone version has no Google Cast and no in-app purchase: you unlock scenes by watching an ad, and you watch on a TV with Apple AirPlay. Before ads are requested, iOS asks whether the app may track you (App Tracking Transparency). If you allow it, Google may use your device's advertising identifier to show more relevant ads; if you don't, it isn't used and the app works the same. You can change this in Settings &gt; Privacy &amp; Security &gt; Tracking. Usage statistics and crash reports are collected with Google Firebase without the advertising identifier."),
    "tr": ("iPhone'da", "iPhone sürümünde Google Cast ve uygulama içi satın alma yoktur: sahneler reklam izleyerek açılır, televizyonda izlemek için Apple AirPlay kullanılır. Reklam istenmeden önce iOS, uygulamanın seni takip edip edemeyeceğini sorar (App Tracking Transparency). İzin verirsen Google daha uygun reklamlar göstermek için cihazının reklam kimliğini kullanabilir; vermezsen kullanılmaz ve uygulama aynı şekilde çalışır. Bunu Ayarlar &gt; Gizlilik ve Güvenlik &gt; İzleme bölümünden değiştirebilirsin. Kullanım istatistikleri ve çökme raporları, reklam kimliği olmadan Google Firebase ile toplanır."),
    "es": ("En iPhone", "La versión para iPhone no tiene Google Cast ni compras dentro de la app: las escenas se desbloquean viendo un anuncio y se ven en el televisor con Apple AirPlay. Antes de pedir anuncios, iOS pregunta si la app puede rastrearte (App Tracking Transparency). Si lo permites, Google puede usar el identificador de publicidad de tu dispositivo para mostrar anuncios más relevantes; si no, no se usa y la app funciona igual. Puedes cambiarlo en Ajustes &gt; Privacidad y seguridad &gt; Rastreo. Las estadísticas de uso y los informes de fallos se recogen con Google Firebase sin el identificador de publicidad."),
    "pt": ("No iPhone", "A versão para iPhone não tem Google Cast nem compra no app: as cenas são desbloqueadas assistindo a um anúncio e, para ver na TV, usa-se o Apple AirPlay. Antes de pedir anúncios, o iOS pergunta se o app pode rastrear você (App Tracking Transparency). Se você permitir, o Google pode usar o identificador de publicidade do aparelho para mostrar anúncios mais relevantes; caso contrário, ele não é usado e o app funciona da mesma forma. Você pode mudar isso em Ajustes &gt; Privacidade e Segurança &gt; Rastreamento. Estatísticas de uso e relatórios de falhas são coletados com o Google Firebase sem o identificador de publicidade."),
}


def section(lang, old):
    parts = re.split(r"(?=<h3>)", old)
    assert len(parts) == 10, (lang, len(parts))
    crash, kids, rights, contact = parts[6:]
    a, b = CRASH_SWAP[lang]
    tail = crash + kids
    tail = tail.replace(a, b).replace(a.capitalize(), b.capitalize())
    tail = tail.replace("La app no está dirigido", "La app no está dirigida")  # cinsiyet uyumu
    head = '<section id="%s" lang="%s">\n    <h2>%s</h2>\n    <p class="meta">%s: %s</p>\n' % (lang, lang, LABEL[lang][0], LABEL[lang][1], DATE[lang])
    body = "".join(("    <h3>%s</h3>\n" % h if h else "") + "    <p>%s</p>\n" % t for h, t in P[lang] + [IPHONE[lang]])
    return head + body + "    " + tail + rights + contact


head = src[:src.index('<section id="en"')]
out = head.replace("Slinglings", "Snugview").replace(
    "--bg:#1B2540; --card:#27345A; --text:#F6F1E6; --dim:#D9DFF0; --accent:#FFD84D; --link:#9CC3FF;",
    "--bg:#17110D; --card:#2A1D15; --text:#F7EBDD; --dim:#E0CDBA; --accent:#FFC25C; --link:#FFB27A;")
for lang in ("en", "tr", "es", "pt"):
    a = src.index('<section id="%s"' % lang)
    b = src.index("</section>", a)
    out += section(lang, src[a:b]) + "</section>\n\n  "
out = out.rstrip() + src[src.rindex("</section>") + len("</section>"):]
# Uygulama iki platformda: cokme metni ve aciklama yalniz Android demesin.
for a, b in (("Android and app version", "operating system and app version"), ("Android ve uygulama sürümü", "işletim sistemi ve uygulama sürümü"),
             ("versión de Android y de la app", "versión del sistema y de la app"), ("versão do Android e do app", "versão do sistema e do app"),
             ("what data the Android app uses", "what data the app uses")):
    out = out.replace(a, b)
out = re.sub(r'<img src="icon.png"[^>]*>', "", out)  # magaza simgesi hazir olunca eklenir
dst = os.path.join(G, "snugview")
os.makedirs(dst, exist_ok=True)
io.open(os.path.join(dst, "privacy.html"), "w", encoding="utf-8", newline="\n").write(out)
for m in re.finditer(r"slingling|\bthe game\b|\boyun|\bjuego|\bjogo", out, flags=re.I):
    print("UYARI:", out[max(0, m.start() - 70):m.end() + 50].replace("\n", " "))
print("ok", len(out))
