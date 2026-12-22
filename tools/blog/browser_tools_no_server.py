# -*- coding: utf-8 -*-
# Yazi: tamamen tarayicida calisan 10 gelistirici araci. Kaynak: tools/gen_devtools.py (10 arac, 4 dil), devtools/assets/ (dis istek yok),
# Referans/site_notlari.md bolum 12, Trello karti (88 sayfa gezintisi, 689 istek, hepsi ayni kaynak).
_D = "https://nesimapps.com/"


def _links(lang):
    pre = {"en": "blog", "tr": "tr/yazilar", "es": "es/blog", "pt": "pt/blog"}[lang]
    rows = {
        "en": [("Big numbers and JSON.parse", "json-parse-silently-changes-big-numbers-why-i-wrote-a-strict-parser"), ("The regular expression that froze a 10 MB page", "a-regex-froze-my-10-mb-json-page-the-editor-was-innocent"), ("Turkish letters and emoji in QR codes", "why-turkish-letters-and-emoji-break-qr-codes-and-the-utf-8-fix"), ("UUID v4 or v7", "uuid-v4-or-v7-how-to-read-the-creation-time-from-a-guid"), ("Writing a Myers diff", "writing-myers-diff-from-scratch-blank-lines-and-random-tests"), ("Cron and daylight saving", "cron-weekday-numbers-unix-vs-quartz-and-daylight-saving")],
        "tr": [("Büyük sayılar ve JSON.parse", "json-parse-buyuk-sayilari-sessizce-bozar-kati-ayristirici-neden"), ("10 MB'lık sayfayı donduran düzenli ifade", "10-mb-json-sayfayi-donduran-duzenli-ifade-editor-suclu-degildi"), ("QR kodda Türkçe karakter ve emoji", "qr-kodda-turkce-karakter-ve-emoji-neden-bozuluyor-utf-8-cozumu"), ("UUID v4 mü v7 mi", "uuid-v4-mu-v7-mi-guid-icinden-olusturulma-zamani-nasil-okunur"), ("Myers diff yazmak", "sifirdan-myers-diff-yazmak-bos-satirlar-ve-rastgele-testler"), ("Cron ve yaz saati", "cron-hafta-gunu-numaralari-unix-quartz-ve-yaz-saati")],
        "es": [("Números grandes y JSON.parse", "json-parse-cambia-en-silencio-los-numeros-grandes-por-que-escribi-un-parser-estricto"), ("La expresión regular que congelaba la página", "una-expresion-regular-congelaba-mi-pagina-json-de-10-mb-el-editor-era-inocente"), ("Letras turcas y emojis en códigos QR", "por-que-las-letras-turcas-y-los-emojis-rompen-los-codigos-qr-y-la-solucion-utf-8"), ("UUID v4 o v7", "uuid-v4-o-v7-como-leer-la-fecha-de-creacion-dentro-de-un-guid"), ("Escribir un diff de Myers", "escribir-un-diff-de-myers-desde-cero-lineas-en-blanco-y-pruebas"), ("Cron y horario de verano", "cron-numeros-de-dia-unix-quartz-y-horario-de-verano")],
        "pt": [("Números grandes e JSON.parse", "json-parse-muda-numeros-grandes-em-silencio-por-que-escrevi-um-parser-estrito"), ("A expressão regular que travava a página", "uma-expressao-regular-travava-minha-pagina-json-de-10-mb-o-editor-era-inocente"), ("Letras turcas e emojis em códigos QR", "por-que-letras-turcas-e-emojis-quebram-codigos-qr-e-a-correcao-utf-8"), ("UUID v4 ou v7", "uuid-v4-ou-v7-como-ler-a-data-de-criacao-dentro-de-um-guid"), ("Escrevendo um diff de Myers", "escrever-um-diff-de-myers-do-zero-linhas-em-branco-e-testes"), ("Cron e horário de verão", "cron-numeros-de-dia-unix-quartz-e-horario-de-verao")],
    }
    return [f"{t}: {_D}{pre}/{s}/" for t, s in rows[lang]]


