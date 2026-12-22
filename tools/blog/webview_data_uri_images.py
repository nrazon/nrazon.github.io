# Yazi: gomulu resimli HTML sayfayi Android ve iOS'ta gostermek. Kaynak: MedyaFobi/shared/.../ui/Pages.kt, HtmlView.android.kt, HtmlView.ios.kt, app/.../IosShots.kt (82 resim, referanslar sayfasinda 70 img, ~700 KB).
POST = {"tags": ["android", "ios", "compose"],
    "id": "webview-data-uri-images", "app": "medyafobi", "date": "2026-11-30",
    "en": {
        "slug": "show-local-html-with-images-on-android-and-ios-data-uris",
        "title": "Local HTML With Images on Android and iOS: Use Data URIs",
        "desc": "Showing bundled HTML pages with many images in Compose Multiplatform: inline the images as data URIs, then use WebView and WKWebView.",
        "intro": "An old app of mine shows a few bundled HTML pages with pictures, including one page with seventy logos. When I moved it to Compose Multiplatform, both platforms had to render the same pages from the same files. Turning the images into data URIs made that simple.",
        "sections": [
            {"h": "The problem with relative image paths", "p": [
                "The pages are ordinary HTML fragments with image tags that name a file next to them. In the old Android app those files sat in the assets folder, and a web view could be pointed at it.",
                "In a Compose Multiplatform module the files live in the shared resources. They are read through a function that returns bytes. I did not want to depend on where each platform keeps them on disk, or to write two different ways of turning a resource name into a file address."]},
            {"h": "Inline the images before showing the page", "p": [
                "The solution is to give the web view a single self contained string. Before rendering, a short function walks through the HTML, finds every source attribute that is a plain relative name and reads that file from the resources. It then replaces the name with a data URI: the media type, followed by the file contents encoded in base64.",
                "The pattern skips anything that already contains a colon, so web addresses and existing data URIs are left alone. If a file cannot be read, that attribute stays as it was and the rest of the page still renders. The base64 encoder in the Kotlin standard library is enough, so no extra dependency is needed."]},
            {"h": "What it costs", "p": [
                "Base64 makes data about a third larger. That matters for big photographs and hardly at all for small logos. My whole set is eighty two images and roughly seven hundred kilobytes, and only the images of the open page are encoded.",
                "The work runs in a coroutine when the page opens, and the result is remembered for that page, so scrolling and recomposition do not repeat it. For pages with many large photos I would not use this approach. I would copy the files to a cache folder or serve them through a custom scheme handler."]},
            {"h": "One function builds the page", "p": [
                "The same function wraps the fragment in a complete document on both platforms. It adds the viewport tag and a small style sheet with the colours of the current theme, so the page follows light and dark mode.",
                "Two details of the old content are handled with style rules and not by editing the files. The heading that repeats the screen title is hidden. On the references page the logos are laid out three to a row on white cards, so that dark logos stay visible on a dark background."]},
            {"h": "The Android side", "p": [
                "The Android implementation is a WebView inside an AndroidView. It loads the string with a base address of the website, so any remaining relative link resolves to the real site.",
                "JavaScript is switched off, because these pages do not need it. A tap on a link is intercepted and opened outside the app, which keeps the web view from turning into a small browser with no address bar."]},
            {"h": "The iOS side", "p": [
                "On iOS the same string goes into a WKWebView with JavaScript disabled in the page preferences, and again with the website as the base address. A navigation delegate cancels link activations and hands the address to the app, which opens it outside.",
                "Two things are easy to miss. The web view holds its navigation delegate only weakly, so the composable must keep its own reference, or links silently stop working. And the update block runs more often than expected, so it loads the string only when it differs from the last one."],
                "p2": ["The view is also made transparent, with its scroll view background cleared, so the theme colour behind it shows through while the page loads."]},
            {"h": 'Walking through the function', "p": [
                'The function keeps a position in the original text and a buffer for the result. For each match it reads the file, and only if that succeeds does it copy the text up to the match, followed by the new source attribute. At the end it appends whatever is left. A failed read is simply skipped, so the original attribute is copied along with the rest.',
                'The media type is chosen from the file extension: PNG files are declared as PNG and everything else as JPEG, which matches the two formats in these pages. If your content mixes more formats, that line needs to know about them, because a wrong type can leave an image blank on one platform and not the other.',
                'The function is a suspending function, since reading shared resources is asynchronous. That is why the conversion happens in a coroutine and not while the screen is being composed.']},
            {"h": 'Theme changes and recomposition', "p": [
                'While the page is being prepared the screen draws nothing for a moment. Once the inlined text is ready, the full document is built from it and from the current colours. Both the content and the dark mode flag are keys of the remembered value, so switching the system theme rebuilds the document without reading the files again.',
                'The iOS view then compares the new string with the last one it loaded; the Android wrapper in this app has no such check. Without that comparison, any unrelated recomposition could reload the page and throw the reader back to the top, which is the sort of bug that only appears when someone is halfway down a long page.']},
            {"h": "Testing without a phone", "p": [
                "My store screenshots are produced by a test that runs on the computer. There the page is rendered with a base element that points at the resource folder on disk, so the same page builder can be used without inlining. That works because the test knows the real path.",
                "That is exactly the difference between the two situations. When you control the file location, a base address is fine. Inside an installed app on two platforms, a self contained string removes a whole class of path problems."]},
        ],
        "faq": [
            ["What is a data URI?", "An address that contains the data itself, written as data, a media type, and usually base64 text. The browser needs no separate file."],
            ["Does inlining slow the page down?", "For small images the effect is small. For large photographs the encoding and the longer string can be noticeable."],
            ["Do I need JavaScript for this?", "No. The HTML is prepared in Kotlin before it reaches the web view."],
            ["Can the same Kotlin code serve both platforms?", "The preparation can. Only the small view wrapper differs: WebView on Android and WKWebView on iOS."],
        ],
    },
    "tr": {
        "slug": "resimli-yerel-html-sayfayi-android-ve-ios-ta-data-uri-ile-gostermek",
        "title": "Resimli Yerel HTML'i Android ve iOS'ta Göstermek: Data URI",
        "desc": "Compose Multiplatform'da bol resimli gömülü HTML sayfaları göstermek: resimleri data URI olarak içine göm, sonra WebView ve WKWebView kullan.",
        "intro": "Eski bir uygulamam resimli birkaç gömülü HTML sayfası gösteriyor; bunlardan birinde yetmiş logo var. Uygulamayı Compose Multiplatform'a taşırken iki platformun da aynı dosyalardan aynı sayfaları çizmesi gerekiyordu. Resimleri data URI'ye çevirmek bunu kolaylaştırdı.",
        "sections": [
            {"h": "Göreli resim yollarının sorunu", "p": [
                "Sayfalar, yanlarındaki bir dosyanın adını veren resim etiketleri olan sıradan HTML parçaları. Eski Android uygulamasında bu dosyalar assets klasöründeydi ve web görünümü oraya yöneltilebiliyordu.",
                "Compose Multiplatform modülünde dosyalar ortak kaynaklarda duruyor ve bayt döndüren bir fonksiyonla okunuyor. Her platformun bunları diskte nerede tuttuğuna bağımlı olmak ya da bir kaynak adını dosya adresine çevirmenin iki ayrı yolunu yazmak istemedim."]},
            {"h": "Sayfayı göstermeden önce resimleri içine gömmek", "p": [
                "Çözüm web görünümüne kendi kendine yeten tek bir metin vermek. Çizimden önce kısa bir fonksiyon HTML'i geziyor, düz göreli ad olan her kaynak niteliğini buluyor ve o dosyayı kaynaklardan okuyor. Sonra adın yerine bir data URI koyuyor: önce ortam türü, ardından base64 ile kodlanmış dosya içeriği.",
                "Kalıp içinde iki nokta geçen her şeyi atlıyor; böylece web adreslerine ve zaten data URI olanlara dokunulmuyor. Bir dosya okunamazsa o nitelik olduğu gibi kalıyor ve sayfanın geri kalanı yine çiziliyor. Kotlin standart kütüphanesindeki base64 kodlayıcı yeterli, ek bağımlılık gerekmiyor."]},
            {"h": "Bedeli ne", "p": [
                "Base64 veriyi yaklaşık üçte bir büyütür. Büyük fotoğraflarda bu önemlidir, küçük logolarda neredeyse hiç. Benim bütün resimlerim seksen iki tane ve kabaca yedi yüz kilobayt; üstelik yalnız açılan sayfanın resimleri kodlanıyor.",
                "İş sayfa açılırken bir eşyordamda yapılıyor ve sonuç o sayfa için saklanıyor; kaydırma ve yeniden çizim işi tekrarlatmıyor. Bol büyük fotoğraflı sayfalarda bu yöntemi kullanmazdım. Dosyaları önbellek klasörüne kopyalar ya da özel bir şema işleyicisiyle sunardım."]},
            {"h": "Sayfayı tek fonksiyon kuruyor", "p": [
                "Aynı fonksiyon iki platformda da parçayı tam bir belgeye sarıyor. Görünüm alanı etiketini ve güncel temanın renklerini taşıyan küçük bir stil sayfasını ekliyor; böylece sayfa açık ve koyu temaya uyuyor.",
                "Eski içeriğin iki ayrıntısı dosyalar değiştirilmeden stil kurallarıyla halloluyor. Ekran başlığını tekrar eden başlık gizleniyor. Referanslar sayfasında logolar beyaz kartlar üzerinde sıraya üçer diziliyor; koyu renkli logolar koyu zeminde de görünür kalıyor."]},
            {"h": "Android tarafı", "p": [
                "Android uygulaması, AndroidView içinde bir WebView. Metni sitenin adresini temel adres yaparak yüklüyor; geride kalan göreli bir bağlantı varsa gerçek siteye çözülüyor.",
                "Bu sayfaların ihtiyacı olmadığı için JavaScript kapalı. Bağlantıya dokunuş yakalanıp uygulamanın dışında açılıyor; böylece web görünümü adres çubuğu olmayan küçük bir tarayıcıya dönüşmüyor."]},
            {"h": "iOS tarafı", "p": [
                "iOS'ta aynı metin, sayfa ayarlarında JavaScript kapatılmış bir WKWebView'a, yine sitenin adresi temel adres yapılarak veriliyor. Bir gezinme temsilcisi bağlantı etkinleştirmelerini iptal edip adresi uygulamaya iletiyor, uygulama da dışarıda açıyor.",
                "Gözden kaçması kolay iki şey var. Web görünümü gezinme temsilcisini yalnız zayıf bir bağla tutuyor; bileşenin kendi referansını saklaması gerekiyor, yoksa bağlantılar sessizce çalışmaz oluyor. Ayrıca güncelleme bloğu beklenenden sık çalışıyor, bu yüzden metin yalnız öncekinden farklıysa yeniden yükleniyor."],
                "p2": ["Görünüm ayrıca saydam yapılıyor ve kaydırma görünümünün zemini temizleniyor; sayfa yüklenirken arkadaki tema rengi görünüyor."]},
            {"h": 'Fonksiyonun içinden geçmek', "p": [
                'Fonksiyon özgün metinde bir konum ve sonuç için bir tampon tutuyor. Her eşleşmede dosyayı okuyor ve ancak başarırsa eşleşmeye kadarki metni, ardından yeni kaynak niteliğini kopyalıyor. En sonda kalan ne varsa ekliyor. Okunamayan dosya atlanıyor; özgün nitelik de metnin geri kalanıyla birlikte kopyalanmış oluyor.',
                'Ortam türü dosya uzantısından seçiliyor: PNG dosyaları PNG, geri kalan her şey JPEG olarak bildiriliyor; bu sayfalardaki iki biçime uyuyor. İçeriğinizde daha fazla biçim varsa o satırın bunları bilmesi gerekir, çünkü yanlış tür bir resmi bir platformda boş bırakıp diğerinde bırakmayabilir.',
                'Ortak kaynakları okumak eşzamansız olduğu için fonksiyon askıya alınabilen bir fonksiyon. Dönüşümün ekran kurulurken değil bir eşyordamda yapılmasının nedeni bu.']},
            {"h": 'Tema değişimi ve yeniden çizim', "p": [
                'Sayfa hazırlanırken ekran bir an hiçbir şey çizmiyor. Resimleri gömülmüş metin hazır olunca tam belge ondan ve güncel renklerden kuruluyor. Hem içerik hem koyu tema bayrağı saklanan değerin anahtarı; sistem teması değişince dosyalar yeniden okunmadan belge yeniden kuruluyor.',
                'iOS görünümü ayrıca yeni metni en son yüklediğiyle karşılaştırıyor; bu uygulamadaki Android sarmalayıcısında böyle bir denetim yok. Bu karşılaştırma olmasa ilgisiz herhangi bir yeniden çizim sayfayı yeniden yükleyip okuyucuyu en başa atabilirdi; yalnız uzun bir sayfanın ortasındayken ortaya çıkan türden bir hata.']},
            {"h": "Telefonsuz denemek", "p": [
                "Mağaza ekran görüntülerimi bilgisayarda çalışan bir test üretiyor. Orada sayfa, diskteki kaynak klasörünü gösteren bir temel adres öğesiyle çiziliyor; aynı sayfa kurucu resimler gömülmeden kullanılabiliyor. Test gerçek yolu bildiği için bu çalışıyor.",
                "İki durum arasındaki fark tam da bu. Dosyanın yeri sizin denetiminizdeyse temel adres yeterli. İki platformda kurulu bir uygulamanın içinde ise kendi kendine yeten bir metin, yol sorunlarının bütün bir sınıfını ortadan kaldırıyor."]},
        ],
        "faq": [
            ["Data URI nedir?", "Verinin kendisini içeren adres: data sözcüğü, ortam türü ve çoğunlukla base64 metni. Tarayıcının ayrı bir dosyaya ihtiyacı olmaz."],
            ["Resimleri gömmek sayfayı yavaşlatır mı?", "Küçük resimlerde etkisi azdır. Büyük fotoğraflarda kodlama ve uzayan metin hissedilebilir."],
            ["Bunun için JavaScript gerekir mi?", "Hayır. HTML, web görünümüne ulaşmadan önce Kotlin'de hazırlanır."],
            ["Aynı Kotlin kodu iki platforma da yeter mi?", "Hazırlık kısmı yeter. Yalnız küçük görünüm sarmalayıcısı farklıdır: Android'de WebView, iOS'ta WKWebView."],
        ],
    },
    "es": {
        "slug": "mostrar-html-local-con-imagenes-en-android-e-ios-con-data-uri",
        "title": "HTML local con imágenes en Android e iOS: usa data URI",
        "desc": "Mostrar páginas HTML incluidas y con muchas imágenes en Compose Multiplatform: incrusta las imágenes como data URI y usa WebView y WKWebView.",
        "intro": "Una app antigua mía muestra unas pocas páginas HTML incluidas con imágenes, entre ellas una con setenta logotipos. Al pasarla a Compose Multiplatform, las dos plataformas tenían que dibujar las mismas páginas desde los mismos archivos. Convertir las imágenes en data URI lo hizo sencillo.",
        "sections": [
            {"h": "El problema de las rutas relativas", "p": [
                "Las páginas son fragmentos HTML corrientes con etiquetas de imagen que nombran un archivo situado al lado. En la app antigua de Android esos archivos estaban en la carpeta de assets y se podía apuntar la vista web hacia ella.",
                "En un módulo de Compose Multiplatform los archivos están en los recursos compartidos y se leen con una función que devuelve bytes. No quería depender de dónde guarda cada plataforma esos archivos, ni escribir dos formas distintas de convertir el nombre de un recurso en una dirección de archivo."]},
            {"h": "Incrustar las imágenes antes de mostrar la página", "p": [
                "La solución es entregar a la vista web una única cadena autosuficiente. Antes de dibujar, una función corta recorre el HTML, encuentra cada atributo de origen que sea un nombre relativo simple y lee ese archivo de los recursos. Luego sustituye el nombre por un data URI: el tipo de contenido seguido del archivo codificado en base64.",
                "El patrón se salta todo lo que ya contenga dos puntos, así que las direcciones web y los data URI existentes no se tocan. Si un archivo no puede leerse, ese atributo queda como estaba y el resto de la página se muestra igual. El codificador base64 de la biblioteca estándar de Kotlin basta, sin dependencias extra."]},
            {"h": "Lo que cuesta", "p": [
                "Base64 agranda los datos aproximadamente un tercio. Importa en fotografías grandes y casi nada en logotipos pequeños. Todo mi conjunto son ochenta y dos imágenes y unos setecientos kilobytes, y solo se codifican las de la página abierta.",
                "El trabajo se hace en una corrutina al abrir la página y el resultado se recuerda para ella, así que desplazarse o recomponer no lo repite. Para páginas con muchas fotos grandes no usaría este método: copiaría los archivos a una carpeta de caché o los serviría con un manejador de esquema propio."]},
            {"h": "Una función construye la página", "p": [
                "La misma función envuelve el fragmento en un documento completo en las dos plataformas. Añade la etiqueta de viewport y una pequeña hoja de estilo con los colores del tema actual, de modo que la página sigue el modo claro y oscuro.",
                "Dos detalles del contenido antiguo se resuelven con reglas de estilo y sin editar los archivos. El encabezado que repite el título de la pantalla se oculta. En la página de referencias los logotipos se colocan de tres en tres sobre tarjetas blancas, para que los oscuros sigan viéndose sobre fondo oscuro."]},
            {"h": "El lado de Android", "p": [
                "La implementación de Android es un WebView dentro de un AndroidView. Carga la cadena con la dirección del sitio como base, así que cualquier enlace relativo que quede se resuelve contra la web real.",
                "JavaScript está desactivado porque estas páginas no lo necesitan. El toque en un enlace se intercepta y se abre fuera de la app, para que la vista web no se convierta en un pequeño navegador sin barra de direcciones."]},
            {"h": "El lado de iOS", "p": [
                "En iOS la misma cadena va a un WKWebView con JavaScript desactivado en las preferencias de la página, también con el sitio como dirección base. Un delegado de navegación cancela la activación de enlaces y entrega la dirección a la app, que la abre fuera.",
                "Hay dos cosas fáciles de pasar por alto. La vista web guarda su delegado solo con una referencia débil, así que el componente debe conservar la suya o los enlaces dejan de funcionar sin aviso. Y el bloque de actualización se ejecuta más de lo esperado, por eso solo vuelve a cargar si la cadena cambió."],
                "p2": ["La vista también se hace transparente y se limpia el fondo de su vista de desplazamiento, para que se vea el color del tema mientras carga."]},
            {"h": 'Recorrido por la función', "p": [
                'La función mantiene una posición en el texto original y un búfer para el resultado. En cada coincidencia lee el archivo y solo si lo consigue copia el texto hasta ella, seguido del nuevo atributo de origen. Al final añade lo que quede. Una lectura fallida se salta, así que el atributo original se copia con el resto.',
                'El tipo de contenido se elige por la extensión: los PNG se declaran como PNG y todo lo demás como JPEG, que son los dos formatos de estas páginas. Si tu contenido mezcla más formatos, esa línea tiene que conocerlos, porque un tipo equivocado puede dejar una imagen en blanco en una plataforma y no en la otra.',
                'Como leer recursos compartidos es asíncrono, la función es suspendible. Por eso la conversión ocurre en una corrutina y no mientras se compone la pantalla.']},
            {"h": 'Cambios de tema y recomposición', "p": [
                'Mientras se prepara la página la pantalla no dibuja nada durante un instante. Cuando el texto con las imágenes está listo, el documento completo se construye a partir de él y de los colores actuales. Tanto el contenido como el indicador de modo oscuro son claves del valor recordado, así que cambiar el tema del sistema reconstruye el documento sin volver a leer los archivos.',
                'La vista de iOS compara además la cadena nueva con la última que cargó; el envoltorio de Android de esta app no tiene esa comprobación. Sin esa comparación, cualquier recomposición ajena podría recargar la página y devolver al lector al principio, el tipo de error que solo aparece cuando alguien va por la mitad de una página larga.']},
            {"h": "Probar sin teléfono", "p": [
                "Las capturas para la tienda las genera una prueba que se ejecuta en el ordenador. Allí la página se dibuja con un elemento base que apunta a la carpeta de recursos en disco, de modo que se usa el mismo constructor de páginas sin incrustar nada. Funciona porque la prueba conoce la ruta real.",
                "Esa es justamente la diferencia entre los dos casos. Si controlas dónde está el archivo, una dirección base sirve. Dentro de una app instalada en dos plataformas, una cadena autosuficiente elimina toda una familia de problemas de rutas."]},
        ],
        "faq": [
            ["¿Qué es un data URI?", "Una dirección que contiene los propios datos: la palabra data, un tipo de contenido y normalmente texto en base64. El navegador no necesita otro archivo."],
            ["¿Incrustar las imágenes ralentiza la página?", "Con imágenes pequeñas el efecto es pequeño. Con fotografías grandes, la codificación y la cadena larga pueden notarse."],
            ["¿Hace falta JavaScript?", "No. El HTML se prepara en Kotlin antes de llegar a la vista web."],
            ["¿Sirve el mismo código Kotlin para las dos plataformas?", "La preparación sí. Solo cambia el pequeño envoltorio de la vista: WebView en Android y WKWebView en iOS."],
        ],
    },
    "pt": {
        "slug": "mostrar-html-local-com-imagens-no-android-e-ios-com-data-uri",
        "title": "HTML local com imagens no Android e iOS: use data URI",
        "desc": "Mostrar páginas HTML embutidas e cheias de imagens no Compose Multiplatform: incorpore as imagens como data URI e use WebView e WKWebView.",
        "intro": "Um app antigo meu mostra algumas páginas HTML embutidas com imagens, entre elas uma com setenta logotipos. Ao levá-lo para o Compose Multiplatform, as duas plataformas precisavam desenhar as mesmas páginas a partir dos mesmos arquivos. Transformar as imagens em data URI simplificou tudo.",
        "sections": [
            {"h": "O problema dos caminhos relativos", "p": [
                "As páginas são trechos HTML comuns, com etiquetas de imagem que citam um arquivo ao lado. No app antigo de Android esses arquivos ficavam na pasta de assets e dava para apontar a visualização web para ela.",
                "Num módulo do Compose Multiplatform os arquivos ficam nos recursos compartilhados e são lidos por uma função que devolve bytes. Eu não queria depender de onde cada plataforma guarda esses arquivos, nem escrever duas maneiras diferentes de transformar o nome de um recurso num endereço de arquivo."]},
            {"h": "Incorporar as imagens antes de mostrar a página", "p": [
                "A solução é entregar à visualização web uma única string que se basta. Antes de desenhar, uma função curta percorre o HTML, encontra cada atributo de origem que seja um nome relativo simples e lê esse arquivo dos recursos. Depois troca o nome por um data URI: o tipo de conteúdo seguido do arquivo codificado em base64.",
                "O padrão ignora tudo o que já contém dois-pontos, então endereços web e data URI existentes ficam como estão. Se um arquivo não puder ser lido, aquele atributo permanece e o resto da página aparece do mesmo jeito. O codificador base64 da biblioteca padrão do Kotlin é suficiente, sem dependência extra."]},
            {"h": "Quanto custa", "p": [
                "O base64 aumenta os dados em cerca de um terço. Isso pesa em fotografias grandes e quase nada em logotipos pequenos. Meu conjunto inteiro são oitenta e duas imagens e cerca de setecentos kilobytes, e só as da página aberta são codificadas.",
                "O trabalho roda numa corrotina quando a página abre e o resultado é guardado para ela, então rolar ou recompor não repete nada. Para páginas com muitas fotos grandes eu não usaria esse método: copiaria os arquivos para uma pasta de cache ou os serviria por um tratador de esquema próprio."]},
            {"h": "Uma função monta a página", "p": [
                "A mesma função envolve o trecho num documento completo nas duas plataformas. Ela acrescenta a etiqueta de viewport e uma pequena folha de estilo com as cores do tema atual, de modo que a página acompanha o modo claro e escuro.",
                "Dois detalhes do conteúdo antigo são resolvidos com regras de estilo, sem editar os arquivos. O título que repete o nome da tela fica oculto. Na página de referências, os logotipos aparecem três por linha sobre cartões brancos, para que os escuros continuem visíveis num fundo escuro."]},
            {"h": "O lado do Android", "p": [
                "A implementação no Android é um WebView dentro de um AndroidView. Ele carrega a string usando o endereço do site como base, então qualquer link relativo que reste se resolve para o site real.",
                "O JavaScript fica desligado porque essas páginas não precisam dele. O toque num link é interceptado e aberto fora do app, para que a visualização web não vire um navegador pequeno e sem barra de endereços."]},
            {"h": "O lado do iOS", "p": [
                "No iOS a mesma string vai para um WKWebView com JavaScript desativado nas preferências da página, também com o site como endereço base. Um delegado de navegação cancela a ativação de links e entrega o endereço ao app, que o abre fora.",
                "Há duas coisas fáceis de esquecer. A visualização web guarda o delegado só com uma referência fraca, então o componente precisa manter a sua, ou os links param de funcionar sem aviso. E o bloco de atualização roda mais vezes do que se espera, por isso só recarrega quando a string muda."],
                "p2": ["A visualização também fica transparente, com o fundo da área de rolagem limpo, para que a cor do tema apareça enquanto a página carrega."]},
            {"h": 'Passando pela função', "p": [
                'A função mantém uma posição no texto original e um buffer para o resultado. A cada ocorrência ela lê o arquivo e, só se conseguir, copia o texto até ali, seguido do novo atributo de origem. No final acrescenta o que sobrar. Uma leitura que falha é pulada, e o atributo original é copiado junto com o resto.',
                'O tipo de conteúdo é escolhido pela extensão: arquivos PNG são declarados como PNG e todo o resto como JPEG, que são os dois formatos dessas páginas. Se o seu conteúdo mistura mais formatos, essa linha precisa conhecê-los, porque um tipo errado pode deixar uma imagem em branco numa plataforma e não na outra.',
                'Como ler recursos compartilhados é assíncrono, a função é suspensível. Por isso a conversão acontece numa corrotina e não enquanto a tela está sendo composta.']},
            {"h": 'Troca de tema e recomposição', "p": [
                'Enquanto a página é preparada, a tela não desenha nada por um instante. Quando o texto com as imagens fica pronto, o documento completo é montado a partir dele e das cores atuais. Tanto o conteúdo quanto o indicador de modo escuro são chaves do valor lembrado, então mudar o tema do sistema reconstrói o documento sem ler os arquivos de novo.',
                'A visualização do iOS também compara a string nova com a última que carregou; o invólucro de Android deste app não tem essa verificação. Sem essa comparação, qualquer recomposição sem relação poderia recarregar a página e jogar o leitor de volta ao topo, o tipo de defeito que só aparece quando alguém está no meio de uma página longa.']},
            {"h": "Testar sem telefone", "p": [
                "As capturas de tela da loja são geradas por um teste que roda no computador. Ali a página é desenhada com um elemento base apontando para a pasta de recursos no disco, de modo que o mesmo montador de páginas é usado sem incorporar nada. Funciona porque o teste conhece o caminho real.",
                "Essa é exatamente a diferença entre as duas situações. Quando você controla onde o arquivo está, um endereço base resolve. Dentro de um app instalado em duas plataformas, uma string que se basta elimina toda uma família de problemas de caminho."]},
        ],
        "faq": [
            ["O que é um data URI?", "Um endereço que contém os próprios dados: a palavra data, um tipo de conteúdo e em geral texto em base64. O navegador não precisa de outro arquivo."],
            ["Incorporar as imagens deixa a página lenta?", "Com imagens pequenas o efeito é pequeno. Com fotografias grandes, a codificação e a string longa podem ser sentidas."],
            ["É preciso JavaScript?", "Não. O HTML é preparado em Kotlin antes de chegar à visualização web."],
            ["O mesmo código Kotlin serve para as duas plataformas?", "A preparação sim. Só muda o pequeno invólucro da visualização: WebView no Android e WKWebView no iOS."],
        ],
    },
}

