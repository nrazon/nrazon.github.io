# Yazi: render'dan oyuna: sprite atlasi, katmanli sahne, boyut butcesi. Kaynak: Pathkins/tools/make_art.py, shared/.../ui/Scene.kt, SceneData.kt, files/art (30.11: 21 MB, 478 dosya), market_assets/art_raw 393 MB.
POST = {"tags": ["compose", "game-design", "android"],
    "id": "sprite-atlas-layered-scene", "app": None, "date": "2026-11-30",
    "en": {
        "slug": "blender-renders-to-compose-sprite-atlas-and-layered-scene",
        "title": "From Blender Renders to Compose: Sprite Atlas and Layers",
        "desc": "How 3D renders become a 2D game scene in Compose: WebP sprite atlases, background layers for depth, a small layout file and a size budget.",
        "intro": "The walking game I am building looks three dimensional but draws only flat images. Blender renders the pieces, a Python script packs them and Compose puts them together. This is the path from a render to a frame on screen, with the numbers that shaped it.",
        "sections": [
            {"h": "Two folders with different rules", "p": [
                "The raw renders stay outside git. Today that folder is close to four hundred megabytes of PNG files, and it can be produced again from the Blender scripts. The folder that ships with the app is in the repository: about twenty one megabytes in under five hundred files.",
                "One Python script connects them. It deletes the output folder and builds it again from the raw renders, which keeps it honest: nothing stays in the app that no longer has a source. The price is that a full run takes around twenty minutes on my machine, so a stopped run has to be restored from git."]},
            {"h": "Animation as an atlas", "p": [
                "Each companion has four animations: idle, walking seen from behind, joy and sleep. Every animation is twenty four rendered frames. The script resizes each frame to 420 pixels and pastes them into one image, six columns by four rows.",
                "In the game, drawing a frame means choosing a rectangle inside that image. The column is the frame number modulo six and the row is the frame number divided by six. There is one file to load per animation instead of twenty four.",
                "The memory cost is the part to watch. An atlas of that size is 2520 by 1680 pixels, which is about seventeen megabytes once decoded, however small the file is on disk. So screens that show several companions at once use a second, smaller atlas of 260 pixel frames, and lists use a single thumbnail."]},
            {"h": "A scene in layers", "p": [
                "A viewpoint is rendered as three separate images: far, middle and front. Between them the game draws other things. The object found at a stop sits on the middle layer, the companion walks in front of it, and the front leaves are drawn last, so the character really is inside the landscape.",
                "The same viewpoint exists for morning and evening. The companion is not rendered twice: in the evening a colour matrix warms it by reducing green and blue a little."]},
            {"h": "Cheap depth", "p": [
                "Layers also give a sense of depth when the phone tilts. The far layer moves a few pixels, the middle layer stays still and the front layer moves the most. The moving layers are drawn slightly larger than the screen so that no edge opens up.",
                "The front layer also sways by under half a degree on a slow sine wave. It is a very small effect, and it is what makes a still picture feel like a place with air in it. To be honest about the tilt: on my own phone only the front layer visibly moves."]},
            {"h": "A layout file instead of guesses", "p": [
                "The renderer knows where things are, so it writes that down. A small text file records, for a design area of 1080 by 2340, the box of each object, the ground point of each companion, and for every viewpoint a list of points along the path with their depth.",
                "The size of the companion on screen follows from that depth and the focal length of the camera. Nothing is placed by eye in the app code. When a viewpoint is rendered again, the numbers come with it."]},
            {"h": "Cleaning renders before they ship", "p": [
                "Raw renders need small repairs, and doing them in the script means they are never done by hand twice:"],
                "ul": [
                    "Very faint pixels left by the shadow catcher are removed, so objects have no grey haze around them.",
                    "Objects are cropped to their content, with one shared box for morning and evening so they do not jump.",
                    "The ground line of each companion is measured from the first idle frame.",
                    "Distant hills in the evening get a blue grey tint with a soft mask.",
                    "Stickers for the journal get a white outline and a soft shadow, drawn with image filters."]},
            {"h": 'Timing and the ground under the feet', "p": [
                'Each animation has its own frame duration. Idle moves slowly, at 110 milliseconds a frame, walking and joy are quicker at 75, and sleep is the slowest at 160. The current frame is simply the elapsed time divided by that duration, wrapped around twenty four.',
                'A rendered character has no contact shadow once it is cut out, so it can look as if it floats. The game draws a soft dark ellipse under the feet, a little under half as wide as the companion. It is one line of drawing code and it does more for the sense of weight than any extra frame.',
                'The sky is not rendered at all. It is a vertical gradient drawn in code, with one pair of colours for the morning and another for the evening. A gradient costs almost nothing, while a rendered sky would be a large image for something with no detail.']},
            {"h": 'Adding a new region', "p": [
                'The game now has six regions. Each one has the same shape of data: three viewpoints in two times of day, three layers each, its own objects, a map and a few postcards. The path and the height of the ground are kept identical to the first region, so the layout numbers and the walking logic keep working.',
                'That decision was the most useful one in the whole pipeline. A new region is mostly a new set of renders and an export step, not new code, and the tests complain if a picture or a text that a region needs is missing.']},
            {"h": "What I would keep", "p": [
                "Everything is exported as WebP with transparency, with quality set per kind of image: a little lower for large backgrounds, higher for small objects that are looked at closely.",
                "The approach suits a game where the camera never moves freely. It would be the wrong choice if players could rotate the world. Within that limit, a phone draws a handful of images per frame, and all the expensive lighting was paid for once, on my computer."]},
        ],
        "faq": [
            ["What is a sprite atlas?", "One image that holds many animation frames in a grid. The game draws one rectangle of it at a time."],
            ["Does a small file mean small memory use?", "No. A decoded image uses memory according to its pixel size, usually four bytes per pixel."],
            ["How do 2D layers create depth?", "By moving the near layer more than the far one when the view shifts, and by drawing characters between layers."],
            ["Why generate the layout file from the renderer?", "So that positions stay correct when a scene is rendered again, without editing numbers in the app by hand."],
        ],
    },
    "tr": {
        "slug": "blender-renderindan-compose-a-sprite-atlasi-ve-katmanli-sahne",
        "title": "Blender Render'ından Compose'a: Sprite Atlası ve Katmanlar",
        "desc": "3B render'lar Compose'da 2B oyun sahnesine nasıl dönüşüyor: WebP sprite atlasları, derinlik için arka plan katmanları, yerleşim dosyası ve boyut.",
        "intro": "Üzerinde çalıştığım yürüyüş oyunu üç boyutlu görünüyor ama yalnız düz resim çiziyor. Parçaları Blender üretiyor, bir Python betiği paketliyor, Compose bir araya getiriyor. Render'dan ekrandaki kareye giden yolu ve onu şekillendiren sayıları anlatıyorum.",
        "sections": [
            {"h": "Kuralları farklı iki klasör", "p": [
                "Ham render'lar git'in dışında duruyor. Bugün o klasör dört yüz megabayta yakın PNG dosyası ve Blender betiklerinden yeniden üretilebiliyor. Uygulamayla giden klasör ise depoda: beş yüzden az dosyada yaklaşık yirmi bir megabayt.",
                "İkisini tek bir Python betiği bağlıyor. Çıktı klasörünü silip ham render'lardan baştan kuruyor; bu da onu dürüst tutuyor: kaynağı kalmamış hiçbir şey uygulamada kalmıyor. Bedeli, tam bir çalıştırmanın benim bilgisayarımda yirmi dakika civarında sürmesi; yarıda kesilirse klasörü git'ten geri almak gerekiyor."]},
            {"h": "Atlas olarak animasyon", "p": [
                "Her yoldaşın dört animasyonu var: bekleme, arkadan görünen yürüyüş, sevinç ve uyku. Her animasyon yirmi dört render karesi. Betik her kareyi 420 piksele küçültüp altı sütun dört satırlık tek bir resme yapıştırıyor.",
                "Oyunda bir kareyi çizmek o resmin içinde bir dikdörtgen seçmek demek. Sütun, kare numarasının altıya bölümünden kalan; satır ise kare numarasının altıya bölümü. Animasyon başına yirmi dört değil bir dosya yükleniyor.",
                "Dikkat edilmesi gereken bellek bedeli. Bu boyutta bir atlas 2520'ye 1680 piksel; diskteki dosya ne kadar küçük olursa olsun çözüldüğünde yaklaşık on yedi megabayt tutuyor. Bu yüzden aynı anda birkaç yoldaş gösteren ekranlar 260 piksellik karelerden oluşan ikinci, küçük bir atlas kullanıyor, listeler ise tek bir küçük resim."]},
            {"h": "Katmanlı sahne", "p": [
                "Bir görüş noktası üç ayrı resim olarak render ediliyor: uzak, orta ve ön. Oyun aralarına başka şeyler çiziyor. Durakta bulunan nesne orta katmanın üstüne oturuyor, yoldaş onun önünde yürüyor, ön yapraklar en son çiziliyor; böylece karakter gerçekten manzaranın içinde kalıyor.",
                "Aynı görüş noktasının sabah ve akşam hali var. Yoldaş iki kez render edilmiyor: akşam bir renk matrisi yeşil ve maviyi biraz azaltarak onu sıcaklaştırıyor."]},
            {"h": "Ucuz derinlik", "p": [
                "Katmanlar telefon eğilince derinlik duygusu da veriyor. Uzak katman birkaç piksel kayıyor, orta katman yerinde duruyor, ön katman en çok kayıyor. Hareket eden katmanlar kenar açılmasın diye ekrandan biraz büyük çiziliyor.",
                "Ön katman ayrıca yavaş bir sinüs dalgasıyla yarım dereceden az salınıyor. Çok küçük bir etki, ama durağan bir resmi havası olan bir yer gibi hissettiren de bu. Eğme konusunda dürüst olmak gerekirse: kendi telefonumda gözle görülür biçimde yalnız ön katman kayıyor."]},
            {"h": "Tahmin yerine yerleşim dosyası", "p": [
                "Render eden program nesnelerin nerede olduğunu biliyor, o halde bunu yazıyor. Küçük bir metin dosyası, 1080'e 2340'lık tasarım alanı için her nesnenin kutusunu, her yoldaşın zemin noktasını ve her görüş noktasında yol boyunca derinliğiyle birlikte bir nokta listesini tutuyor.",
                "Yoldaşın ekrandaki boyu bu derinlikten ve kameranın odak uzaklığından çıkıyor. Uygulama kodunda hiçbir şey göz kararı yerleştirilmiyor. Bir görüş noktası yeniden render edildiğinde sayılar da onunla geliyor."]},
            {"h": "Yayına gitmeden önce render temizliği", "p": [
                "Ham render'lar küçük onarımlar istiyor; bunları betikte yapmak aynı işin iki kez elle yapılmaması demek:"],
                "ul": [
                    "Gölge yakalayıcıdan kalan çok soluk pikseller siliniyor; nesnelerin çevresinde gri pus olmuyor.",
                    "Nesneler içeriklerine göre kırpılıyor; sabah ve akşam için ortak kutu kullanılıyor ki zıplamasınlar.",
                    "Her yoldaşın zemin çizgisi ilk bekleme karesinden ölçülüyor.",
                    "Akşam uzak tepeler yumuşak bir maskeyle mavi gri tona boyanıyor.",
                    "Defter etiketleri görüntü süzgeçleriyle beyaz kenar ve yumuşak gölge alıyor."]},
            {"h": 'Zamanlama ve ayakların altındaki zemin', "p": [
                'Her animasyonun kendi kare süresi var. Bekleme kare başına 110 milisaniyeyle yavaş, yürüyüş ve sevinç 75 ile daha hızlı, uyku 160 ile en yavaşı. Gösterilen kare, geçen sürenin bu süreye bölünüp yirmi dörde sarılmasından ibaret.',
                'Render edilen karakter kesilip alınınca temas gölgesi kalmıyor, havada süzülüyormuş gibi görünebiliyor. Oyun ayakların altına yoldaşın yarısından biraz dar, yumuşak koyu bir elips çiziyor. Tek satırlık çizim kodu bu ve ağırlık duygusuna her ek kareden daha fazla katkı yapıyor.',
                'Gökyüzü hiç render edilmiyor. Kodda çizilen dikey bir renk geçişi; sabah için bir renk çifti, akşam için başka bir çift. Geçiş neredeyse hiçbir şeye mal olmuyor, oysa render edilmiş bir gökyüzü ayrıntısı olmayan bir şey için büyük bir resim olurdu.']},
            {"h": 'Yeni bölge eklemek', "p": [
                'Oyunda artık altı bölge var. Her birinin verisi aynı biçimde: günün iki saatinde üç görüş noktası, her birinde üç katman, kendi nesneleri, bir harita ve birkaç kartpostal. Yol ve zeminin yüksekliği ilk bölgeyle birebir aynı tutuluyor; böylece yerleşim sayıları ve yürüyüş mantığı çalışmaya devam ediyor.',
                'Bütün hattaki en işe yarar karar buydu. Yeni bölge çoğunlukla yeni bir render takımı ve bir dışa aktarma adımı demek, yeni kod değil; bir bölgenin ihtiyaç duyduğu resim ya da metin eksikse testler uyarıyor.']},
            {"h": "Koruyacaklarım", "p": [
                "Her şey saydamlıklı WebP olarak dışa aktarılıyor ve kalite resmin türüne göre ayarlanıyor: büyük arka planlarda biraz düşük, yakından bakılan küçük nesnelerde yüksek.",
                "Bu yöntem kameranın serbestçe dönmediği bir oyuna uyuyor. Oyuncu dünyayı döndürebilseydi yanlış seçim olurdu. O sınırın içinde telefon her karede bir avuç resim çiziyor ve pahalı ışık hesabının tamamı bir kez, benim bilgisayarımda ödenmiş oluyor."]},
        ],
        "faq": [
            ["Sprite atlası nedir?", "Pek çok animasyon karesini ızgara halinde tutan tek resim. Oyun her seferinde bir dikdörtgenini çizer."],
            ["Küçük dosya az bellek demek mi?", "Hayır. Çözülmüş resim piksel boyutuna göre bellek kullanır; genellikle piksel başına dört bayt."],
            ["2B katmanlar derinliği nasıl yaratır?", "Bakış kaydığında yakın katmanı uzaktakinden çok hareket ettirerek ve karakterleri katmanların arasına çizerek."],
            ["Yerleşim dosyası neden render sırasında üretiliyor?", "Sahne yeniden render edildiğinde konumlar doğru kalsın ve uygulamadaki sayılar elle düzenlenmesin diye."],
        ],
    },
    "es": {
        "slug": "de-renders-de-blender-a-compose-atlas-de-sprites-y-capas",
        "title": "De Blender a Compose: atlas de sprites y capas",
        "desc": "Cómo unos renders 3D se vuelven una escena 2D en Compose: atlas WebP, capas de fondo para dar profundidad, un archivo de disposición y el tamaño.",
        "intro": "El juego de caminar que estoy haciendo parece tridimensional, pero solo dibuja imágenes planas. Blender genera las piezas, un script de Python las empaqueta y Compose las junta. Este es el camino de un render a un fotograma en pantalla, con las cifras que lo condicionaron.",
        "sections": [
            {"h": "Dos carpetas con reglas distintas", "p": [
                "Los renders originales quedan fuera de git. Hoy esa carpeta son casi cuatrocientos megabytes de archivos PNG y puede volver a generarse con los scripts de Blender. La carpeta que viaja con la app sí está en el repositorio: unos veintiún megabytes en menos de quinientos archivos.",
                "Un único script de Python las conecta. Borra la carpeta de salida y la reconstruye desde los renders, lo que la mantiene honesta: nada permanece en la app si ya no tiene origen. El precio es que una pasada completa dura unos veinte minutos en mi ordenador, así que si se interrumpe hay que recuperar la carpeta desde git."]},
            {"h": "La animación como atlas", "p": [
                "Cada compañero tiene cuatro animaciones: reposo, caminar visto de espaldas, alegría y sueño. Cada una son veinticuatro fotogramas renderizados. El script reduce cada fotograma a 420 píxeles y los pega en una sola imagen de seis columnas por cuatro filas.",
                "En el juego, dibujar un fotograma es elegir un rectángulo dentro de esa imagen. La columna es el resto de dividir el número de fotograma entre seis y la fila es el cociente. Se carga un archivo por animación en lugar de veinticuatro.",
                "Lo que hay que vigilar es la memoria. Un atlas así mide 2520 por 1680 píxeles, unos diecisiete megabytes una vez decodificado, por pequeño que sea el archivo en disco. Por eso las pantallas que muestran varios compañeros usan un segundo atlas menor, con fotogramas de 260 píxeles, y las listas una sola miniatura."]},
            {"h": "Una escena por capas", "p": [
                "Cada punto de vista se renderiza como tres imágenes: lejana, intermedia y delantera. El juego dibuja cosas entre ellas. El objeto encontrado en una parada se apoya sobre la capa intermedia, el compañero camina por delante y las hojas del primer plano se dibujan al final, de modo que el personaje está de verdad dentro del paisaje.",
                "El mismo punto de vista existe de mañana y de tarde. El compañero no se renderiza dos veces: por la tarde una matriz de color lo entibia reduciendo un poco el verde y el azul."]},
            {"h": "Profundidad barata", "p": [
                "Las capas dan además sensación de profundidad cuando se inclina el teléfono. La capa lejana se mueve unos píxeles, la intermedia se queda quieta y la delantera es la que más se mueve. Las capas móviles se dibujan algo más grandes que la pantalla para que no aparezca ningún borde.",
                "La capa delantera además se balancea menos de medio grado siguiendo una onda lenta. Es un efecto muy pequeño y es lo que hace que una imagen fija parezca un lugar con aire. Siendo sincero con la inclinación: en mi propio teléfono solo la capa delantera se mueve de forma visible."]},
            {"h": "Un archivo de disposición en vez de suposiciones", "p": [
                "El programa que renderiza sabe dónde está cada cosa, así que lo apunta. Un pequeño archivo de texto guarda, para un área de diseño de 1080 por 2340, la caja de cada objeto, el punto de apoyo de cada compañero y, para cada punto de vista, una lista de puntos del camino con su profundidad.",
                "El tamaño del compañero en pantalla sale de esa profundidad y de la distancia focal de la cámara. En el código de la app nada se coloca a ojo. Cuando se vuelve a renderizar un punto de vista, las cifras vienen con él."]},
            {"h": "Limpiar los renders antes de publicarlos", "p": [
                "Los renders originales necesitan pequeños arreglos, y hacerlos en el script evita hacerlos dos veces a mano:"],
                "ul": [
                    "Se eliminan los píxeles muy tenues que deja el receptor de sombras, para que no quede neblina gris alrededor.",
                    "Los objetos se recortan a su contenido, con una caja común para mañana y tarde y así no saltan.",
                    "La línea del suelo de cada compañero se mide en el primer fotograma de reposo.",
                    "Las colinas lejanas de la tarde reciben un tono azul grisáceo con una máscara suave.",
                    "Las pegatinas del diario reciben borde blanco y sombra suave mediante filtros de imagen."]},
            {"h": 'El ritmo y el suelo bajo los pies', "p": [
                'Cada animación tiene su propia duración de fotograma. El reposo es lento, a 110 milisegundos, caminar y la alegría son más rápidos, a 75, y dormir es lo más lento, a 160. El fotograma actual es simplemente el tiempo transcurrido dividido por esa duración, dando la vuelta cada veinticuatro.',
                'Un personaje renderizado pierde la sombra de contacto al recortarlo y puede parecer que flota. El juego dibuja bajo los pies una elipse oscura y suave, algo menos de la mitad de ancha que el compañero. Es una línea de código de dibujo y aporta más sensación de peso que cualquier fotograma extra.',
                'El cielo no se renderiza. Es un degradado vertical dibujado en el código, con una pareja de colores para la mañana y otra para la tarde. Un degradado casi no cuesta nada, mientras que un cielo renderizado sería una imagen grande para algo sin detalle.']},
            {"h": 'Añadir una región nueva', "p": [
                'El juego tiene ya seis regiones. Todas comparten la forma de los datos: tres puntos de vista en dos momentos del día, tres capas cada uno, sus propios objetos, un mapa y unas postales. El camino y la altura del terreno se mantienen idénticos a los de la primera región, así que las cifras de disposición y la lógica de caminar siguen funcionando.',
                'Esa fue la decisión más útil de todo el proceso. Una región nueva es sobre todo un conjunto nuevo de renders y un paso de exportación, no código nuevo, y las pruebas avisan si falta una imagen o un texto que la región necesita.']},
            {"h": "Lo que mantendría", "p": [
                "Todo se exporta como WebP con transparencia, con la calidad ajustada según el tipo de imagen: algo más baja en los fondos grandes y más alta en los objetos pequeños que se miran de cerca.",
                "El método encaja en un juego donde la cámara nunca se mueve libremente. Sería mala elección si el jugador pudiera girar el mundo. Dentro de ese límite, el teléfono dibuja un puñado de imágenes por fotograma y toda la iluminación costosa se pagó una sola vez, en mi ordenador."]},
        ],
        "faq": [
            ["¿Qué es un atlas de sprites?", "Una sola imagen con muchos fotogramas de animación en cuadrícula. El juego dibuja un rectángulo cada vez."],
            ["¿Un archivo pequeño significa poca memoria?", "No. Una imagen decodificada ocupa según sus píxeles, normalmente cuatro bytes por píxel."],
            ["¿Cómo crean profundidad las capas 2D?", "Moviendo la capa cercana más que la lejana cuando cambia la vista y dibujando personajes entre capas."],
            ["¿Por qué generar el archivo de disposición al renderizar?", "Para que las posiciones sigan siendo correctas al renderizar de nuevo, sin editar cifras a mano en la app."],
        ],
    },
    "pt": {
        "slug": "de-renders-do-blender-ao-compose-atlas-de-sprites-e-camadas",
        "title": "Do Blender ao Compose: atlas de sprites e camadas",
        "desc": "Como renders 3D viram uma cena 2D no Compose: atlas WebP, camadas de fundo para dar profundidade, um arquivo de layout e o tamanho final.",
        "intro": "O jogo de caminhada que estou fazendo parece tridimensional, mas só desenha imagens planas. O Blender gera as peças, um script em Python as empacota e o Compose as junta. Este é o caminho de um render até um quadro na tela, com os números que o moldaram.",
        "sections": [
            {"h": "Duas pastas com regras diferentes", "p": [
                "Os renders originais ficam fora do git. Hoje essa pasta tem quase quatrocentos megabytes de arquivos PNG e pode ser gerada de novo pelos scripts do Blender. A pasta que vai junto com o app está no repositório: cerca de vinte e um megabytes em menos de quinhentos arquivos.",
                "Um único script em Python liga as duas. Ele apaga a pasta de saída e a reconstrói a partir dos renders, o que a mantém honesta: nada continua no app se já não tem origem. O preço é que uma execução completa leva uns vinte minutos no meu computador, então, se for interrompida, é preciso recuperar a pasta pelo git."]},
            {"h": "Animação como atlas", "p": [
                "Cada companheiro tem quatro animações: parado, andando visto de costas, alegria e sono. Cada uma são vinte e quatro quadros renderizados. O script reduz cada quadro para 420 pixels e os cola numa única imagem de seis colunas por quatro linhas.",
                "No jogo, desenhar um quadro é escolher um retângulo dentro dessa imagem. A coluna é o resto da divisão do número do quadro por seis e a linha é o quociente. Carrega-se um arquivo por animação em vez de vinte e quatro.",
                "O que se deve vigiar é a memória. Um atlas assim mede 2520 por 1680 pixels, cerca de dezessete megabytes depois de decodificado, por menor que seja o arquivo em disco. Por isso as telas que mostram vários companheiros usam um segundo atlas menor, com quadros de 260 pixels, e as listas usam uma única miniatura."]},
            {"h": "Uma cena em camadas", "p": [
                "Cada ponto de vista é renderizado como três imagens: distante, intermediária e frontal. O jogo desenha coisas entre elas. O objeto encontrado numa parada fica sobre a camada intermediária, o companheiro anda na frente dele e as folhas do primeiro plano são desenhadas por último, de modo que o personagem fica de fato dentro da paisagem.",
                "O mesmo ponto de vista existe de manhã e à tarde. O companheiro não é renderizado duas vezes: à tarde uma matriz de cor o aquece reduzindo um pouco o verde e o azul."]},
            {"h": "Profundidade barata", "p": [
                "As camadas também dão sensação de profundidade quando o telefone inclina. A camada distante se move alguns pixels, a intermediária fica parada e a frontal é a que mais se move. As camadas móveis são desenhadas um pouco maiores que a tela para que nenhuma borda apareça.",
                "A camada frontal ainda balança menos de meio grau numa onda lenta. É um efeito bem pequeno, e é ele que faz uma imagem parada parecer um lugar com ar. Para ser sincero sobre a inclinação: no meu próprio telefone, só a camada frontal se move de forma visível."]},
            {"h": "Um arquivo de layout em vez de palpites", "p": [
                "O programa que renderiza sabe onde cada coisa está, então anota. Um pequeno arquivo de texto guarda, para uma área de desenho de 1080 por 2340, a caixa de cada objeto, o ponto de apoio de cada companheiro e, para cada ponto de vista, uma lista de pontos do caminho com a profundidade.",
                "O tamanho do companheiro na tela vem dessa profundidade e da distância focal da câmera. No código do app nada é posicionado no olho. Quando um ponto de vista é renderizado de novo, os números vêm junto."]},
            {"h": "Limpar os renders antes de publicar", "p": [
                "Os renders originais pedem pequenos consertos, e fazê-los no script evita refazê-los à mão:"],
                "ul": [
                    "Os pixels muito fracos deixados pelo coletor de sombras são removidos, para não sobrar uma névoa cinza em volta.",
                    "Os objetos são recortados pelo conteúdo, com uma caixa comum para manhã e tarde, para não pularem.",
                    "A linha do chão de cada companheiro é medida no primeiro quadro parado.",
                    "As colinas distantes da tarde recebem um tom azul-acinzentado com uma máscara suave.",
                    "Os adesivos do diário ganham contorno branco e sombra suave por filtros de imagem."]},
            {"h": 'O ritmo e o chão sob os pés', "p": [
                'Cada animação tem a própria duração de quadro. Parado é lento, a 110 milissegundos, andar e alegria são mais rápidos, a 75, e dormir é o mais lento, a 160. O quadro atual é simplesmente o tempo decorrido dividido por essa duração, dando a volta a cada vinte e quatro.',
                'Um personagem renderizado perde a sombra de contato ao ser recortado e pode parecer flutuar. O jogo desenha sob os pés uma elipse escura e suave, com um pouco menos da metade da largura do companheiro. É uma linha de código de desenho e dá mais sensação de peso do que qualquer quadro a mais.',
                'O céu não é renderizado. É um degradê vertical desenhado no código, com um par de cores para a manhã e outro para a tarde. Um degradê quase não custa nada, enquanto um céu renderizado seria uma imagem grande para algo sem detalhe.']},
            {"h": 'Adicionar uma região nova', "p": [
                'O jogo já tem seis regiões. Todas têm o mesmo formato de dados: três pontos de vista em dois momentos do dia, três camadas cada, objetos próprios, um mapa e alguns cartões-postais. O caminho e a altura do terreno ficam idênticos aos da primeira região, então os números de layout e a lógica de caminhar continuam funcionando.',
                'Essa foi a decisão mais útil de todo o processo. Uma região nova é principalmente um conjunto novo de renders e um passo de exportação, não código novo, e os testes reclamam se faltar uma imagem ou um texto que a região precisa.']},
            {"h": "O que eu manteria", "p": [
                "Tudo é exportado como WebP com transparência, com a qualidade ajustada pelo tipo de imagem: um pouco menor nos fundos grandes e maior nos objetos pequenos vistos de perto.",
                "A abordagem combina com um jogo em que a câmera nunca se move livremente. Seria a escolha errada se o jogador pudesse girar o mundo. Dentro desse limite, o telefone desenha um punhado de imagens por quadro, e toda a iluminação cara foi paga uma única vez, no meu computador."]},
        ],
        "faq": [
            ["O que é um atlas de sprites?", "Uma imagem única com muitos quadros de animação em grade. O jogo desenha um retângulo dela por vez."],
            ["Arquivo pequeno significa pouca memória?", "Não. Uma imagem decodificada ocupa conforme os pixels, normalmente quatro bytes por pixel."],
            ["Como camadas 2D criam profundidade?", "Movendo a camada próxima mais que a distante quando a vista muda e desenhando personagens entre as camadas."],
            ["Por que gerar o arquivo de layout na renderização?", "Para as posições continuarem certas quando a cena é refeita, sem editar números no app à mão."],
        ],
    },
}
