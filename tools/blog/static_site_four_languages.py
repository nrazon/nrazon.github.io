# Yazi: 4 dilli statik site uretimi. Kaynak: github-pages/tools/build_site.py, gen_blog.py, gen_guides.py head(), i18n_split.py.
POST = {"tags": ["devlog"],
    "id": "static-site-four-languages", "app": None, "date": "2026-11-30",
    "en": {
        "slug": "four-language-static-site-with-python-hreflang-and-sitemap",
        "title": "A Four-Language Static Site in Python: hreflang and Sitemap",
        "desc": "How my small app website is built with plain Python: one command, a folder per language, hreflang links, structured data and an honest sitemap.",
        "intro": "My website holds app pages, guides and articles in English, Turkish, Spanish and Portuguese. There is no site framework behind it, only Python scripts and static hosting. This is how the pieces fit together and which details mattered for search engines.",
        "sections": [
            {"h": "One command builds everything", "p": [
                "A single script runs the others in a fixed order: the home page, the app detail pages, the guides, the blog, a small gift draw tool and finally the language splitter. If any step fails, the build stops there.",
                "Before it starts, it deletes the generated language folders completely. That sounds drastic, but it guarantees that a renamed page does not leave a stale copy behind in the translated folders. The English pages at the root are not cleared this way. Everything in those folders can be produced again from the sources, so nothing of value is lost."]},
            {"h": "Two ways of holding translations", "p": [
                "The older pages, the home page and the app pages, are first generated as one document that contains every language at once. Each translated element carries a language attribute. The splitter then makes one copy per language, removes the elements that belong to other languages and writes the result to its own address.",
                "Articles and guides work the other way round. Each one is a Python dictionary with a block per language, and the generator writes each language straight to its own folder. This suits long text, because a translator sees one continuous article instead of paragraphs interleaved with three other languages."],
                "p2": ["Both end up in the same shape: English at the root and the other languages under their own folders. A page that exists in only one language, for example an app that is Turkish only, uses that language as its default."]},
            {"h": "Addresses people can read", "p": [
                "Every language gets its own slug, written in that language. The Turkish article lives under a Turkish folder name with a Turkish address, not under an English one with a language code attached. The article module therefore stores four slugs, and the build refuses to guess them.",
                "Internal links need care. A relative link that works on the English page can break one folder deeper. The splitter rewrites relative addresses into root based ones and, where a page exists in the same language, points the link there. A visitor reading Spanish stays in Spanish."]},
            {"h": "What goes into the head of each page", "p": ["Search engines learn about the language versions from the page head. Each generated page carries:"],
                "ul": [
                    "A canonical link to itself, so copies do not compete.",
                    "One alternate link per available language, including the current one.",
                    "A default alternate that points at English, or at the only language if there is no English.",
                    "Social preview tags with the matching locale and, when it exists, a localised preview image.",
                    "Structured data describing the article, its breadcrumbs and its questions and answers."],
                "p2": ["Titles longer than about sixty characters are shortened at a natural break such as a colon, and descriptions are cut at the end of a sentence. The visible heading keeps the full title."]},
            {"h": "A sitemap whose dates mean something", "p": [
                "The sitemap lists every address with its alternates. The detail I care about is the last modified date. If every build stamped today on every page, the date would carry no information at all.",
                "So the generator keeps a small file with a content hash per address. The date changes only when the hash changes. Pages that no longer exist on disk are dropped from the registry, and pages marked to stay out of search are not listed. At the moment the file holds a little over five hundred addresses."]},
            {"h": "Living with generated files in git", "p": [
                "The output is committed, because the host serves the repository as it is. On Windows this creates noise: many files show as changed only because of line endings. Before committing I list the files whose content really differs, ignoring carriage returns, and add just those.",
                "The same habit protects against surprises. If an article change shows modifications in pages that should not have moved, something in the generator has a side effect, and it is much easier to notice with a short list."]},
            {"h": 'Tags and related articles without a database', "p": [
                'Each article may carry up to three tags. A tag is a short key, and its visible name in each language lives in one table. If an article uses a key that is not in the table, the build stops with the article name, so a typing mistake cannot produce an untranslated label.',
                'The article list shows the tags as buttons. A few lines of JavaScript hide the entries that do not match, and the chosen tag stays in the address after the hash, so a filtered list can be shared. Without JavaScript the full list is simply shown.',
                'At the end of each article the generator picks up to six others: those about the same app come first, then the most recently added ones. It is a simple sort, computed at build time, and it gives every new article incoming links from older pages.']},
            {"h": 'Videos that wait for their time', "p": [
                'Many English articles have a narrated video. The generator keeps a small record of video identifiers and publication times, and places a click to load box in the article, so no video player is downloaded until a reader asks for it.',
                'Videos are often uploaded well before their release. For those the box is generated but hidden, and a short script reveals it once the release time has passed. I do not need to rebuild the site on the day, and a reader never sees a player for a video that is still private.']},
            {"h": "Would I do it this way again", "p": [
                "For a site of this size, yes. Adding an article means writing one module and adding its name to a list. The scripts are plain enough that I can read them a month later, and there is no dependency tree to update.",
                "The cost is that every feature, from tags to video embeds, is something I write. If several people edited the site, or if the content changed many times a day, I would look for a ready made generator first. For one person publishing a few pieces at a time, a handful of scripts is easier to understand than a framework I would only half learn."]},
        ],
        "faq": [
            ["What is hreflang for?", "It tells search engines which addresses are the same page in other languages, so they can show the right one to each visitor."],
            ["Should every language have its own address?", "Yes. Switching text with JavaScript on one address gives search engines only one version to index."],
            ["When should the sitemap date change?", "Only when the content of that page changes. A date that changes on every build tells a crawler nothing."],
            ["Do I need a static site framework?", "Not for a small site. A few scripts are enough if you are happy to write features yourself."],
        ],
    },
    "tr": {
        "slug": "python-ile-dort-dilli-statik-site-hreflang-ve-site-haritasi",
        "title": "Python ile Dört Dilli Statik Site: hreflang ve Site Haritası",
        "desc": "Küçük uygulama sitem düz Python ile üretiliyor: tek komut, her dile ayrı klasör, hreflang bağlantıları, yapılandırılmış veri ve dürüst site haritası.",
        "intro": "Sitemde İngilizce, Türkçe, İspanyolca ve Portekizce uygulama sayfaları, rehberler ve yazılar var. Arkasında bir site altyapısı yok, yalnız Python betikleri ve statik barındırma. Parçaların nasıl birleştiğini ve arama motorları için hangi ayrıntıların önemli olduğunu anlatıyorum.",
        "sections": [
            {"h": "Her şeyi tek komut üretiyor", "p": [
                "Tek bir betik diğerlerini sabit bir sırayla çalıştırıyor: ana sayfa, uygulama ayrıntı sayfaları, rehberler, yazılar, küçük bir çekiliş aracı ve en son dil ayırıcı. Adımlardan biri hata verirse üretim orada duruyor.",
                "Başlamadan önce üretilmiş dil klasörlerini tamamen siliyor. Sert görünse de adı değişen bir sayfanın çeviri klasörlerinde eski kopya bırakmamasını garanti ediyor. Kökteki İngilizce sayfalar bu yolla temizlenmiyor. O klasörlerdeki her şey kaynaklardan yeniden üretilebildiği için değerli bir şey kaybolmuyor."]},
            {"h": "Çevirileri tutmanın iki yolu", "p": [
                "Eski sayfalar, yani ana sayfa ve uygulama sayfaları, önce bütün dilleri bir arada içeren tek bir belge olarak üretiliyor. Çevrilen her öğe bir dil niteliği taşıyor. Ayırıcı sonra her dil için bir kopya alıyor, başka dillere ait öğeleri siliyor ve sonucu o dilin kendi adresine yazıyor.",
                "Yazılar ve rehberler tersine çalışıyor. Her biri dil başına bir blok içeren bir Python sözlüğü ve üretici her dili doğrudan kendi klasörüne yazıyor. Bu uzun metne daha uygun; çeviren kişi üç dille iç içe geçmiş paragraflar yerine kesintisiz tek bir yazı görüyor."],
                "p2": ["İkisi de aynı biçimde sonlanıyor: İngilizce kök dizinde, diğer diller kendi klasörlerinde. Yalnız tek dilde var olan bir sayfa, örneğin sadece Türkçe bir uygulama, o dili varsayılan olarak kullanıyor."]},
            {"h": "İnsanın okuyabileceği adresler", "p": [
                "Her dilin kendi dilinde yazılmış ayrı bir adres parçası var. Türkçe yazı, sonuna dil kodu eklenmiş İngilizce bir adreste değil, Türkçe klasör adı altında Türkçe bir adreste duruyor. Bu yüzden yazı modülü dört ayrı adres parçası saklıyor ve üretici bunları tahmin etmeye çalışmıyor.",
                "İç bağlantılar özen istiyor. İngilizce sayfada çalışan göreli bir bağlantı bir klasör derinde kırılabiliyor. Ayırıcı göreli adresleri kökten başlayan adreslere çeviriyor ve sayfanın aynı dilde karşılığı varsa bağlantıyı oraya yöneltiyor. İspanyolca okuyan ziyaretçi İspanyolca kalıyor."]},
            {"h": "Her sayfanın başlık bölümüne neler giriyor", "p": ["Arama motorları dil sürümlerini sayfanın başlık bölümünden öğreniyor. Üretilen her sayfada şunlar var:"],
                "ul": [
                    "Kendisine işaret eden asıl adres bağlantısı; böylece kopyalar birbiriyle yarışmıyor.",
                    "Mevcut her dil için, bulunduğu dil dahil, bir alternatif bağlantı.",
                    "İngilizceye, İngilizce yoksa tek dile işaret eden varsayılan alternatif.",
                    "Doğru dil bölgesiyle sosyal medya önizleme etiketleri ve varsa o dile ait önizleme görseli.",
                    "Yazıyı, gezinme yolunu ve soru cevapları tarif eden yapılandırılmış veri."],
                "p2": ["Altmış karakter civarını aşan başlıklar iki nokta gibi doğal bir kırılma yerinde kısaltılıyor, açıklamalar cümle sonunda kesiliyor. Sayfada görünen başlık tam haliyle kalıyor."]},
            {"h": "Tarihleri bir anlam taşıyan site haritası", "p": [
                "Site haritası her adresi alternatifleriyle birlikte listeliyor. Benim önemsediğim ayrıntı son değişiklik tarihi. Her üretim her sayfaya bugünün tarihini basarsa bu tarih hiçbir bilgi taşımaz.",
                "Bu yüzden üretici her adres için bir içerik özeti tutan küçük bir dosya saklıyor. Tarih yalnız özet değişince değişiyor. Diskte artık bulunmayan sayfalar kayıttan düşürülüyor, aramada görünmemesi işaretlenen sayfalar listeye alınmıyor. Şu anda dosyada beş yüzden biraz fazla adres var."]},
            {"h": "Üretilmiş dosyalarla git'te yaşamak", "p": [
                "Barındırma hizmeti depoyu olduğu gibi sunduğu için çıktılar da depoya işleniyor. Windows'ta bu gürültü yaratıyor: pek çok dosya yalnız satır sonları yüzünden değişmiş görünüyor. Kaydetmeden önce satır sonu farklarını yok sayarak içeriği gerçekten değişen dosyaları listeliyor ve yalnız onları ekliyorum.",
                "Aynı alışkanlık sürprizlere karşı da koruyor. Bir yazı değişikliği kımıldamaması gereken sayfalarda da fark gösteriyorsa üreticide bir yan etki vardır ve bunu kısa bir listede fark etmek çok daha kolay."]},
            {"h": 'Veritabanı olmadan etiketler ve ilgili yazılar', "p": [
                'Her yazı en çok üç etiket taşıyabiliyor. Etiket kısa bir anahtar; her dilde görünen adı tek bir tabloda duruyor. Yazı tabloda olmayan bir anahtar kullanırsa üretim yazının adını söyleyerek duruyor; böylece bir yazım hatası çevrilmemiş bir etiket doğuramıyor.',
                'Yazı listesinde etiketler düğme olarak görünüyor. Birkaç satır JavaScript uymayan girdileri gizliyor ve seçilen etiket adreste kare işaretinden sonra kalıyor; süzülmüş liste paylaşılabiliyor. JavaScript yoksa listenin tamamı gösteriliyor.',
                'Her yazının sonunda üretici en çok altı yazı daha seçiyor: önce aynı uygulamayla ilgili olanlar, sonra en son eklenenler. Üretim anında hesaplanan basit bir sıralama bu ve her yeni yazıya eski sayfalardan gelen bağlantılar sağlıyor.']},
            {"h": 'Saatini bekleyen videolar', "p": [
                'İngilizce yazıların birçoğunun anlatımlı videosu var. Üretici video kimliklerini ve yayın saatlerini küçük bir kayıtta tutuyor ve yazıya tıklayınca yüklenen bir kutu koyuyor; okuyucu istemedikçe video oynatıcı indirilmiyor.',
                'Videolar çoğu kez yayın tarihinden epey önce yükleniyor. Onlar için kutu üretiliyor ama gizli kalıyor ve kısa bir betik yayın saati geçince gösteriyor. O gün siteyi yeniden üretmem gerekmiyor ve okuyucu henüz özel olan bir videonun oynatıcısını görmüyor.']},
            {"h": "Yine böyle mi yapardım", "p": [
                "Bu boyutta bir site için evet. Yazı eklemek bir modül yazıp adını bir listeye eklemek demek. Betikler bir ay sonra da okuyabileceğim kadar sade ve güncellenecek bir bağımlılık ağacı yok.",
                "Bedeli, etiketlerden video yerleştirmeye kadar her özelliği benim yazmam. Siteyi birkaç kişi düzenleseydi ya da içerik günde defalarca değişseydi önce hazır bir üreticiye bakardım. Arada bir birkaç içerik yayımlayan tek bir kişi için birkaç betiği anlamak, yarım öğreneceğim bir altyapıyı anlamaktan kolay."]},
        ],
        "faq": [
            ["hreflang ne işe yarar?", "Arama motorlarına hangi adreslerin aynı sayfanın başka dillerdeki hali olduğunu söyler; böylece her ziyaretçiye uygun olanı gösterebilirler."],
            ["Her dilin ayrı adresi olmalı mı?", "Evet. Tek adreste metni JavaScript ile değiştirmek arama motoruna dizine ekleyecek tek bir sürüm bırakır."],
            ["Site haritasındaki tarih ne zaman değişmeli?", "Yalnız o sayfanın içeriği değiştiğinde. Her üretimde değişen tarih tarayıcıya hiçbir şey söylemez."],
            ["Statik site altyapısı gerekli mi?", "Küçük bir site için değil. Özellikleri kendiniz yazmaya razıysanız birkaç betik yeter."],
        ],
    },
    "es": {
        "slug": "sitio-estatico-en-cuatro-idiomas-con-python-y-hreflang",
        "title": "Un sitio estático en cuatro idiomas con Python: hreflang",
        "desc": "Mi pequeño sitio de apps se genera con Python sin más: una orden, una carpeta por idioma, enlaces hreflang, datos estructurados y un sitemap honesto.",
        "intro": "Mi web reúne páginas de apps, guías y artículos en inglés, turco, español y portugués. No hay ningún generador de sitios detrás, solo scripts de Python y alojamiento estático. Así encajan las piezas y estos son los detalles que importaron para los buscadores.",
        "sections": [
            {"h": "Una sola orden lo construye todo", "p": [
                "Un script ejecuta a los demás en un orden fijo: la página de inicio, las fichas de las apps, las guías, el blog, una pequeña herramienta de sorteo y por último el separador de idiomas. Si un paso falla, la construcción se detiene ahí.",
                "Antes de empezar borra por completo las carpetas de idiomas generadas. Suena drástico, pero garantiza que una página renombrada no deje una copia antigua en las carpetas traducidas. Las páginas en inglés de la raíz no se limpian así. Todo lo que hay en esas carpetas puede volver a generarse desde las fuentes, así que no se pierde nada valioso."]},
            {"h": "Dos formas de guardar las traducciones", "p": [
                "Las páginas más antiguas, la de inicio y las de las apps, se generan primero como un único documento que contiene todos los idiomas a la vez. Cada elemento traducido lleva un atributo de idioma. El separador hace después una copia por idioma, elimina los elementos de los demás y guarda el resultado en su propia dirección.",
                "Los artículos y las guías funcionan al revés. Cada uno es un diccionario de Python con un bloque por idioma, y el generador escribe cada idioma directamente en su carpeta. Va mejor para textos largos, porque quien traduce ve un artículo seguido y no párrafos mezclados con otros tres idiomas."],
                "p2": ["Ambos acaban con la misma forma: el inglés en la raíz y los demás idiomas en sus carpetas. Una página que existe en un solo idioma, por ejemplo una app solo en turco, usa ese idioma como predeterminado."]},
            {"h": "Direcciones que una persona puede leer", "p": [
                "Cada idioma tiene su propia dirección, escrita en ese idioma. El artículo en turco vive bajo una carpeta con nombre turco y una dirección turca, no bajo una inglesa con un código de idioma añadido. Por eso el módulo del artículo guarda cuatro direcciones y el generador no intenta adivinarlas.",
                "Los enlaces internos piden cuidado. Un enlace relativo que funciona en la página inglesa puede romperse una carpeta más abajo. El separador convierte las direcciones relativas en direcciones desde la raíz y, cuando la página existe en el mismo idioma, apunta allí. Quien lee en español sigue en español."]},
            {"h": "Qué va en la cabecera de cada página", "p": ["Los buscadores conocen las versiones por idioma gracias a la cabecera. Cada página generada lleva:"],
                "ul": [
                    "Un enlace canónico a sí misma, para que las copias no compitan.",
                    "Un enlace alternativo por cada idioma disponible, incluido el actual.",
                    "Un alternativo predeterminado que apunta al inglés, o al único idioma si no hay inglés.",
                    "Etiquetas de vista previa social con la configuración regional correcta y, si existe, una imagen en ese idioma.",
                    "Datos estructurados que describen el artículo, su ruta de navegación y sus preguntas y respuestas."],
                "p2": ["Los títulos de más de unos sesenta caracteres se acortan en un corte natural, como dos puntos, y las descripciones se cortan al final de una frase. El encabezado visible conserva el título completo."]},
            {"h": "Un sitemap cuyas fechas significan algo", "p": [
                "El sitemap lista cada dirección con sus alternativas. El detalle que me importa es la fecha de última modificación. Si cada construcción pusiera la fecha de hoy en todas las páginas, la fecha no aportaría ninguna información.",
                "Por eso el generador guarda un archivo pequeño con un resumen del contenido de cada dirección. La fecha cambia solo cuando cambia el resumen. Las páginas que ya no existen en el disco salen del registro y las marcadas para no aparecer en buscadores no se incluyen. Ahora mismo el archivo contiene algo más de quinientas direcciones."]},
            {"h": "Convivir con archivos generados en git", "p": [
                "El resultado se guarda en el repositorio porque el alojamiento lo sirve tal cual. En Windows esto genera ruido: muchos archivos aparecen como cambiados solo por los finales de línea. Antes de confirmar, listo los archivos cuyo contenido difiere de verdad, ignorando los retornos de carro, y añado solo esos.",
                "La misma costumbre protege de sorpresas. Si el cambio de un artículo muestra modificaciones en páginas que no debían moverse, algo en el generador tiene un efecto secundario, y es mucho más fácil verlo con una lista corta."]},
            {"h": 'Etiquetas y artículos relacionados sin base de datos', "p": [
                'Cada artículo puede llevar hasta tres etiquetas. Una etiqueta es una clave corta y su nombre visible en cada idioma está en una única tabla. Si un artículo usa una clave que no está en la tabla, la construcción se detiene indicando el artículo, así que una errata no puede producir una etiqueta sin traducir.',
                'La lista de artículos muestra las etiquetas como botones. Unas pocas líneas de JavaScript ocultan las entradas que no coinciden, y la etiqueta elegida queda en la dirección tras la almohadilla, de modo que una lista filtrada se puede compartir. Sin JavaScript se muestra la lista completa.',
                'Al final de cada artículo el generador elige hasta seis más: primero los que tratan de la misma app y después los añadidos más recientemente. Es una ordenación sencilla, calculada al construir, y da a cada artículo nuevo enlaces entrantes desde páginas antiguas.']},
            {"h": 'Vídeos que esperan su hora', "p": [
                'Muchos artículos en inglés tienen un vídeo narrado. El generador guarda un pequeño registro con los identificadores y las horas de publicación y coloca en el artículo un recuadro que carga al pulsarlo, así que no se descarga ningún reproductor hasta que el lector lo pide.',
                'Los vídeos suelen subirse bastante antes de su estreno. Para esos el recuadro se genera pero queda oculto, y un script breve lo muestra cuando pasa la hora de publicación. No tengo que reconstruir el sitio ese día y el lector nunca ve un reproductor de un vídeo todavía privado.']},
            {"h": "¿Lo haría así otra vez?", "p": [
                "Para un sitio de este tamaño, sí. Añadir un artículo consiste en escribir un módulo y añadir su nombre a una lista. Los scripts son lo bastante sencillos para leerlos un mes después y no hay un árbol de dependencias que actualizar.",
                "El precio es que cada función, desde las etiquetas hasta los vídeos incrustados, la escribo yo. Si varias personas editaran el sitio, o si el contenido cambiara muchas veces al día, buscaría primero un generador ya hecho. Para una sola persona que publica pocas piezas de vez en cuando, unos cuantos scripts se entienden mejor que una herramienta aprendida a medias."]},
        ],
        "faq": [
            ["¿Para qué sirve hreflang?", "Indica a los buscadores qué direcciones son la misma página en otros idiomas, para que muestren la adecuada a cada visitante."],
            ["¿Cada idioma debe tener su propia dirección?", "Sí. Cambiar el texto con JavaScript en una sola dirección deja al buscador una única versión para indexar."],
            ["¿Cuándo debe cambiar la fecha del sitemap?", "Solo cuando cambia el contenido de esa página. Una fecha que cambia en cada construcción no le dice nada al rastreador."],
            ["¿Hace falta un generador de sitios estáticos?", "No para un sitio pequeño. Bastan unos scripts si no te importa programar las funciones."],
        ],
    },
    "pt": {
        "slug": "site-estatico-em-quatro-idiomas-com-python-e-hreflang",
        "title": "Um site estático em quatro idiomas com Python e hreflang",
        "desc": "Meu pequeno site de apps é gerado com Python puro: um comando, uma pasta por idioma, links hreflang, dados estruturados e um sitemap honesto.",
        "intro": "Meu site reúne páginas de aplicativos, guias e artigos em inglês, turco, espanhol e português. Não há nenhum gerador de sites por trás, só scripts em Python e hospedagem estática. Veja como as peças se encaixam e que detalhes fizeram diferença para os buscadores.",
        "sections": [
            {"h": "Um comando constrói tudo", "p": [
                "Um script executa os outros numa ordem fixa: a página inicial, as páginas dos apps, os guias, o blog, uma pequena ferramenta de sorteio e por último o separador de idiomas. Se uma etapa falha, a construção para ali.",
                "Antes de começar, ele apaga por completo as pastas de idiomas geradas. Parece radical, mas garante que uma página renomeada não deixe uma cópia antiga nas pastas traduzidas. As páginas em inglês na raiz não são limpas dessa forma. Tudo o que está nessas pastas pode ser gerado de novo a partir das fontes, então nada de valor se perde."]},
            {"h": "Duas formas de guardar traduções", "p": [
                "As páginas mais antigas, a inicial e as dos apps, são geradas primeiro como um único documento que contém todos os idiomas ao mesmo tempo. Cada elemento traduzido leva um atributo de idioma. O separador faz então uma cópia por idioma, remove os elementos dos outros e grava o resultado no próprio endereço.",
                "Artigos e guias funcionam ao contrário. Cada um é um dicionário em Python com um bloco por idioma, e o gerador grava cada idioma direto na sua pasta. Isso combina com textos longos, porque quem traduz vê um artigo corrido em vez de parágrafos intercalados com outros três idiomas."],
                "p2": ["Os dois terminam no mesmo formato: o inglês na raiz e os demais idiomas em suas pastas. Uma página que existe em um só idioma, por exemplo um app apenas em turco, usa esse idioma como padrão."]},
            {"h": "Endereços que uma pessoa consegue ler", "p": [
                "Cada idioma tem o próprio endereço, escrito naquele idioma. O artigo em turco fica numa pasta com nome turco e endereço turco, não num endereço em inglês com um código de idioma colado. Por isso o módulo do artigo guarda quatro endereços e o gerador não tenta adivinhá-los.",
                "Links internos pedem cuidado. Um link relativo que funciona na página em inglês pode quebrar uma pasta abaixo. O separador transforma endereços relativos em endereços a partir da raiz e, quando a página existe no mesmo idioma, aponta para ela. Quem lê em português continua em português."]},
            {"h": "O que vai no cabeçalho de cada página", "p": ["Os buscadores descobrem as versões por idioma pelo cabeçalho. Cada página gerada traz:"],
                "ul": [
                    "Um link canônico para ela mesma, para que cópias não concorram entre si.",
                    "Um link alternativo para cada idioma disponível, inclusive o atual.",
                    "Um alternativo padrão apontando para o inglês, ou para o único idioma quando não há inglês.",
                    "Etiquetas de pré-visualização social com a localidade certa e, quando existe, uma imagem no idioma.",
                    "Dados estruturados descrevendo o artigo, o caminho de navegação e as perguntas e respostas."],
                "p2": ["Títulos com mais de cerca de sessenta caracteres são encurtados num ponto natural, como dois-pontos, e as descrições são cortadas no fim de uma frase. O título visível na página continua completo."]},
            {"h": "Um sitemap cujas datas querem dizer algo", "p": [
                "O sitemap lista cada endereço com suas alternativas. O detalhe que me importa é a data da última modificação. Se cada construção carimbasse a data de hoje em todas as páginas, a data não carregaria informação nenhuma.",
                "Por isso o gerador mantém um arquivo pequeno com um resumo do conteúdo de cada endereço. A data muda só quando o resumo muda. Páginas que não existem mais no disco saem do registro, e as marcadas para ficar fora da busca não são listadas. No momento o arquivo tem um pouco mais de quinhentos endereços."]},
            {"h": "Conviver com arquivos gerados no git", "p": [
                "O resultado vai para o repositório, porque a hospedagem o serve como está. No Windows isso gera ruído: muitos arquivos aparecem alterados só por causa do fim de linha. Antes do commit, listo os arquivos cujo conteúdo realmente difere, ignorando o retorno de carro, e adiciono apenas esses.",
                "O mesmo hábito protege de surpresas. Se a mudança de um artigo mostra alterações em páginas que não deveriam mudar, há algum efeito colateral no gerador, e é muito mais fácil notar numa lista curta."]},
            {"h": 'Etiquetas e artigos relacionados sem banco de dados', "p": [
                'Cada artigo pode ter até três etiquetas. A etiqueta é uma chave curta, e o nome visível em cada idioma fica numa única tabela. Se um artigo usar uma chave que não está na tabela, a construção para indicando o artigo, então um erro de digitação não consegue gerar uma etiqueta sem tradução.',
                'A lista de artigos mostra as etiquetas como botões. Algumas linhas de JavaScript escondem os itens que não combinam, e a etiqueta escolhida fica no endereço depois do jogo da velha, de modo que uma lista filtrada pode ser compartilhada. Sem JavaScript, a lista inteira aparece.',
                'No fim de cada artigo o gerador escolhe até seis outros: primeiro os que tratam do mesmo app, depois os adicionados mais recentemente. É uma ordenação simples, calculada na construção, e dá a cada artigo novo links vindos de páginas antigas.']},
            {"h": 'Vídeos que esperam a hora', "p": [
                'Muitos artigos em inglês têm um vídeo narrado. O gerador mantém um pequeno registro com identificadores e horários de publicação e coloca no artigo uma caixa que carrega ao toque, de modo que nenhum player é baixado antes de o leitor pedir.',
                'Os vídeos costumam ser enviados bem antes da estreia. Para esses a caixa é gerada, mas fica oculta, e um script curto a mostra quando o horário de publicação passa. Não preciso reconstruir o site naquele dia, e o leitor nunca vê um player de um vídeo ainda privado.']},
            {"h": "Eu faria assim de novo?", "p": [
                "Para um site desse tamanho, sim. Adicionar um artigo é escrever um módulo e incluir o nome numa lista. Os scripts são simples o bastante para eu ler um mês depois, e não há árvore de dependências para atualizar.",
                "O preço é que cada recurso, das etiquetas aos vídeos incorporados, sou eu que escrevo. Se várias pessoas editassem o site, ou se o conteúdo mudasse muitas vezes por dia, eu procuraria primeiro um gerador pronto. Para uma pessoa só que publica poucas peças de cada vez, alguns scripts são mais fáceis de entender do que uma ferramenta aprendida pela metade."]},
        ],
        "faq": [
            ["Para que serve o hreflang?", "Ele informa aos buscadores quais endereços são a mesma página em outros idiomas, para que mostrem o certo a cada visitante."],
            ["Cada idioma deve ter seu próprio endereço?", "Sim. Trocar o texto com JavaScript num único endereço deixa o buscador com apenas uma versão para indexar."],
            ["Quando a data do sitemap deve mudar?", "Só quando o conteúdo daquela página muda. Uma data que muda a cada construção não diz nada ao rastreador."],
            ["Preciso de um gerador de sites estáticos?", "Não para um site pequeno. Alguns scripts bastam se você aceitar escrever os recursos."],
        ],
    },
}