# Dalga 5 eki (22.12.2026): kisa cevap, tam hata metni, akis semasi, dogrulama komutu
_W5 = {'en': {'tldr': 'Bundled HTML with relative image names shows broken pictures in a shared resources setup. Replace each relative src with a base64 data URI before loading the string into WebView or WKWebView; fine for small images, heavy for large photos.', 'alt': 'The HTML fragment has its relative image names replaced by data URIs, then the same string goes to both web views', 'cap': 'One string for both platforms.'}, 'tr': {'tldr': "Göreli resim adlı gömülü HTML, ortak kaynak düzeninde kırık resim gösterir. Dizeyi WebView ya da WKWebView'a yüklemeden önce her göreli src'yi base64 data URI ile değiştir; küçük resimlerde iyi, büyük fotoğraflarda ağır.", 'alt': 'HTML parçasındaki göreli resim adları data URI ile değiştirilir, aynı dize iki web görünümüne gider', 'cap': 'İki platform için tek dize.'}, 'es': {'tldr': 'El HTML incluido en la app con nombres de imagen relativos muestra imágenes rotas si los recursos son compartidos. Sustituye cada src relativo por un data URI en base64 antes de cargar la cadena en WebView o WKWebView; va bien con imágenes pequeñas y pesa con fotos grandes.', 'alt': 'Los nombres relativos de imagen se sustituyen por data URI y la misma cadena va a las dos vistas web', 'cap': 'Una cadena para las dos plataformas.'}, 'pt': {'tldr': 'HTML embutido com nomes de imagem relativos mostra imagens quebradas quando os recursos são compartilhados. Troque cada src relativo por um data URI em base64 antes de carregar a string no WebView ou no WKWebView; bom para imagens pequenas, pesado para fotos grandes.', 'alt': 'Os nomes relativos de imagem viram data URI e a mesma string vai para as duas visualizações web', 'cap': 'Uma string para as duas plataformas.'}}
for _l, _d in _W5.items():
    _c = POST[_l]; _s = _c['sections']; assert len(_s) == 9, len(_s)
    _c['tldr'] = _d['tldr']
    _s[1]['fig'] = {'img': 'flow.{lang}.webp', 'alt': _d['alt'], 'cap': _d['cap']}
    assert not _s[1].get('code'); _s[1]['code'] = '<!-- before -->\n<img src="logo.png">\n<!-- after -->\n<img src="data:image/png;base64,iVBORw0KGgo...">'
POST['updated'] = '2026-12-22'