POST = {"tags": ["tools", "devlog"],
    "id": "browser-developer-tools-no-server", "app": None, "date": "2026-12-17",
    "en": {
        "slug": "developer-tools-in-the-browser-your-data-never-leaves-the-device",
        "title": "Developer Tools That Never Send Your Data to a Server",
        "desc": "Ten small developer tools that run entirely in the browser. How the promise is built into the code and how I checked that no request leaves the site.",
        "intro": "Developers paste surprising things into online tools: access tokens, customer records, configuration files. I wanted a set of tools where the answer to \"where does my text go?\" is simply nowhere. You can try them at https://nesimapps.com/devtools/ .",
        "sections": [
            {"h": "What is in the set", "p": ["There are ten tools: JSON formatting and validation, Base64, a JWT decoder, URL encoding, a GUID and UUID generator, a Unix timestamp converter, a cron explainer, a color converter with contrast check, a QR code generator and a text diff. Each exists in English, Turkish, Spanish and Portuguese."]},
            {"h": "No server, by construction", "p": ["The site is static hosting. There is no backend to receive anything. All the work happens in JavaScript in your tab, and large JSON documents are processed in a Web Worker so the page stays responsive.", "The few libraries I use, the code editor, the cron sentence writer and the QR matrix generator, are bundled into files served from the same site. Nothing is loaded from a third party CDN."]},
            {"h": "No analytics on these pages", "p": ["The rest of my site counts visits. These pages deliberately do not. The build scripts that add the analytics snippet and rewrite pages have an explicit exclusion for the tools folder, so a future change to the site does not quietly add it back.", "That costs me information about which tool is popular. I accept it, because a tracking script on a page where people paste tokens would break the promise even if it never read the text."]},
            {"h": "How I checked", "p": ["A promise in a paragraph is not evidence. Before publishing I ran through the pages while recording every network request: 88 page visits produced 689 requests, all to the same origin.", "You can repeat the important part yourself in a minute:"], "ul": ["Open a tool and the network tab of your browser's developer tools.", "Clear the list, then paste some text and use the tool.", "No new request with your data should appear.", "Disconnect from the network: the loaded page keeps working."]},
            {"h": "Honest limits", "ul": ["The pages themselves are downloaded from a web host, which sees ordinary page requests.", "Browser extensions can read what is on a page. A local tool cannot protect you from those.", "The JWT decoder reads tokens. It does not verify signatures."]},
            {"h": "Stories behind the tools", "p": ["Several tools taught me something worth writing down:"], "ul": _links("en"), "p2": ["The tools are here: https://nesimapps.com/devtools/ ."]},
        ],
        "faq": [
            ["Are online developer tools safe for tokens?", "Only if the text is processed in your browser. Check the network tab while you use the tool."],
            ["Does the JWT decoder verify the signature?", "No. It shows the header and payload and the expiry time."],
            ["Do the tools work offline?", "Once a page has loaded, the processing does not need the network."],
            ["Are they free?", "Yes, and there is no account."],
        ],
    },
    "tr": {
        "slug": "tarayicida-calisan-gelistirici-araclari-veriniz-cihazdan-cikmaz",
        "title": "Verinizi Sunucuya Hiç Göndermeyen Geliştirici Araçları",
        "desc": "Tamamen tarayıcıda çalışan on küçük geliştirici aracı. Bu sözün koda nasıl yerleştirildiği ve siteden dışarı istek çıkmadığını nasıl kontrol ettiğim.",
        "intro": "Geliştiriciler çevrimiçi araçlara şaşırtıcı şeyler yapıştırıyor: erişim anahtarları, müşteri kayıtları, ayar dosyaları. \"Metnim nereye gidiyor?\" sorusunun cevabının düpedüz hiçbir yer olduğu bir araç seti istedim. https://nesimapps.com/devtools/tr/ adresinde deneyebilirsiniz.",
        "sections": [
            {"h": "Sette neler var", "p": ["On araç var: JSON biçimlendirme ve doğrulama, Base64, JWT çözücü, URL kodlama, GUID ve UUID üretici, Unix zaman damgası çevirici, cron açıklayıcı, karşıtlık denetimli renk çevirici, QR kod üretici ve metin karşılaştırma. Her biri Türkçe, İngilizce, İspanyolca ve Portekizce."]},
            {"h": "Yapısı gereği sunucu yok", "p": ["Site statik barındırma üzerinde. Bir şey alacak arka uç yok. Bütün iş sekmenizdeki JavaScript'te yapılıyor; büyük JSON belgeleri sayfa donmasın diye Web Worker'da işleniyor.", "Kullandığım birkaç kütüphane, yani kod editörü, cron cümlesi yazıcısı ve QR matris üreticisi, aynı siteden sunulan dosyalara paketlenmiş. Üçüncü taraf bir CDN'den hiçbir şey yüklenmiyor."]},
            {"h": "Bu sayfalarda ölçüm yok", "p": ["Sitemin geri kalanı ziyaretleri sayıyor. Bu sayfalar bilerek saymıyor. Ölçüm kodunu ekleyen ve sayfaları yeniden yazan derleme betiklerinde araç klasörü açıkça dışarıda bırakılmış; böylece sitedeki ileriki bir değişiklik onu sessizce geri getirmiyor.", "Bunun bedeli hangi aracın sevildiğini bilmemek. Kabul ediyorum, çünkü insanların anahtar yapıştırdığı bir sayfada izleme betiği, metni hiç okumasa da sözü bozar."]},
            {"h": "Nasıl kontrol ettim", "p": ["Bir paragraftaki söz kanıt sayılmaz. Yayınlamadan önce sayfaları gezerken bütün ağ isteklerini kaydettim: 88 sayfa gezintisi 689 istek üretti, hepsi aynı kaynağa.", "Önemli kısmını siz de bir dakikada tekrarlayabilirsiniz:"], "ul": ["Bir aracı ve tarayıcınızın geliştirici araçlarındaki ağ sekmesini açın.", "Listeyi temizleyin, biraz metin yapıştırıp aracı kullanın.", "Verinizi taşıyan yeni bir istek görünmemeli.", "Ağı kesin: yüklenmiş sayfa çalışmaya devam eder."]},
            {"h": "Dürüst sınırlar", "ul": ["Sayfaların kendisi bir web sunucusundan indiriliyor; sunucu olağan sayfa isteklerini görür.", "Tarayıcı eklentileri sayfadaki her şeyi okuyabilir. Yerel bir araç sizi onlardan koruyamaz.", "JWT çözücü anahtarı okur, imzasını doğrulamaz."]},
            {"h": "Araçların arkasındaki hikâyeler", "p": ["Birkaç araç bana yazmaya değer şeyler öğretti:"], "ul": _links("tr"), "p2": ["Araçlar burada: https://nesimapps.com/devtools/tr/ ."]},
        ],
        "faq": [
            ["Çevrimiçi geliştirici araçlarına anahtar yapıştırmak güvenli mi?", "Yalnız metin tarayıcınızda işleniyorsa. Aracı kullanırken ağ sekmesine bakın."],
            ["JWT çözücü imzayı doğruluyor mu?", "Hayır. Başlığı, yükü ve sona erme zamanını gösterir."],
            ["Araçlar çevrimdışı çalışır mı?", "Sayfa bir kez yüklendikten sonra işlem için ağ gerekmez."],
            ["Ücretli mi?", "Hayır, ücretsiz ve hesap istemiyor."],
        ],
    },
    "es": {
        "slug": "herramientas-para-programadores-en-el-navegador-sin-enviar-datos",
        "title": "Herramientas para programadores que no envían tus datos",
        "desc": "Diez pequeñas herramientas que funcionan por completo en el navegador. Cómo está construida la promesa y cómo comprobé que no sale ninguna petición.",
        "intro": "Los programadores pegan cosas sorprendentes en herramientas en línea: tokens de acceso, registros de clientes, archivos de configuración. Quería un conjunto donde la respuesta a \"¿adónde va mi texto?\" fuera sencillamente a ningún sitio. Puedes probarlo en https://nesimapps.com/devtools/es/ .",
        "sections": [
            {"h": "Qué incluye", "p": ["Son diez herramientas: formato y validación de JSON, Base64, descodificador JWT, codificación de URL, generador de GUID y UUID, conversor de marcas de tiempo Unix, explicador de cron, conversor de colores con contraste, generador de códigos QR y comparador de textos. Cada una está en inglés, turco, español y portugués."]},
            {"h": "Sin servidor por construcción", "p": ["El sitio es alojamiento estático. No hay un backend que pueda recibir nada. Todo ocurre en JavaScript en tu pestaña, y los documentos JSON grandes se procesan en un Web Worker para que la página no se congele.", "Las pocas bibliotecas que uso, el editor de código, el redactor de frases de cron y el generador de matrices QR, van empaquetadas en archivos del mismo sitio. No se carga nada de una CDN de terceros."]},
            {"h": "Sin analítica en estas páginas", "p": ["El resto de mi sitio cuenta visitas. Estas páginas no, a propósito. Los scripts de compilación que añaden el código de analítica y reescriben páginas excluyen expresamente la carpeta de herramientas, para que un cambio futuro no lo devuelva sin avisar.", "Eso me cuesta saber qué herramienta gusta más. Lo acepto, porque un script de seguimiento en una página donde la gente pega tokens rompería la promesa aunque nunca leyera el texto."]},
            {"h": "Cómo lo comprobé", "p": ["Una promesa en un párrafo no es una prueba. Antes de publicar recorrí las páginas registrando todas las peticiones de red: 88 visitas a páginas generaron 689 peticiones, todas al mismo origen.", "Puedes repetir lo importante en un minuto:"], "ul": ["Abre una herramienta y la pestaña de red del navegador.", "Vacía la lista, pega un texto y usa la herramienta.", "No debería aparecer ninguna petición con tus datos.", "Desconecta la red: la página cargada sigue funcionando."]},
            {"h": "Límites honestos", "ul": ["Las páginas se descargan de un servidor web, que ve las peticiones normales de página.", "Las extensiones del navegador pueden leer lo que hay en una página. Una herramienta local no te protege de ellas.", "El descodificador JWT lee tokens, pero no verifica firmas."]},
            {"h": "Historias detrás de las herramientas", "p": ["Varias me enseñaron algo que merecía escribirse:"], "ul": _links("es"), "p2": ["Las herramientas están aquí: https://nesimapps.com/devtools/es/ ."]},
        ],
        "faq": [
            ["¿Es seguro pegar tokens en herramientas en línea?", "Solo si el texto se procesa en tu navegador. Mira la pestaña de red mientras la usas."],
            ["¿El descodificador JWT verifica la firma?", "No. Muestra la cabecera, el contenido y la caducidad."],
            ["¿Funcionan sin conexión?", "Una vez cargada la página, el procesamiento no necesita red."],
            ["¿Son gratis?", "Sí, y no piden cuenta."],
        ],
    },
    "pt": {
        "slug": "ferramentas-para-desenvolvedores-no-navegador-sem-enviar-dados",
        "title": "Ferramentas para devs que não enviam seus dados a servidores",
        "desc": "Dez pequenas ferramentas que rodam inteiramente no navegador. Como a promessa está no código e como conferi que nenhuma requisição sai do site.",
        "intro": "Desenvolvedores colam coisas surpreendentes em ferramentas on-line: tokens de acesso, registros de clientes, arquivos de configuração. Eu queria um conjunto em que a resposta para \"para onde vai meu texto?\" fosse simplesmente para lugar nenhum. Dá para testar em https://nesimapps.com/devtools/pt/ .",
        "sections": [
            {"h": "O que tem no conjunto", "p": ["São dez ferramentas: formatação e validação de JSON, Base64, decodificador JWT, codificação de URL, gerador de GUID e UUID, conversor de timestamp Unix, explicador de cron, conversor de cores com contraste, gerador de QR code e comparador de textos. Cada uma existe em inglês, turco, espanhol e português."]},
            {"h": "Sem servidor por construção", "p": ["O site é hospedagem estática. Não há backend para receber nada. Tudo acontece em JavaScript na sua aba, e documentos JSON grandes são processados num Web Worker para a página não travar.", "As poucas bibliotecas que uso, o editor de código, o escritor de frases do cron e o gerador de matriz QR, vão empacotadas em arquivos do próprio site. Nada é carregado de CDN de terceiros."]},
            {"h": "Sem medição nestas páginas", "p": ["O resto do meu site conta visitas. Estas páginas não, de propósito. Os scripts de build que inserem o código de medição e reescrevem páginas excluem explicitamente a pasta das ferramentas, para uma mudança futura não recolocá-lo sem aviso.", "Com isso não sei qual ferramenta é mais usada. Aceito, porque um script de rastreio numa página onde as pessoas colam tokens quebraria a promessa mesmo sem ler o texto."]},
            {"h": "Como conferi", "p": ["Promessa num parágrafo não é prova. Antes de publicar percorri as páginas registrando todas as requisições: 88 visitas a páginas geraram 689 requisições, todas para a mesma origem.", "Você pode repetir o principal em um minuto:"], "ul": ["Abra uma ferramenta e a aba de rede do navegador.", "Limpe a lista, cole um texto e use a ferramenta.", "Nenhuma requisição com seus dados deve aparecer.", "Desligue a rede: a página carregada continua funcionando."]},
            {"h": "Limites honestos", "ul": ["As páginas são baixadas de um servidor web, que vê as requisições normais de página.", "Extensões do navegador podem ler o que está numa página. Uma ferramenta local não protege contra elas.", "O decodificador JWT lê tokens, mas não verifica assinaturas."]},
            {"h": "Histórias por trás das ferramentas", "p": ["Várias me ensinaram algo que valia escrever:"], "ul": _links("pt"), "p2": ["As ferramentas estão aqui: https://nesimapps.com/devtools/pt/ ."]},
        ],
        "faq": [
            ["É seguro colar tokens em ferramentas on-line?", "Só se o texto for processado no seu navegador. Olhe a aba de rede enquanto usa."],
            ["O decodificador JWT verifica a assinatura?", "Não. Ele mostra cabeçalho, conteúdo e validade."],
            ["Funcionam sem internet?", "Depois que a página carrega, o processamento não precisa de rede."],
            ["São de graça?", "Sim, e não pedem conta."],
        ],
    },
}

