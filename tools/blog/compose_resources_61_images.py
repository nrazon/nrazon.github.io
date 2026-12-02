# Yazi: 61 gomulu resmi Compose Resources ile iki platformda okumak (Uzay Gunlugu). Dayanak: UzayGunlugu/shared commonMain ui/KartGorsel.kt
# (expect gorselCoz + HashMap onbellek + produceState + Res.readBytes), androidMain KartGorsel.android.kt (BitmapFactory),
# iosMain KartGorsel.ios.kt (Skia Image.makeFromEncoded), veri/Kart.kt (kartlar.json), composeResources/files/kartlar (61 jpg, 5,1 MB, 640-1000 px).
POST = {"tags": ["compose", "android", "ios"],
    "id": "compose-resources-61-embedded-images", "app": "uzaygunlugu", "date": "2026-12-04",
    "en": {
        "slug": "reading-61-bundled-images-with-compose-resources-on-android-and-ios",
        "title": "Reading 61 Bundled Images With Compose Resources",
        "desc": "How a Kotlin Multiplatform app reads 61 bundled JPEGs on Android and iOS: Res.readBytes, an expect function to decode, and a small in-memory cache.",
        "intro": "My space app ships with 61 curated pictures inside the app, so it works without a network. In a Kotlin Multiplatform project the same code must load them on Android and iOS. This post shows the three pieces that make that work: Compose Resources to read the bytes, one expect and actual function to turn bytes into an image, and a tiny cache that keeps the screen from decoding the same picture twice.",
        "sections": [
            {"h": "Why the pictures live in the files folder", "p": [
                "Compose Resources has a special place for images, the drawable folder, with automatic handling of density and theme. My pictures are different. They are photographs of fixed size, chosen one by one, and I want the original JPEG bytes untouched. So they sit in the files folder of the shared resources, as files named after the card id, for example k001.jpg, and are read like any other file.",
                "Whatever is in that folder is packaged into the Android app and into the iOS bundle by the same Gradle setup, so I write the loading code once. The 61 pictures take about five megabytes in total, and range from roughly 640 to 1,000 pixels on the long side. They are not scaled for different screens at build time, which is acceptable for a card that is shown at a similar size everywhere."]},
            {"h": "Res.readBytes is the shared entry point", "p": [
                "Compose generates a Res object for the module. It has a suspend function, readBytes, that takes a path inside the resources and returns a ByteArray. The same function works on both platforms, and because it is suspending, the file work does not block the interface. My cards list, a JSON file with titles and notes for all 61 cards, is read the same way and decoded to text.",
                "The key point is what Res.readBytes does not do: it does not decode images. It gives me bytes. Turning JPEG bytes into something Compose can draw is a platform job, because each platform has its own decoder."]},
            {"h": "One expect function for decoding", "p": [
                "In common code I declare a function that takes bytes and returns an ImageBitmap, or null if the data cannot be decoded. Each platform provides its own actual version.",
                "On Android the actual is one line: BitmapFactory decodes the byte array and the result is converted to a Compose image bitmap. On iOS the actual asks the Skia library to make an image from the encoded bytes and converts it to a Compose image bitmap, wrapped in a try block so a bad file returns null instead of crashing.",
                "Returning null on failure is deliberate. A missing or damaged picture should leave an empty space, not take down the screen, and the rest of the interface keeps working."]},
            {"h": "A small cache so each card decodes once", "p": [
                "Cards appear in several places: the card of the day, the album grid, the detail view. Without a cache, every appearance would read the file and decode it again. So there is one map from card id to decoded image, kept at file level.",
                "The composable that shows a card uses produceState with the cached value as its starting value. If the id is not yet in the map, it reads and decodes the picture inside the producer and stores the result. Because the map remembers a failure as a null entry, a picture that cannot be decoded is not retried on every recomposition.",
                "Showing the cached value as the initial state also means that a card you have seen before appears instantly, with no empty frame while the producer runs."]},
            {"h": "Reusing the same bytes for sharing", "p": [
                "The album can share a card or set it as a wallpaper. Those actions read the same JPEG bytes again with Res.readBytes and hand them to platform code, which writes a file and opens the system share sheet. Using the original bytes rather than a re-encoded bitmap means the shared picture is exactly the one that ships, with no extra compression.",
                "The decoded bitmap is for drawing only. Sharing and saving always go back to the file."]},
            {"h": "From the card list to a picture on screen", "p": [
                "The data and the pictures are separate. At start the app reads the JSON list of 61 cards: id, category, title and a short note, all written by hand. That list is small and loads at once. The pictures are not loaded together with it. A picture is read only when a card that needs it appears on screen, and the first appearance pays the cost of reading and decoding it.",
                "The card of the day is picked from a shuffled order of the 61 cards that uses a fixed seed, by taking the day number modulo 61. Everyone sees the same card on the same day, and over 61 days every card appears once before the cycle repeats. Nothing about that choice needs the network.",
                "Other parts of the app, such as the photo of the day and the station position, do use the network and are cached separately. The bundled set is what guarantees that the home screen always has something good to show, even offline on the first launch."]},
            {"h": "Limits and what I would change at scale", "ul": [
                "The cache has no size limit. For 61 pictures of this size that is fine; for hundreds of large images I would use a bounded cache or decode at a smaller size.",
                "All decoding happens at full file size. Android could use sampling options in the decoder and iOS could ask Skia for a scaled image if memory became a problem.",
                "The cache lives for the process only. After the app is killed, the first view of each card decodes again, which is quick for pictures this small.",
                "Every card needs its own file name in the data. A unit test or a build check that confirms each id in the JSON has a matching file would catch a typo before release."],
             "p2": ["Uzay Günlüğü (Space Journal) is a free Turkish-language Android app. It shows a card of the day from this set, with a collection album and a daily streak."]},
        ],
        "faq": [
            ["Where do I put photos in Compose Resources?", "Files you want as raw bytes go in the files folder and are read with Res.readBytes. The drawable folder is for resources that Compose should decode and scale for you."],
            ["Does Res.readBytes decode images?", "No. It returns the file contents as bytes, and you decode them with a platform function."],
            ["Why use expect and actual for decoding?", "Android and iOS have different image decoders. The shared code declares the function once and each platform fills it in."],
            ["Why cache decoded bitmaps?", "The same card appears on several screens. A cache avoids reading and decoding the file again each time."],
            ["What happens if a picture is damaged?", "The decode function returns null, the card shows nothing and the rest of the app keeps working."],
        ],
    },
    "tr": {
        "slug": "gomulu-61-gorseli-compose-resources-ile-iki-platformda-okumak",
        "title": "Gömülü 61 Görseli Compose Resources ile Okumak",
        "desc": "Kotlin Multiplatform uygulamada gömülü 61 JPEG'i Android ve iOS'ta okumak: Res.readBytes, çözmek için bir expect işlevi ve küçük bir bellek önbelleği.",
        "intro": "Uzay uygulamam içinde 61 seçilmiş görselle geliyor; böylece ağ olmadan da çalışıyor. Kotlin Multiplatform projesinde aynı kodun bunları Android'de de iOS'ta da yüklemesi gerekir. Bu yazı bunu çalıştıran üç parçayı gösteriyor: baytları okuyan Compose Resources, baytları görüntüye çeviren tek bir expect ve actual işlevi ve ekranın aynı görseli iki kez çözmesini önleyen küçük bir önbellek.",
        "sections": [
            {"h": "Görseller neden files klasöründe?", "p": [
                "Compose Resources'ın görseller için özel bir yeri var: drawable klasörü; yoğunluk ve tema yönetimi otomatik. Benim görsellerim farklı. Sabit boyutlu fotoğraflar, tek tek seçildiler ve orijinal JPEG baytlarının olduğu gibi kalmasını istiyorum. Bu yüzden ortak kaynakların files klasöründeler: kart kimliğiyle adlandırılmış dosyalar, örneğin k001.jpg, ve başka bir dosya gibi okunuyorlar.",
                "O klasördeki her şey aynı Gradle düzeniyle hem Android uygulamasına hem iOS paketine konuyor; yükleme kodunu bir kez yazıyorum. 61 görsel toplam yaklaşık beş megabayt tutuyor, uzun kenarları kabaca 640 ile 1.000 piksel arasında. Derleme sırasında farklı ekranlar için ölçeklenmiyorlar; her yerde benzer boyutta gösterilen bir kart için bu kabul edilebilir."]},
            {"h": "Res.readBytes ortak giriş noktası", "p": [
                "Compose modül için bir Res nesnesi üretir. İçinde, kaynaklar içindeki bir yolu alıp ByteArray döndüren suspend bir işlev var: readBytes. Aynı işlev iki platformda da çalışır ve askıya alınabildiği için dosya işi arayüzü bloklamaz. Başlık ve notları içeren, 61 kartın hepsini kapsayan JSON dosyası da aynı yolla okunuyor ve metne çevriliyor.",
                "Önemli nokta Res.readBytes'ın yapmadığı şey: görsel çözmez. Bana bayt verir. JPEG baytlarını Compose'un çizebileceği bir şeye çevirmek platform işidir, çünkü her platformun kendi çözücüsü var."]},
            {"h": "Çözmek için tek bir expect işlevi", "p": [
                "Ortak kodda bayt alan ve ImageBitmap döndüren, veri çözülemezse null veren bir işlev bildiriyorum. Her platform kendi actual sürümünü sağlıyor.",
                "Android'de actual tek satır: BitmapFactory bayt dizisini çözüyor ve sonuç Compose görüntüsüne çevriliyor. iOS'ta actual, Skia kitaplığından kodlanmış baytlardan bir görüntü üretmesini istiyor ve bunu Compose görüntüsüne çeviriyor; bozuk bir dosya çökme yerine null döndürsün diye bir try bloğuna sarılı.",
                "Başarısızlıkta null döndürmek bilerek yapıldı. Eksik ya da bozuk bir görsel ekranı çökertmemeli, boş bir yer bırakmalı; arayüzün geri kalanı çalışmaya devam eder."]},
            {"h": "Her kartı bir kez çözen küçük önbellek", "p": [
                "Kartlar birkaç yerde görünüyor: günün kartı, albüm ızgarası, ayrıntı ekranı. Önbellek olmasa her görünüşte dosya yeniden okunur ve çözülürdü. Bu yüzden dosya düzeyinde tutulan, kart kimliğinden çözülmüş görüntüye giden tek bir harita var.",
                "Kartı gösteren composable, başlangıç değeri olarak önbellekteki değerle produceState kullanıyor. Kimlik haritada henüz yoksa görseli üreticinin içinde okuyup çözüyor ve sonucu saklıyor. Harita başarısızlığı null girdi olarak hatırladığı için çözülemeyen bir görsel her yeniden birleşimde tekrar denenmiyor.",
                "Önbellekteki değeri başlangıç durumu olarak göstermek, daha önce gördüğün bir kartın üretici çalışırken boş bir kare olmadan anında belirmesi anlamına da geliyor."]},
            {"h": "Aynı baytları paylaşım için yeniden kullanmak", "p": [
                "Albüm bir kartı paylaşabiliyor ya da duvar kâğıdı yapabiliyor. Bu eylemler aynı JPEG baytlarını Res.readBytes ile yeniden okuyup platform koduna veriyor; o da bir dosya yazıp sistem paylaşım penceresini açıyor. Yeniden kodlanmış bir bitmap yerine özgün baytları kullanmak, paylaşılan görselin tam olarak uygulamayla gelen görsel olması, ek sıkıştırma olmaması demek.",
                "Çözülmüş bitmap yalnızca çizim içindir. Paylaşma ve kaydetme her zaman dosyaya geri döner."]},
            {"h": "Kart listesinden ekrandaki görsele", "p": [
                "Veri ve görseller ayrıdır. Açılışta uygulama 61 kartın JSON listesini okur: kimlik, kategori, başlık ve elle yazılmış kısa bir not. Bu liste küçüktür ve bir seferde yüklenir. Görseller onunla birlikte yüklenmez. Bir görsel ancak ona ihtiyaç duyan bir kart ekranda göründüğünde okunur ve ilk gösterim okuma ile çözme maliyetini öder.",
                "Günün kartı, 61 kartın sabit tohumlu karışık bir sırasından gün numarasının 61'e göre kalanı alınarak seçilir. Herkes aynı gün aynı kartı görür ve 61 gün içinde her kart, döngü tekrar etmeden önce bir kez çıkar. Bu seçimin ağa ihtiyacı yoktur.",
                "Günün fotoğrafı ve istasyonun konumu gibi uygulamanın diğer kısımları ağı kullanır ve ayrı önbelleğe alınır. Gömülü küme, ilk açılışta çevrimdışı olsan bile ana ekranın her zaman gösterecek iyi bir şeyi olmasını garanti eder."]},
            {"h": "Sınırlar ve büyük ölçekte neyi değiştirirdim", "ul": [
                "Önbelleğin boyut sınırı yok. Bu boyutta 61 görsel için sorun değil; yüzlerce büyük görsel için sınırlı bir önbellek kullanır ya da daha küçük boyutta çözerdim.",
                "Çözme işlemi tam dosya boyutunda yapılıyor. Bellek sorun olursa Android çözücüde örnekleme seçenekleri, iOS'ta Skia'dan ölçeklenmiş görüntü istenebilir.",
                "Önbellek yalnızca süreç boyunca yaşar. Uygulama kapatıldıktan sonra her kartın ilk gösterimi yeniden çözer; bu kadar küçük görsellerde hızlıdır.",
                "Her kartın veride kendi dosya adı olmalı. JSON'daki her kimliğin bir dosyayla eşleştiğini doğrulayan bir birim testi ya da derleme denetimi, yayından önce bir yazım hatasını yakalar."],
             "p2": ["Uzay Günlüğü Android'de ücretsiz, Türkçe bir uygulamadır; bu kümeden günün kartını, koleksiyon albümünü ve günlük seriyi gösterir."]},
        ],
        "faq": [
            ["Compose Resources'ta fotoğrafları nereye koymalıyım?", "Ham bayt olarak istediğin dosyalar files klasörüne konur ve Res.readBytes ile okunur. drawable klasörü, Compose'un senin için çözmesini ve ölçeklemesini istediğin kaynaklar içindir."],
            ["Res.readBytes görsel çözer mi?", "Hayır. Dosya içeriğini bayt olarak döndürür; çözmeyi bir platform işleviyle sen yaparsın."],
            ["Çözmek için neden expect ve actual kullanılır?", "Android ve iOS'un görsel çözücüleri farklıdır. Ortak kod işlevi bir kez bildirir, her platform içini doldurur."],
            ["Çözülmüş bitmap'ler neden önbelleğe alınır?", "Aynı kart birkaç ekranda görünür. Önbellek, dosyayı her seferinde yeniden okuyup çözmeyi önler."],
            ["Bir görsel bozuksa ne olur?", "Çözme işlevi null döndürür, kart boş görünür ve uygulamanın geri kalanı çalışmaya devam eder."],
        ],
    },
    "es": {
        "slug": "leer-61-imagenes-incluidas-con-compose-resources-en-android-e-ios",
        "title": "Leer 61 imágenes incluidas con Compose Resources",
        "desc": "Cómo una app Kotlin Multiplatform lee 61 JPEG incluidos en Android e iOS: Res.readBytes, una función expect para decodificar y una caché en memoria.",
        "intro": "Mi app del espacio incluye 61 imágenes seleccionadas dentro de la aplicación, así que funciona sin red. En un proyecto de Kotlin Multiplatform, el mismo código debe cargarlas en Android y en iOS. Este artículo muestra las tres piezas que lo hacen posible: Compose Resources para leer los bytes, una función expect y actual para convertir bytes en imagen, y una caché diminuta que evita que la pantalla decodifique dos veces la misma imagen.",
        "sections": [
            {"h": "Por qué las imágenes están en la carpeta files", "p": [
                "Compose Resources tiene un lugar especial para imágenes, la carpeta drawable, con manejo automático de densidad y tema. Mis imágenes son distintas. Son fotografías de tamaño fijo, elegidas una por una, y quiero que los bytes originales del JPEG queden intactos. Por eso están en la carpeta files de los recursos compartidos, como archivos con el nombre del identificador de la tarjeta, por ejemplo k001.jpg, y se leen como cualquier otro archivo.",
                "Todo lo que hay en esa carpeta se empaqueta en la app de Android y en el paquete de iOS con la misma configuración de Gradle, así que escribo el código de carga una sola vez. Las 61 imágenes ocupan unos cinco megabytes en total y miden aproximadamente entre 640 y 1.000 píxeles en el lado largo. No se escalan en la compilación para distintas pantallas, algo aceptable para una tarjeta que se muestra con tamaño parecido en todas partes."]},
            {"h": "Res.readBytes es el punto de entrada compartido", "p": [
                "Compose genera un objeto Res para el módulo. Tiene una función suspendida, readBytes, que recibe una ruta dentro de los recursos y devuelve un ByteArray. La misma función sirve en ambas plataformas y, al ser suspendida, el trabajo de archivo no bloquea la interfaz. La lista de tarjetas, un archivo JSON con títulos y notas de las 61, se lee igual y se decodifica a texto.",
                "Lo importante es lo que Res.readBytes no hace: no decodifica imágenes. Me da bytes. Convertir bytes JPEG en algo que Compose pueda dibujar es trabajo de la plataforma, porque cada una tiene su propio decodificador."]},
            {"h": "Una función expect para decodificar", "p": [
                "En el código común declaro una función que recibe bytes y devuelve un ImageBitmap, o null si los datos no se pueden decodificar. Cada plataforma aporta su propia versión actual.",
                "En Android, la versión actual es una línea: BitmapFactory decodifica el arreglo de bytes y el resultado se convierte en un mapa de bits de Compose. En iOS, la versión actual le pide a la biblioteca Skia que cree una imagen a partir de los bytes codificados y la convierte en un mapa de bits de Compose, dentro de un bloque try para que un archivo dañado devuelva null en lugar de cerrar la app.",
                "Devolver null ante un fallo es deliberado. Una imagen que falta o está dañada debe dejar un hueco, no derribar la pantalla, y el resto de la interfaz sigue funcionando."]},
            {"h": "Una caché pequeña para decodificar cada tarjeta una vez", "p": [
                "Las tarjetas aparecen en varios sitios: la tarjeta del día, la cuadrícula del álbum, la vista de detalle. Sin caché, cada aparición leería el archivo y lo decodificaría otra vez. Por eso hay un solo mapa del identificador de tarjeta a la imagen decodificada, a nivel de archivo.",
                "El composable que muestra una tarjeta usa produceState con el valor en caché como valor inicial. Si el identificador aún no está en el mapa, lee y decodifica la imagen dentro del productor y guarda el resultado. Como el mapa recuerda un fallo como entrada nula, una imagen que no se puede decodificar no se reintenta en cada recomposición.",
                "Mostrar el valor en caché como estado inicial también significa que una tarjeta que ya viste aparece al instante, sin un cuadro vacío mientras corre el productor."]},
            {"h": "Reutilizar los mismos bytes para compartir", "p": [
                "El álbum puede compartir una tarjeta o ponerla como fondo de pantalla. Esas acciones vuelven a leer los mismos bytes JPEG con Res.readBytes y se los pasan al código de la plataforma, que escribe un archivo y abre el menú de compartir del sistema. Usar los bytes originales en lugar de un mapa de bits recodificado significa que la imagen compartida es exactamente la que viene en la app, sin compresión adicional.",
                "El mapa de bits decodificado es solo para dibujar. Compartir y guardar siempre vuelven al archivo."]},
            {"h": "De la lista de tarjetas a una imagen en pantalla", "p": [
                "Los datos y las imágenes van por separado. Al iniciar, la app lee la lista JSON de las 61 tarjetas: identificador, categoría, título y una nota breve, todo escrito a mano. Esa lista es pequeña y se carga de una vez. Las imágenes no se cargan junto con ella. Una imagen se lee solo cuando aparece en pantalla una tarjeta que la necesita, y la primera aparición paga el coste de leerla y decodificarla.",
                "La tarjeta del día se elige de un orden barajado de las 61 tarjetas con semilla fija, tomando el número del día módulo 61. Todos ven la misma tarjeta el mismo día y, a lo largo de 61 días, cada tarjeta aparece una vez antes de que el ciclo se repita. Esa elección no necesita red.",
                "Otras partes de la app, como la foto del día y la posición de la estación, sí usan la red y se guardan en caché por separado. El conjunto incluido garantiza que la pantalla de inicio siempre tenga algo bueno que mostrar, incluso sin conexión en el primer inicio."]},
            {"h": "Límites y qué cambiaría a mayor escala", "ul": [
                "La caché no tiene límite de tamaño. Para 61 imágenes de este tamaño no hay problema; para cientos de imágenes grandes usaría una caché acotada o decodificaría a menor tamaño.",
                "Toda la decodificación se hace al tamaño completo del archivo. Android podría usar opciones de muestreo en el decodificador e iOS podría pedirle a Skia una imagen escalada si la memoria fuera un problema.",
                "La caché solo vive mientras dura el proceso. Tras cerrar la app, la primera vista de cada tarjeta decodifica de nuevo, algo rápido con imágenes tan pequeñas.",
                "Cada tarjeta necesita su propio nombre de archivo en los datos. Una prueba unitaria o una comprobación de compilación que confirme que cada identificador del JSON tiene su archivo detectaría una errata antes del lanzamiento."],
             "p2": ["Uzay Günlüğü (Diario del Espacio) es una app gratuita de Android en turco. Muestra una tarjeta del día de este conjunto, con un álbum de colección y una racha diaria."]},
        ],
        "faq": [
            ["¿Dónde pongo fotos en Compose Resources?", "Los archivos que quieras como bytes sin procesar van en la carpeta files y se leen con Res.readBytes. La carpeta drawable es para recursos que Compose debe decodificar y escalar por ti."],
            ["¿Res.readBytes decodifica imágenes?", "No. Devuelve el contenido del archivo como bytes y tú los decodificas con una función de la plataforma."],
            ["¿Por qué usar expect y actual para decodificar?", "Android e iOS tienen decodificadores de imagen distintos. El código compartido declara la función una vez y cada plataforma la completa."],
            ["¿Por qué guardar en caché los mapas de bits decodificados?", "La misma tarjeta aparece en varias pantallas. La caché evita leer y decodificar el archivo cada vez."],
            ["¿Qué pasa si una imagen está dañada?", "La función de decodificación devuelve null, la tarjeta no muestra nada y el resto de la app sigue funcionando."],
        ],
    },
    "pt": {
        "slug": "ler-61-imagens-embutidas-com-compose-resources-no-android-e-ios",
        "title": "Ler 61 imagens embutidas com Compose Resources",
        "desc": "Como um app Kotlin Multiplatform lê 61 JPEGs embutidos no Android e no iOS: Res.readBytes, uma função expect para decodificar e um cache em memória.",
        "intro": "Meu app do espaço vem com 61 imagens selecionadas dentro do aplicativo, então funciona sem rede. Em um projeto Kotlin Multiplatform, o mesmo código precisa carregá-las no Android e no iOS. Este artigo mostra as três peças que fazem isso funcionar: o Compose Resources para ler os bytes, uma função expect e actual para transformar bytes em imagem e um cache minúsculo que impede a tela de decodificar a mesma imagem duas vezes.",
        "sections": [
            {"h": "Por que as imagens ficam na pasta files", "p": [
                "O Compose Resources tem um lugar especial para imagens, a pasta drawable, com tratamento automático de densidade e tema. As minhas imagens são diferentes. São fotografias de tamanho fixo, escolhidas uma a uma, e quero que os bytes originais do JPEG fiquem intactos. Por isso ficam na pasta files dos recursos compartilhados, como arquivos nomeados com o identificador do cartão, por exemplo k001.jpg, e são lidas como qualquer outro arquivo.",
                "Tudo o que está nessa pasta é empacotado no app Android e no pacote iOS pela mesma configuração do Gradle, então escrevo o código de carregamento uma só vez. As 61 imagens ocupam cerca de cinco megabytes no total e medem aproximadamente de 640 a 1.000 pixels no lado maior. Elas não são redimensionadas na compilação para telas diferentes, o que é aceitável para um cartão exibido num tamanho parecido em todo lugar."]},
            {"h": "Res.readBytes é o ponto de entrada compartilhado", "p": [
                "O Compose gera um objeto Res para o módulo. Ele tem uma função suspensa, readBytes, que recebe um caminho dentro dos recursos e devolve um ByteArray. A mesma função funciona nas duas plataformas e, por ser suspensa, o trabalho com arquivos não bloqueia a interface. A lista de cartões, um arquivo JSON com títulos e notas dos 61, é lida do mesmo jeito e decodificada para texto.",
                "O ponto importante é o que Res.readBytes não faz: não decodifica imagens. Ele me dá bytes. Transformar bytes JPEG em algo que o Compose consiga desenhar é trabalho da plataforma, porque cada uma tem o seu próprio decodificador."]},
            {"h": "Uma função expect para decodificar", "p": [
                "No código comum declaro uma função que recebe bytes e devolve um ImageBitmap, ou null se os dados não puderem ser decodificados. Cada plataforma fornece a sua versão real.",
                "No Android, a versão real é uma linha: o BitmapFactory decodifica o array de bytes e o resultado é convertido em um bitmap do Compose. No iOS, a versão real pede à biblioteca Skia que crie uma imagem a partir dos bytes codificados e a converte em um bitmap do Compose, dentro de um bloco try para que um arquivo danificado devolva null em vez de derrubar o app.",
                "Devolver null em caso de falha é proposital. Uma imagem ausente ou danificada deve deixar um espaço vazio, não derrubar a tela, e o restante da interface continua funcionando."]},
            {"h": "Um cache pequeno para decodificar cada cartão uma vez", "p": [
                "Os cartões aparecem em vários lugares: o cartão do dia, a grade do álbum, a tela de detalhes. Sem cache, cada aparição leria o arquivo e o decodificaria de novo. Por isso existe um único mapa do identificador do cartão para a imagem decodificada, no nível do arquivo.",
                "O composable que mostra um cartão usa produceState com o valor em cache como valor inicial. Se o identificador ainda não está no mapa, ele lê e decodifica a imagem dentro do produtor e guarda o resultado. Como o mapa lembra uma falha como entrada nula, uma imagem que não pode ser decodificada não é tentada de novo a cada recomposição.",
                "Mostrar o valor em cache como estado inicial também significa que um cartão que você já viu aparece na hora, sem um quadro vazio enquanto o produtor roda."]},
            {"h": "Reaproveitar os mesmos bytes para compartilhar", "p": [
                "O álbum pode compartilhar um cartão ou usá-lo como papel de parede. Essas ações leem de novo os mesmos bytes JPEG com Res.readBytes e os entregam ao código da plataforma, que grava um arquivo e abre a folha de compartilhamento do sistema. Usar os bytes originais em vez de um bitmap recodificado significa que a imagem compartilhada é exatamente a que vem no app, sem compressão adicional.",
                "O bitmap decodificado serve só para desenhar. Compartilhar e salvar sempre voltam ao arquivo."]},
            {"h": "Da lista de cartões a uma imagem na tela", "p": [
                "Os dados e as imagens são separados. Ao iniciar, o app lê a lista JSON dos 61 cartões: identificador, categoria, título e uma nota curta, tudo escrito à mão. Essa lista é pequena e carrega de uma vez. As imagens não são carregadas junto com ela. Uma imagem só é lida quando um cartão que precisa dela aparece na tela, e a primeira aparição paga o custo de lê-la e decodificá-la.",
                "O cartão do dia é escolhido de uma ordem embaralhada dos 61 cartões com semente fixa, tomando o número do dia módulo 61. Todos veem o mesmo cartão no mesmo dia e, ao longo de 61 dias, cada cartão aparece uma vez antes de o ciclo se repetir. Essa escolha não precisa de rede.",
                "Outras partes do app, como a foto do dia e a posição da estação, usam a rede e têm cache separado. O conjunto embutido garante que a tela inicial sempre tenha algo bom para mostrar, mesmo sem conexão na primeira abertura."]},
            {"h": "Limites e o que eu mudaria em maior escala", "ul": [
                "O cache não tem limite de tamanho. Para 61 imagens deste tamanho não há problema; para centenas de imagens grandes eu usaria um cache limitado ou decodificaria em tamanho menor.",
                "Toda a decodificação é feita no tamanho total do arquivo. O Android poderia usar opções de amostragem no decodificador e o iOS poderia pedir ao Skia uma imagem redimensionada se a memória virasse um problema.",
                "O cache só vive enquanto o processo existir. Depois de fechar o app, a primeira exibição de cada cartão decodifica de novo, o que é rápido com imagens tão pequenas.",
                "Cada cartão precisa do seu próprio nome de arquivo nos dados. Um teste unitário ou uma verificação de compilação que confirme que cada identificador do JSON tem um arquivo correspondente pegaria um erro de digitação antes do lançamento."],
             "p2": ["O Uzay Günlüğü (Diário do Espaço) é um app gratuito de Android em turco. Mostra um cartão do dia deste conjunto, com um álbum de coleção e uma sequência diária."]},
        ],
        "faq": [
            ["Onde coloco fotos no Compose Resources?", "Arquivos que você quer como bytes brutos vão na pasta files e são lidos com Res.readBytes. A pasta drawable é para recursos que o Compose deve decodificar e redimensionar por você."],
            ["O Res.readBytes decodifica imagens?", "Não. Ele devolve o conteúdo do arquivo como bytes, e você os decodifica com uma função da plataforma."],
            ["Por que usar expect e actual para decodificar?", "Android e iOS têm decodificadores de imagem diferentes. O código compartilhado declara a função uma vez e cada plataforma a completa."],
            ["Por que guardar em cache os bitmaps decodificados?", "O mesmo cartão aparece em várias telas. O cache evita ler e decodificar o arquivo toda vez."],
            ["O que acontece se uma imagem estiver danificada?", "A função de decodificação devolve null, o cartão não mostra nada e o restante do app continua funcionando."],
        ],
    },
}