# ek bolumler (uzunluk kurali: dil basina yaklasik 1000+ kelime), son bolumden once
POST["en"]["sections"][-1:-1] = [
    {"h": "Large files without a server", "p": ["The usual argument for a backend is size. In practice a current browser handles a lot. In my measurements, parsing and formatting a 10 MB JSON document in a worker took about a second to a second and a half. The visible pause comes afterwards, when the result is loaded into the editor.", "So the work was not to move processing away, but to keep the page responsive: run parsing in a worker, show a preview for extremely long single lines and keep copy and download working on the full text."]},
    {"h": "Writing small engines", "p": ["Where the built in function was not enough, I wrote a small one. The JSON tool has its own strict parser, because the standard one silently rounds large numbers. Base64 handles UTF-8 properly and reports where bad input starts. The diff is my own Myers implementation.", "Each engine is a plain script with no page code in it, so it can be tested from the command line with Node. The page script only reads inputs and draws results."]},
    {"h": "What the visitor gets", "p": ["No sign up, no upload progress bar and no limit that depends on a server bill. Settings such as the chosen layout can be kept in the browser. The pages are available in four languages, and each tool has a short explanation under it.", "The trade off is that everything runs on your device. A very old phone will be slower, and there is nowhere to send a job that is too big for it."]},
]
POST["tr"]["sections"][-1:-1] = [
    {"h": "Sunucusuz büyük dosyalar", "p": ["Arka uç için alışılmış gerekçe boyuttur. Uygulamada güncel bir tarayıcı çok şeyi kaldırıyor. Ölçümlerimde 10 MB'lık bir JSON belgesini worker içinde ayrıştırıp biçimlendirmek bir ile bir buçuk saniye arası sürdü. Görünen duraklama sonrasında, sonuç editöre yüklenirken oluyor.", "Yani iş, hesabı başka yere taşımak değil sayfayı akıcı tutmaktı: ayrıştırmayı worker'da çalıştırmak, aşırı uzun tek satırlarda önizleme göstermek ve kopyala ile indirin tam metinle çalışmasını korumak."]},
    {"h": "Küçük motorlar yazmak", "p": ["Hazır fonksiyonun yetmediği yerde küçük bir tane yazdım. JSON aracının kendi katı ayrıştırıcısı var, çünkü standart olan büyük sayıları sessizce yuvarlıyor. Base64 UTF-8'i doğru işliyor ve bozuk girdinin nerede başladığını söylüyor. Karşılaştırma da kendi Myers uygulamam.", "Her motor içinde sayfa kodu olmayan düz bir betik, bu yüzden komut satırında Node ile sınanabiliyor. Sayfa betiği yalnız girdiyi okuyup sonucu çiziyor."]},
    {"h": "Ziyaretçiye kalan", "p": ["Üyelik yok, yükleme çubuğu yok, sunucu faturasına bağlı bir sınır yok. Seçilen görünüm gibi ayarlar tarayıcıda tutulabiliyor. Sayfalar dört dilde ve her aracın altında kısa bir açıklama var.", "Bedeli, her şeyin sizin cihazınızda çalışması. Çok eski bir telefon daha yavaş olur ve ona büyük gelen bir işi gönderecek bir yer yoktur."]},
]
POST["es"]["sections"][-1:-1] = [
    {"h": "Archivos grandes sin servidor", "p": ["El argumento habitual para tener backend es el tamaño. En la práctica, un navegador actual aguanta mucho. En mis mediciones, analizar y formatear un JSON de 10 MB en un worker tardó entre un segundo y segundo y medio. La pausa visible llega después, al cargar el resultado en el editor.", "Así que el trabajo no fue llevar el cálculo a otro sitio, sino mantener la página fluida: analizar en un worker, mostrar una vista previa para líneas sueltas enormes y que copiar y descargar sigan usando el texto completo."]},
    {"h": "Escribir motores pequeños", "p": ["Donde la función incorporada no bastaba, escribí una pequeña. La herramienta JSON tiene su propio analizador estricto, porque el estándar redondea en silencio los números grandes. Base64 trata bien UTF-8 e indica dónde empieza una entrada errónea. El diff es mi implementación de Myers.", "Cada motor es un script sin código de página, así que se prueba desde la línea de comandos con Node. El script de la página solo lee entradas y dibuja resultados."]},
    {"h": "Lo que recibe el visitante", "p": ["Sin registro, sin barra de subida y sin límites que dependan de la factura de un servidor. Ajustes como la disposición pueden guardarse en el navegador. Las páginas están en cuatro idiomas y cada herramienta lleva una breve explicación debajo.", "El precio es que todo corre en tu dispositivo. Un móvil muy viejo irá más lento y no hay adónde enviar un trabajo que le venga grande."]},
]
POST["pt"]["sections"][-1:-1] = [
    {"h": "Arquivos grandes sem servidor", "p": ["O argumento usual a favor de um backend é o tamanho. Na prática, um navegador atual aguenta bastante. Nas minhas medições, processar e formatar um JSON de 10 MB num worker levou de um segundo a um segundo e meio. A pausa visível vem depois, ao carregar o resultado no editor.", "Então o trabalho não foi levar o cálculo para outro lugar, e sim manter a página fluida: processar num worker, mostrar prévia para linhas únicas enormes e manter copiar e baixar usando o texto inteiro."]},
    {"h": "Escrevendo motores pequenos", "p": ["Onde a função pronta não bastava, escrevi uma pequena. A ferramenta de JSON tem um analisador estrito próprio, porque o padrão arredonda números grandes em silêncio. O Base64 trata bem UTF-8 e indica onde começa uma entrada inválida. O diff é a minha implementação de Myers.", "Cada motor é um script sem código de página, então dá para testar pela linha de comando com o Node. O script da página só lê entradas e desenha resultados."]},
    {"h": "O que o visitante recebe", "p": ["Sem cadastro, sem barra de envio e sem limites que dependam da conta de um servidor. Ajustes como o layout podem ficar no navegador. As páginas estão em quatro idiomas e cada ferramenta tem uma explicação curta abaixo.", "O preço é que tudo roda no seu aparelho. Um celular muito antigo fica mais lento e não há para onde mandar um trabalho grande demais para ele."]},
]

# 22.12.2026: Markdown araci eklendi (11 arac) ve dis gorsel istisnasi yazildi (devtools/assets/markdown-page.js, search.js).
_FIX = {
    "en": dict(count=("There are ten tools:", "There are eleven tools:"), add=(" and a text diff.", ", a text diff and a Markdown viewer and editor."), desc=("Ten small", "Eleven small")),
    "tr": dict(count=("On araç var:", "On bir araç var:"), add=(" ve metin karşılaştırma.", ", metin karşılaştırma ve Markdown görüntüleyici ve editör."), desc=("on küçük", "on bir küçük")),
    "es": dict(count=("Son diez herramientas:", "Son once herramientas:"), add=(" y comparador de textos.", ", comparador de textos y un visor y editor de Markdown."), desc=("Diez peque", "Once peque")),
    "pt": dict(count=("São dez ferramentas:", "São onze ferramentas:"), add=(" e comparador de textos.", ", comparador de textos e um visualizador e editor de Markdown."), desc=("Dez pequenas", "Onze pequenas")),
}
_D2 = {
    "en": dict(tldr="The tools are plain files on static hosting and all processing happens in your tab: no backend receives your text and the tool pages carry no analytics. The one opt-in exception is loading a remote image in the Markdown viewer.",
               fig=dict(img="data-flow.{lang}.webp", alt="Your text goes to JavaScript in the browser tab and comes out as a result; the web host only sends the page files and receives no text", cap="The text stays in the tab."),
               fig2=dict(img="images.{lang}.webp", alt="A remote image in Markdown is shown as a placeholder with the server name; only if you press Load image does the image server see your IP and the URL", cap="Images are off until you ask."),
               head=["Situation", "What leaves the browser", "Your choice"], cap="What can produce a network request while you use the tools.",
               rows=[["Opening a tool page", "An ordinary request for the page files", "None"], ["Using the site search box", "A download of a search index from the same site; the matching happens locally", "Do not use it"], ["Loading a remote image in Markdown", "Your IP and the image address, to that server", "Off by default"], ["Clicking a link in a Markdown preview", "A normal visit to that site", "Only if you click"]],
               box="Test it yourself: open the network tab, clear it, paste something recognisable such as a made up token, run the tool and search the requests for that text.",
               faq=[["Can the Markdown viewer contact other servers?", "Only if you load a remote image or follow a link. External images are off by default and show the server name first."]]),
    "tr": dict(tldr="Araçlar statik barındırmadaki düz dosyalardır ve bütün işlem sekmenizde olur: metninizi alan bir arka uç yok, araç sayfalarında ölçüm kodu yok. İsteğe bağlı tek istisna, Markdown görüntüleyicide uzak bir görseli yüklemektir.",
               fig=dict(img="data-flow.{lang}.webp", alt="Metniniz tarayıcı sekmesindeki JavaScript'e gider ve sonuç olarak çıkar; web sunucusu yalnız sayfa dosyalarını yollar, metin almaz", cap="Metin sekmede kalır."),
               fig2=dict(img="images.{lang}.webp", alt="Markdown'daki uzak görsel sunucu adlı yer tutucu olarak görünür; yalnız Görseli yükle'ye basarsanız görsel sunucusu IP'nizi ve adresi görür", cap="Görseller siz istemeden kapalıdır."),
               head=["Durum", "Tarayıcıdan ne çıkar", "Seçiminiz"], cap="Araçları kullanırken ağ isteği üretebilecek durumlar.",
               rows=[["Araç sayfasını açmak", "Sayfa dosyaları için sıradan bir istek", "Yok"], ["Site arama kutusunu kullanmak", "Aynı siteden bir arama dizini indirilir; eşleştirme cihazda olur", "Kullanmayın"], ["Markdown'da uzak görsel yüklemek", "IP'niz ve görsel adresi o sunucuya gider", "Varsayılan kapalı"], ["Markdown önizlemesinde bağlantıya tıklamak", "O siteye normal bir ziyaret", "Yalnız tıklarsanız"]],
               box="Kendiniz deneyin: ağ sekmesini açıp temizleyin, uydurma bir anahtar gibi tanınır bir şey yapıştırın, aracı çalıştırın ve isteklerde o metni arayın.",
               faq=[["Markdown görüntüleyici başka sunuculara bağlanır mı?", "Yalnız uzak bir görsel yüklerseniz ya da bir bağlantıyı açarsanız. Dış görseller varsayılan olarak kapalıdır ve önce sunucu adını gösterir."]]),
    "es": dict(tldr="Las herramientas son archivos en un alojamiento estático y todo se procesa en tu pestaña: ningún servidor recibe tu texto y las páginas de herramientas no llevan analítica. La única excepción voluntaria es cargar una imagen remota en el visor de Markdown.",
               fig=dict(img="data-flow.{lang}.webp", alt="Tu texto va al JavaScript de la pestaña y sale como resultado; el alojamiento web solo envía los archivos de la página y no recibe texto", cap="El texto se queda en la pestaña."),
               fig2=dict(img="images.{lang}.webp", alt="Una imagen remota en Markdown aparece como marcador con el nombre del servidor; solo si pulsas Cargar imagen ese servidor ve tu IP y la URL", cap="Las imágenes están apagadas hasta que las pides."),
               head=["Situación", "Qué sale del navegador", "Tu decisión"], cap="Qué puede generar una petición de red mientras usas las herramientas.",
               rows=[["Abrir la página de una herramienta", "Una petición normal de los archivos de la página", "Ninguna"], ["Usar el buscador del sitio", "Se descarga un índice del mismo sitio; la búsqueda ocurre en tu equipo", "No usarlo"], ["Cargar una imagen remota en Markdown", "Tu IP y la dirección de la imagen, a ese servidor", "Apagado por defecto"], ["Pulsar un enlace en la vista previa", "Una visita normal a ese sitio", "Solo si pulsas"]],
               box="Compruébalo: abre la pestaña de red, vacíala, pega algo reconocible como un token inventado, usa la herramienta y busca ese texto en las peticiones.",
               faq=[["¿El visor de Markdown puede contactar con otros servidores?", "Solo si cargas una imagen remota o sigues un enlace. Las imágenes externas están apagadas por defecto y antes muestran el nombre del servidor."]]),
    "pt": dict(tldr="As ferramentas são arquivos em hospedagem estática e todo o processamento acontece na sua aba: nenhum servidor recebe o seu texto e as páginas das ferramentas não têm analytics. A única exceção opcional é carregar uma imagem remota no visualizador de Markdown.",
               fig=dict(img="data-flow.{lang}.webp", alt="Seu texto vai para o JavaScript na aba e sai como resultado; a hospedagem só envia os arquivos da página e não recebe texto", cap="O texto fica na aba."),
               fig2=dict(img="images.{lang}.webp", alt="Uma imagem remota no Markdown aparece como marcador com o nome do servidor; só se você tocar em Carregar imagem o servidor vê seu IP e a URL", cap="As imagens ficam desligadas até você pedir."),
               head=["Situação", "O que sai do navegador", "Sua escolha"], cap="O que pode gerar uma requisição de rede enquanto você usa as ferramentas.",
               rows=[["Abrir a página de uma ferramenta", "Um pedido comum dos arquivos da página", "Nenhuma"], ["Usar a busca do site", "Um índice é baixado do mesmo site; a busca acontece no seu aparelho", "Não usar"], ["Carregar uma imagem remota no Markdown", "Seu IP e o endereço da imagem, para esse servidor", "Desligado por padrão"], ["Clicar em um link na pré-visualização", "Uma visita normal a esse site", "Só se você clicar"]],
               box="Teste você mesmo: abra a aba de rede, limpe, cole algo reconhecível como um token inventado, use a ferramenta e procure esse texto nas requisições.",
               faq=[["O visualizador de Markdown pode contatar outros servidores?", "Só se você carregar uma imagem remota ou seguir um link. As imagens externas ficam desligadas por padrão e mostram antes o nome do servidor."]]),
}
for _l, _d in _D2.items():
    _c = POST[_l]
    _s = _c["sections"]
    _fx = _FIX[_l]
    if True:
        for _old, _new in (_fx["count"], _fx["add"]):
            assert _old in _s[0]["p"][0], (_l, _old)
            _s[0]["p"][0] = _s[0]["p"][0].replace(_old, _new)
        assert _fx["desc"][0] in _c["desc"], _l
        _c["desc"] = _c["desc"].replace(*_fx["desc"])
    _c["tldr"] = _d["tldr"]
    _s[1]["fig"] = _d["fig"]
    _s[4]["table"] = dict(head=_d["head"], rows=_d["rows"], cap=_d["cap"], rowhead=True)
    _s[4]["fig2"] = _d["fig2"]
    _s[3]["box"] = _d["box"]
    _c["faq"] = list(_c["faq"]) + _d["faq"]
# Markdown araci (21.12) sonradan eklendi: Mermaid betigi yalniz diyagram gorununce ayni siteden iner; 88 gezinti olcumu ondan once.
_MD = {
    "en": dict(libs=("the cron sentence writer and the QR matrix generator,", "the cron sentence writer, the QR matrix generator, the Markdown renderer and the diagram library,"), check=("Before publishing I ran", "Before publishing the first ten tools I ran"), offx=" (a first Markdown diagram needs its script from the same site)", faqx=" The one exception is the Markdown diagram library, downloaded from the same site the first time a diagram appears.", row=["Showing the first diagram in Markdown", "A download of the diagram script from the same site; your text is not sent", "None"]),
    "tr": dict(libs=("cron cümlesi yazıcısı ve QR matris üreticisi,", "cron cümlesi yazıcısı, QR matris üreticisi, Markdown dönüştürücü ve diyagram kütüphanesi,"), check=("Yayınlamadan önce", "İlk on aracı yayınlamadan önce"), offx=" (ilk Markdown diyagramı betiğini aynı siteden indirir)", faqx=" Tek istisna Markdown diyagram kütüphanesidir: ilk diyagram görününce aynı siteden indirilir.", row=["Markdown'da ilk diyagramın görünmesi", "Aynı siteden diyagram betiği indirilir; metniniz gönderilmez", "Yok"]),
    "es": dict(libs=("el redactor de frases de cron y el generador de matrices QR,", "el redactor de frases de cron, el generador de matrices QR, el conversor de Markdown y la biblioteca de diagramas,"), check=("Antes de publicar", "Antes de publicar las diez primeras herramientas"), offx=" (el primer diagrama de Markdown necesita su script del mismo sitio)", faqx=" La única excepción es la biblioteca de diagramas de Markdown, que se descarga del mismo sitio cuando aparece el primer diagrama.", row=["Mostrar el primer diagrama en Markdown", "Se descarga del mismo sitio el script de diagramas; tu texto no se envía", "Ninguna"]),
    "pt": dict(libs=("o escritor de frases do cron e o gerador de matriz QR,", "o escritor de frases do cron, o gerador de matriz QR, o conversor de Markdown e a biblioteca de diagramas,"), check=("Antes de publicar", "Antes de publicar as dez primeiras ferramentas"), offx=" (o primeiro diagrama do Markdown precisa do script do mesmo site)", faqx=" A única exceção é a biblioteca de diagramas do Markdown, baixada do mesmo site quando surge o primeiro diagrama.", row=["Mostrar o primeiro diagrama no Markdown", "O script de diagramas é baixado do mesmo site; seu texto não é enviado", "Nenhuma"]),
}
for _l, _m in _MD.items():
    _s = POST[_l]["sections"]
    for _sec, _key in ((1, "libs"), (3, "check")):
        _old, _new = _m[_key]
        assert any(_old in _p for _p in _s[_sec]["p"]), (_l, _key)
        _s[_sec]["p"] = [_p.replace(_old, _new) for _p in _s[_sec]["p"]]
    _s[4]["table"]["rows"].insert(3, _m["row"])
    _ul = _s[3]["ul"]
    _ul[-1] = _ul[-1].rstrip(".") + _m["offx"] + "."
    POST[_l]["faq"][2] = [POST[_l]["faq"][2][0], POST[_l]["faq"][2][1] + _m["faqx"]]
POST["updated"] = "2026-12-22"
