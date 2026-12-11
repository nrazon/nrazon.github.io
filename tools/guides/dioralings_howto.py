# Rehber: Dioralings (Farki bul + Yapboz), "nasil oynanir". Dayanak: Dioralings/shared ui/Core.kt (spotStarsFor: ipucusuz ve <=4 bos dokunus 3 yildiz,
# <=1 ipucu ya da <=10 bos dokunus 2; puzzleStarsFor: parca basina <=8 sn 3, <=18 sn 2; 1 ipucu en fazla 2, 2+ ipucu 1), ui/Ads.kt (HintRules.FREE = 3, sonra odullu reklam),
# daily/Daily.kt (her gun herkes icin ayni 4 sahne: 3 Farki bul + 1 Yapboz 12 parca; gunun ilk biten ogesi seriyi artirir), ui/Album.kt (8 tema, iki isaret, altin cerceve),
# i18n/Dict.kt (ekran etiketleri ve yardim metni), PROJE_NOTLARI.md (50 gomulu sahne, 5-9 fark, uzak paket "Yeni" rozeti, 2 liderlik tablosu, 10 basarim, Saved Games), market_assets/listing.md.
GUIDE = {'id': 'dioralings-how-to-play',
 'app': 'dioralings',
 'date': '2026-12-11',
 'en': {'slug': 'how-to-play-dioralings-spot-the-difference-and-jigsaw',
        'title': 'How to Play Dioralings: Spot the Difference and Jigsaw Tips',
        'desc': 'Learn how to play Dioralings: find the differences, build the same scene as a jigsaw, earn stars, keep your daily streak and fill the album.',
        'intro': "Dioralings is two calm games built on the same set of miniature scenes: Spot the difference and Puzzle. Every scene is a tiny world, from a pirate cove to a bakery, "
                 "and each one can be played both ways. This guide explains how each game works, how stars are earned, what the daily set and streak are, and how the album fills up.",
        'sections': [{'h': 'One scene, two games',
                      'p': ["The home screen has two large cards. Spot the difference shows two copies of a scene and asks you to find what changed. Puzzle cuts the same scene into pieces for you to put back together. "
                            "Each game has its own list of scenes, and a tick marks the ones you have finished. Under each card you can see how many scenes you have done, for example 12/50 scenes.",
                            "When you finish a scene in one game, the result card offers the other game for the same scene. You can say yes and go straight on, or skip it. "
                            "If you prefer not to be asked, two switches in Settings, under Game flow, turn each suggestion off."]},
                     {'h': 'Spot the difference: how to play',
                      'p': ["The original picture sits on top and the changed copy sits below it. Somewhere between them there are a handful of differences: an object that disappeared, a new one that appeared, "
                            "something that changed colour, moved or grew. Most scenes have between five and nine. Tap a difference in either picture and both pictures get a ring at that spot.",
                            "Wrong taps cost nothing. The clock at the top only counts up, there is no countdown and no game over. The screen only keeps a count of missed taps, shown as Missed taps, because it affects your stars. "
                            "Small details are easier with zoom: pinch with two fingers to look closer, and press Fit to see the whole scene again."]},
                     {'h': 'Stars in Spot the difference',
                      'p': ["Stars reward a clean search rather than speed. Find every difference without a hint and with four missed taps or fewer, and you get three stars. "
                            "With one hint, or with up to ten missed taps, you get two. Anything else still finishes the scene with one star, so you never fail a scene.",
                            "You can replay any scene. The game keeps your best result, so a second, calmer attempt can turn one star into three."]},
                     {'h': 'Puzzle: building the scene',
                      'p': ["Pick a scene from the Puzzle list and choose the size: 6 pieces (Easy), 12 (Medium), 24 (Hard) or 48 (Master). The game remembers your last choice. "
                            "The pieces start in a tray at the bottom of the screen. Drag a piece to its place on the board, and when it is close enough it clicks in.",
                            "A faint guide on the board shows the picture. It makes the first puzzles relaxed, and you can switch it off with Hide guide when you want a harder challenge. "
                            "Show edges brings the border pieces to the front with an orange frame and dims the inner ones, so you can build the frame first, the way many people do with real jigsaws.",
                            "If you leave in the middle, your puzzle is saved with the pieces where you left them, and it waits for you the next time you open that scene at the same size."]},
                     {'h': 'Stars in Puzzle',
                      'p': ["Puzzle stars depend on time per piece, so bigger puzzles get more time. Finish in about 8 seconds per piece or less for three stars, and within about 18 seconds per piece for two. "
                            "Slower than that is one star. A 12-piece puzzle in under a minute and a half is three stars.",
                            "There is still no countdown on the screen. You can take as long as you like and the puzzle always finishes. The time only decides how many stars you collect."]},
                     {'h': 'Hints in both games',
                      'p': ["The lightbulb button gives a hint. In Spot the difference it circles one difference you have not found yet. In Puzzle it puts one piece in its place. "
                            "Each scene starts with three free hints, shown as a green number on the bulb. When they run out, the bulb shows a play mark: watch a short ad and you get one more. "
                            "If no ad is available, the game says so and you can try again in a moment.",
                            "Hints affect stars in the same way in both games. One hint caps the scene at two stars, and two or more hints give one star."]},
                     {'h': "Today's set and your streak",
                      'p': ["Every day the home screen shows Today's set: four scenes that are the same for everyone, three for Spot the difference and one 12-piece puzzle. A tick appears on each one you finish, "
                            "and after a scene from the set the result card offers Next in today's set, so you can go through the four in a row.",
                            "You do not have to finish all four to keep your streak. The first scene you finish each day adds a day, and the strip then says Streak safe for today. "
                            "Miss a whole day and the streak starts again from zero. A small box marked Tomorrow shows when the next set arrives."]},
                     {'h': 'The album, new scenes and Play Games',
                      'p': ["The album gathers all scenes into themed sections, such as the sea, winter, cosy rooms, workshops and fantasy and space. Each scene card carries two marks, one for each game. "
                            "Finish both games of a scene and its frame turns gold. Tapping a card lets you pick which game to play.",
                            "New scenes can arrive over time, downloaded in the background when you are online. They appear in their own section with a New badge until you play them. The scenes that come with the game work fully offline.",
                            "On Android, Google Play Games adds two leaderboards, Longest streak and Total stars, and ten achievements, from finding all the differences in your first scene to a 30-day streak. "
                            "The podium and trophy buttons on the home screen open them. Signing in is optional, and it also turns on a cloud save that carries your progress to a new phone."]},
                     {'h': 'Tips for both games',
                      'ul': ["Scan in sections. Compare the top left of both pictures, then move across, instead of jumping around the whole scene.",
                             "Look for missing things as well as changed ones. A removed object is easy to overlook because your eye fills the gap.",
                             "Zoom in on busy corners. Shelves, windows and crowds hide the smallest changes.",
                             "In Puzzle, build the frame first with Show edges, then fill in large areas of one colour such as sky or water.",
                             "Save your free hints for the last stubborn difference or piece; a single hint still allows two stars."],
                      'p2': ["Dioralings is free with ads. One optional purchase in Settings, Remove ads, turns them off, and Restore purchase brings it back on a new phone. "
                             "A short how-to-play page is always available in Settings, under About."]}],
        'faq': [['How many differences are there in each scene?', 'Most scenes have between five and nine. A row of dots at the top has one dot per difference and fills in as you find them, and both pictures get a ring at each find.'],
                ['Do wrong taps lose the game?', 'No. Wrong taps cost nothing and there is no timer. Fewer missed taps only means more stars: four or fewer without hints gives three stars.'],
                ['What puzzle sizes are there?', 'Six, 12, 24 and 48 pieces. Twelve is the default, and 48 is the Master size for a long, detailed puzzle.'],
                ['How do I keep my daily streak?', "Finish any one scene from Today's set each day. You do not need all four. If a day passes without one, the streak starts again."],
                ['Can I play Dioralings offline?', 'Yes. All built-in scenes work offline. New scene packs, leaderboards and cloud save need an internet connection.']]},
 'tr': {'slug': 'dioralings-nasil-oynanir-fark-bulma-ve-yapboz-ipuclari',
        'title': 'Dioralings Nasıl Oynanır: Farkı Bul ve Yapboz İpuçları',
        'desc': 'Dioralings nasıl oynanır: farkları bul, aynı sahneyi yapboz olarak kur, yıldız kazan, günlük serini koru ve albümü doldur. Kurallar ve ipuçları.',
        'intro': 'Dioralings, aynı minyatür sahneler üzerine kurulu iki sakin oyundur: Farkı bul ve Yapboz. Her sahne korsan koyundan pastaneye kadar küçük bir dünyadır ve her biri iki şekilde oynanabilir. '
                 'Bu rehber iki oyunun nasıl işlediğini, yıldızların nasıl kazanıldığını, günlük setin ve serinin ne olduğunu ve albümün nasıl dolduğunu anlatır.',
        'sections': [{'h': 'Bir sahne, iki oyun',
                      'p': ['Ana ekranda iki büyük kart vardır. Farkı bul, bir sahnenin iki kopyasını gösterir ve neyin değiştiğini bulmanı ister. Yapboz aynı sahneyi parçalara ayırır, sen de yeniden birleştirirsin. '
                            'Her oyunun kendi sahne listesi vardır; bitirdiklerinin yanında onay işareti çıkar. Kartın altında kaç sahne bitirdiğini görürsün, örneğin 12/50 sahne.',
                            'Bir oyunda sahneyi bitirince sonuç kartı aynı sahnenin öbür oyununu önerir. Kabul edip hemen geçebilir ya da atlayabilirsin. '
                            'Sorulmasını istemiyorsan Ayarlar\'daki Oyun akışı bölümünde iki anahtar bu önerileri ayrı ayrı kapatır.']},
                     {'h': 'Farkı bul: nasıl oynanır',
                      'p': ['Özgün resim üstte, değişmiş kopyası altta durur. İkisi arasında birkaç fark vardır: kaybolan bir nesne, yeni beliren bir nesne, rengi değişen, yeri kayan ya da büyüyen bir şey. '
                            'Çoğu sahnede beş ile dokuz arası fark bulunur. Farka iki resimden birinde dokun; iki resimde de o noktada bir halka belirir.',
                            'Yanlış dokunuşun cezası yoktur. Üstteki saat yalnızca ileri sayar; geri sayım ya da oyunun bitmesi yoktur. Ekran yalnızca boşa dokunuşları sayar, çünkü bu sayı yıldızını etkiler. '
                            'Küçük ayrıntılar yakınlaştırınca kolaylaşır: iki parmakla yakınlaştır, bütün sahneyi yeniden görmek için Sığdır\'a bas.']},
                     {'h': 'Farkı bul\'da yıldızlar',
                      'p': ['Yıldızlar hızı değil temiz bir aramayı ödüllendirir. Bütün farkları ipucu kullanmadan ve en fazla dört boşa dokunuşla bulursan üç yıldız alırsın. '
                            'Bir ipucuyla ya da en fazla on boşa dokunuşla iki yıldız alırsın. Bunların dışında sahne yine biter ve bir yıldız verir; yani hiçbir sahnede kaybetmezsin.',
                            'İstediğin sahneyi yeniden oynayabilirsin. Oyun en iyi sonucunu saklar; ikinci ve daha sakin bir deneme bir yıldızı üçe çevirebilir.']},
                     {'h': 'Yapboz: sahneyi kurmak',
                      'p': ['Yapboz listesinden bir sahne seç ve boyutu belirle: 6 parça (Kolay), 12 (Orta), 24 (Zor) ya da 48 (Usta). Oyun son seçimini hatırlar. '
                            'Parçalar ekranın altındaki tepside başlar. Bir parçayı tahtadaki yerine sürükle; yeterince yaklaşınca yerine oturur.',
                            'Tahtadaki soluk rehber resmi gösterir. İlk yapbozları rahatlatır; daha zor bir deneme istediğinde Rehberi gizle ile kapatabilirsin. '
                            'Kenarları göster, kenar parçalarını turuncu bir çerçeveyle öne çıkarır ve içtekileri soldurur; böylece gerçek yapbozlarda çoğu kişinin yaptığı gibi önce çerçeveyi kurarsın.',
                            'Yarıda çıkarsan yapbozun, parçalar bıraktığın yerde kalacak şekilde kaydedilir ve o sahneyi aynı boyutta yeniden açtığında seni bekler.']},
                     {'h': 'Yapboz\'da yıldızlar',
                      'p': ['Yapboz yıldızları parça başına süreye bağlıdır, yani büyük yapbozlara daha çok süre tanınır. Parça başına yaklaşık 8 saniye ya da daha kısa sürede bitirirsen üç, '
                            'parça başına yaklaşık 18 saniye içinde bitirirsen iki yıldız alırsın. Daha yavaşı bir yıldızdır. 12 parçalık bir yapbozu bir buçuk dakikanın altında bitirmek üç yıldız demektir.',
                            'Ekranda yine de geri sayım yoktur. İstediğin kadar uğraşabilirsin, yapboz her zaman tamamlanır. Süre yalnızca kaç yıldız toplayacağını belirler.']},
                     {'h': 'İki oyunda da ipucu',
                      'p': ['Ampul düğmesi ipucu verir. Farkı bul\'da henüz bulmadığın bir farkı daire içine alır. Yapboz\'da bir parçayı yerine koyar. '
                            'Her sahne üç ücretsiz ipucuyla başlar ve sayı ampulün üzerinde yeşil olarak görünür. Bitince ampulde bir oynat işareti çıkar: kısa bir reklam izlersen bir ipucu daha kazanırsın. '
                            'Reklam yoksa oyun bunu söyler, biraz sonra yeniden deneyebilirsin.',
                            'İpucu iki oyunda da yıldızı aynı şekilde etkiler. Bir ipucu sahneyi en fazla iki yıldızla sınırlar, iki ya da daha fazla ipucu bir yıldız verir.']},
                     {'h': 'Günün seti ve serin',
                      'p': ['Ana ekranda her gün Günün seti görünür: herkes için aynı dört sahne, üçü Farkı bul ve biri 12 parçalık yapboz. Bitirdiğin her birinin üzerinde onay işareti belirir. '
                            'Setten bir sahne bitince sonuç kartı Günün setinde sıradaki seçeneğini sunar, böylece dördünü arka arkaya oynayabilirsin.',
                            'Seriyi korumak için dördünü de bitirmen gerekmez. Her gün bitirdiğin ilk sahne serine bir gün ekler ve şerit Bugünkü serin güvende yazar. '
                            'Bütün bir günü kaçırırsan seri sıfırdan başlar. Yarın yazan küçük kutu, yeni setin ne zaman geleceğini gösterir.']},
                     {'h': 'Albüm, yeni sahneler ve Play Games',
                      'p': ['Albüm bütün sahneleri deniz, kış, sıcak odalar, atölyeler, fantezi ve uzay gibi tema bölümlerinde toplar. Her sahne kartında her oyun için bir işaret olmak üzere iki işaret vardır. '
                            'Bir sahnenin iki oyununu da bitirirsen çerçevesi altın olur. Karta dokununca hangi oyunu oynayacağını seçersin.',
                            'Zamanla yeni sahneler gelebilir; internete bağlıyken arka planda indirilir. Oynayana kadar Yeni rozetiyle kendi bölümlerinde görünürler. Oyunla birlikte gelen sahneler tamamen internetsiz çalışır.',
                            'Android\'de Google Play Games iki liderlik tablosu, En uzun seri ve Toplam yıldız, ve ilk sahnende bütün farkları bulmaktan 30 günlük seriye kadar on başarım ekler. '
                            'Ana ekrandaki podyum ve kupa düğmeleri bunları açar. Giriş yapmak isteğe bağlıdır; giriş ilerlemeni yeni telefona taşıyan bulut kaydını da açar.']},
                     {'h': 'İki oyun için ipuçları',
                      'ul': ['Bölüm bölüm tara. Bütün sahnede gezinmek yerine iki resmin sol üst köşesini karşılaştır, sonra yana doğru ilerle.',
                             'Değişenler kadar eksik olanlara da bak. Kaldırılan bir nesneyi gözden kaçırmak kolaydır, çünkü göz boşluğu kendiliğinden doldurur.',
                             'Kalabalık köşeleri yakınlaştır. Raflar, pencereler ve kalabalıklar en küçük değişiklikleri saklar.',
                             'Yapboz\'da önce Kenarları göster ile çerçeveyi kur, sonra gökyüzü ya da su gibi tek renkli geniş alanları doldur.',
                             'Ücretsiz ipuçlarını en inatçı son fark ya da parça için sakla; tek bir ipucuyla hâlâ iki yıldız alabilirsin.'],
                      'p2': ['Dioralings reklamlı ve ücretsizdir. Ayarlardaki isteğe bağlı tek satın alma, Reklamları kaldır, reklamları kapatır; Satın almayı geri yükle ise yeni telefonda geri getirir. '
                             'Kısa bir nasıl oynanır sayfası Ayarlar\'da Hakkında bölümünde her zaman açılabilir.']}],
        'faq': [['Her sahnede kaç fark var?', 'Çoğu sahnede beş ile dokuz arası fark vardır. Üstteki noktalar her fark için birdir ve buldukça dolar; bulduğun her farkta iki resimde de halka belirir.'],
                ['Yanlış dokunuş oyunu kaybettirir mi?', 'Hayır. Yanlış dokunuşun cezası yoktur ve süre sınırı yoktur. Daha az boşa dokunuş yalnızca daha çok yıldız demektir: ipucusuz en fazla dört boşa dokunuş üç yıldız verir.'],
                ['Yapboz hangi boyutlarda var?', 'Altı, 12, 24 ve 48 parça. Varsayılan 12 parçadır; 48 parça uzun ve ayrıntılı bir yapboz için Usta boyutudur.'],
                ['Günlük serimi nasıl korurum?', 'Her gün Günün setinden herhangi bir sahneyi bitir. Dördünü de bitirmen gerekmez. Bir gün hiç bitirmeden geçerse seri baştan başlar.'],
                ['Dioralings internetsiz oynanır mı?', 'Evet. Oyunla gelen bütün sahneler internetsiz çalışır. Yeni sahne paketleri, liderlik tabloları ve bulut kaydı için internet gerekir.']]},
 'es': {'slug': 'como-jugar-a-dioralings-encuentra-las-diferencias-y-rompecabezas',
        'title': 'Cómo jugar a Dioralings: diferencias y rompecabezas',
        'desc': 'Aprende a jugar a Dioralings: encuentra las diferencias, arma la misma escena como rompecabezas, gana estrellas, mantén tu racha diaria y llena el álbum.',
        'intro': 'Dioralings son dos juegos tranquilos construidos sobre las mismas escenas en miniatura: Encuentra las diferencias y Rompecabezas. Cada escena es un mundo diminuto, desde una cala pirata hasta una pastelería, '
                 'y todas se pueden jugar de las dos maneras. Esta guía explica cómo funciona cada juego, cómo se ganan las estrellas, qué son el set diario y la racha, y cómo se llena el álbum.',
        'sections': [{'h': 'Una escena, dos juegos',
                      'p': ['La pantalla de inicio tiene dos tarjetas grandes. Encuentra las diferencias muestra dos copias de una escena y te pide descubrir qué ha cambiado. Rompecabezas corta esa misma escena en piezas para que la vuelvas a montar. '
                            'Cada juego tiene su propia lista de escenas, y una marca indica las que ya terminaste. Debajo de cada tarjeta ves cuántas llevas, por ejemplo 12/50 escenas.',
                            'Cuando terminas una escena en un juego, la tarjeta de resultado te ofrece el otro juego con la misma escena. Puedes aceptar y seguir enseguida o dejarlo para otro momento. '
                            'Si prefieres que no te lo pregunte, dos interruptores en Ajustes, dentro de Flujo de juego, desactivan cada sugerencia por separado.']},
                     {'h': 'Encuentra las diferencias: cómo se juega',
                      'p': ['La imagen original está arriba y la copia modificada, debajo. Entre ellas hay unas cuantas diferencias: un objeto que ha desaparecido, otro que ha aparecido, '
                            'algo que cambió de color, se movió o creció. La mayoría de las escenas tienen entre cinco y nueve. Toca una diferencia en cualquiera de las dos imágenes y en ambas aparece un anillo en ese punto.',
                            'Los toques fallidos no cuestan nada. El reloj de arriba solo cuenta hacia delante: no hay cuenta atrás ni fin de partida. La pantalla solo lleva la cuenta de los toques fallidos, porque influyen en tus estrellas. '
                            'Los detalles pequeños se ven mejor con zoom: pellizca con dos dedos para acercarte y pulsa Ajustar para volver a ver la escena completa.']},
                     {'h': 'Estrellas en Encuentra las diferencias',
                      'p': ['Las estrellas premian una búsqueda limpia, no la rapidez. Si encuentras todas las diferencias sin pistas y con cuatro toques fallidos o menos, consigues tres estrellas. '
                            'Con una pista, o con hasta diez toques fallidos, consigues dos. En cualquier otro caso la escena se completa igualmente con una estrella, así que nunca pierdes.',
                            'Puedes repetir cualquier escena. El juego guarda tu mejor resultado, de modo que un segundo intento con más calma puede convertir una estrella en tres.']},
                     {'h': 'Rompecabezas: montar la escena',
                      'p': ['Elige una escena en la lista de Rompecabezas y el tamaño: 6 piezas (Fácil), 12 (Medio), 24 (Difícil) o 48 (Maestro). El juego recuerda tu última elección. '
                            'Las piezas empiezan en una bandeja en la parte de abajo. Arrastra una pieza hasta su lugar en el tablero y, cuando está lo bastante cerca, encaja sola.',
                            'Una guía tenue en el tablero muestra la imagen. Hace que los primeros rompecabezas sean relajados, y puedes apagarla con Ocultar guía cuando quieras más reto. '
                            'Mostrar bordes pone delante las piezas del contorno con un marco naranja y atenúa las interiores, para que montes primero el marco, como hace mucha gente con los rompecabezas de verdad.',
                            'Si sales a mitad, tu rompecabezas se guarda con las piezas donde las dejaste, y te espera la próxima vez que abras esa escena con el mismo tamaño.']},
                     {'h': 'Estrellas en Rompecabezas',
                      'p': ['Las estrellas del rompecabezas dependen del tiempo por pieza, así que los más grandes tienen más margen. Si terminas en unos 8 segundos por pieza o menos, tres estrellas; '
                            'en unos 18 segundos por pieza, dos. Más lento, una. Un rompecabezas de 12 piezas en menos de minuto y medio son tres estrellas.',
                            'Aun así, en la pantalla no hay cuenta atrás. Puedes tardar lo que quieras y el rompecabezas siempre se completa. El tiempo solo decide cuántas estrellas te llevas.']},
                     {'h': 'Pistas en los dos juegos',
                      'p': ['El botón de la bombilla da una pista. En Encuentra las diferencias rodea con un círculo una diferencia que aún no has encontrado. En Rompecabezas coloca una pieza en su sitio. '
                            'Cada escena empieza con tres pistas gratis, que se ven como un número verde sobre la bombilla. Cuando se acaban, la bombilla muestra un icono de reproducir: mira un anuncio corto y consigues una más. '
                            'Si no hay anuncio disponible, el juego te lo dice y puedes intentarlo de nuevo en un momento.',
                            'Las pistas afectan a las estrellas igual en los dos juegos. Una pista limita la escena a dos estrellas, y dos o más pistas dan una estrella.']},
                     {'h': 'El set de hoy y tu racha',
                      'p': ['Cada día la pantalla de inicio muestra El set de hoy: cuatro escenas iguales para todos, tres de diferencias y un rompecabezas de 12 piezas. Cada una que terminas recibe una marca, '
                            'y al acabar una escena del set la tarjeta de resultado ofrece Siguiente del set de hoy, para que juegues las cuatro seguidas.',
                            'No hace falta terminar las cuatro para mantener la racha. La primera escena que completas cada día suma un día, y la franja indica Racha asegurada por hoy. '
                            'Si pasa un día entero sin completar ninguna, la racha vuelve a cero. Una casilla pequeña con la palabra Mañana muestra cuándo llega el próximo set.']},
                     {'h': 'El álbum, las escenas nuevas y Play Games',
                      'p': ['El álbum reúne todas las escenas en secciones temáticas, como el mar, el invierno, las habitaciones acogedoras, los talleres y la fantasía y el espacio. Cada tarjeta lleva dos marcas, una por juego. '
                            'Si terminas los dos juegos de una escena, su marco se vuelve dorado. Al tocar una tarjeta eliges a qué juego jugar.',
                            'Con el tiempo pueden llegar escenas nuevas, que se descargan en segundo plano cuando tienes conexión. Aparecen en su propia sección con una insignia de Nuevo hasta que las juegues. Las escenas incluidas en el juego funcionan sin conexión.',
                            'En Android, Google Play Games añade dos clasificaciones, la racha más larga y el total de estrellas, y diez logros, desde encontrar todas las diferencias de tu primera escena hasta una racha de 30 días. '
                            'Los botones del podio y del trofeo en la pantalla de inicio los abren. Iniciar sesión es opcional, y además activa un guardado en la nube que lleva tu progreso a un teléfono nuevo.']},
                     {'h': 'Consejos para los dos juegos',
                      'ul': ['Revisa por zonas. Compara la esquina superior izquierda de las dos imágenes y luego avanza hacia un lado, en lugar de saltar por toda la escena.',
                             'Busca lo que falta, no solo lo que cambió. Un objeto eliminado se pasa por alto con facilidad porque la vista rellena el hueco.',
                             'Amplía los rincones llenos de cosas. Estanterías, ventanas y grupos de figuras esconden los cambios más pequeños.',
                             'En Rompecabezas, monta primero el marco con Mostrar bordes y luego rellena las zonas grandes de un solo color, como el cielo o el agua.',
                             'Guarda las pistas gratis para la última diferencia o pieza rebelde; con una sola pista todavía puedes conseguir dos estrellas.'],
                      'p2': ['Dioralings es gratis con anuncios. Una compra opcional en Ajustes, Quitar anuncios, los elimina, y Restaurar compra la recupera en un teléfono nuevo. '
                             'En Ajustes, dentro de Acerca de, siempre tienes una página breve de Cómo se juega.']}],
        'faq': [['¿Cuántas diferencias hay en cada escena?', 'La mayoría tiene entre cinco y nueve. Arriba hay un punto por cada diferencia que se rellena al encontrarla, y en las dos imágenes aparece un anillo en cada hallazgo.'],
                ['¿Los toques fallidos hacen perder la partida?', 'No. No cuestan nada y no hay límite de tiempo. Menos toques fallidos solo significan más estrellas: cuatro o menos sin pistas dan tres estrellas.'],
                ['¿Qué tamaños de rompecabezas hay?', 'Seis, 12, 24 y 48 piezas. El tamaño por defecto es 12, y 48 es el nivel Maestro para un rompecabezas largo y detallado.'],
                ['¿Cómo mantengo mi racha diaria?', 'Termina cada día cualquier escena de El set de hoy. No hace falta completar las cuatro. Si pasa un día sin ninguna, la racha empieza de nuevo.'],
                ['¿Se puede jugar a Dioralings sin conexión?', 'Sí. Todas las escenas incluidas funcionan sin conexión. Los paquetes de escenas nuevas, las clasificaciones y el guardado en la nube necesitan internet.']]},
 'pt': {'slug': 'como-jogar-dioralings-jogo-dos-erros-e-quebra-cabeca',
        'title': 'Como jogar Dioralings: diferenças e quebra-cabeça',
        'desc': 'Aprenda a jogar Dioralings: encontre as diferenças, monte a mesma cena como quebra-cabeça, ganhe estrelas, mantenha a sequência diária e complete o álbum.',
        'intro': 'Dioralings são dois jogos tranquilos feitos sobre as mesmas cenas em miniatura: Encontre as diferenças e Quebra-cabeça. Cada cena é um mundo pequenininho, de uma enseada pirata a uma confeitaria, '
                 'e todas podem ser jogadas dos dois jeitos. Este guia explica como cada jogo funciona, como se ganham estrelas, o que são o conjunto diário e a sequência, e como o álbum vai sendo preenchido.',
        'sections': [{'h': 'Uma cena, dois jogos',
                      'p': ['A tela inicial tem dois cartões grandes. Encontre as diferenças mostra duas cópias de uma cena e pede que você descubra o que mudou. Quebra-cabeça corta a mesma cena em peças para você montar de novo. '
                            'Cada jogo tem sua própria lista de cenas, e uma marca indica as que você já terminou. Embaixo de cada cartão aparece quantas você concluiu, por exemplo 12/50 cenas.',
                            'Quando você termina uma cena em um jogo, o cartão de resultado oferece o outro jogo com a mesma cena. Dá para aceitar e seguir na hora ou deixar para depois. '
                            'Se preferir não ser perguntado, dois botões em Ajustes, na parte Fluxo do jogo, desligam cada sugestão separadamente.']},
                     {'h': 'Encontre as diferenças: como jogar',
                      'p': ['A imagem original fica em cima e a cópia modificada fica embaixo. Entre as duas existem algumas diferenças: um objeto que sumiu, outro que apareceu, '
                            'algo que mudou de cor, mudou de lugar ou cresceu. A maioria das cenas tem entre cinco e nove. Toque em uma diferença em qualquer uma das imagens e as duas ganham um anel naquele ponto.',
                            'Toques errados não custam nada. O relógio no alto só conta para a frente: não há contagem regressiva nem fim de jogo. A tela só conta os toques errados, porque eles influenciam suas estrelas. '
                            'Detalhes pequenos ficam mais fáceis com zoom: faça o gesto de pinça com dois dedos para ampliar e toque em Ajustar para ver a cena inteira de novo.']},
                     {'h': 'Estrelas em Encontre as diferenças',
                      'p': ['As estrelas premiam uma busca caprichada, não a pressa. Se você achar todas as diferenças sem dica e com no máximo quatro toques errados, ganha três estrelas. '
                            'Com uma dica, ou com até dez toques errados, ganha duas. Em qualquer outro caso a cena termina do mesmo jeito com uma estrela, então você nunca perde.',
                            'Você pode repetir qualquer cena. O jogo guarda seu melhor resultado, e uma segunda tentativa com mais calma pode transformar uma estrela em três.']},
                     {'h': 'Quebra-cabeça: montando a cena',
                      'p': ['Escolha uma cena na lista de Quebra-cabeça e o tamanho: 6 peças (Fácil), 12 (Médio), 24 (Difícil) ou 48 (Mestre). O jogo lembra da sua última escolha. '
                            'As peças começam em uma bandeja na parte de baixo da tela. Arraste uma peça até o lugar dela no tabuleiro e, quando chegar perto o bastante, ela se encaixa.',
                            'Um guia esmaecido no tabuleiro mostra a imagem. Ele deixa os primeiros quebra-cabeças tranquilos, e você pode desligá-lo em Ocultar guia quando quiser um desafio maior. '
                            'Mostrar bordas traz para a frente as peças da borda com uma moldura laranja e esmaece as do meio, para você montar primeiro a moldura, como muita gente faz com quebra-cabeças de verdade.',
                            'Se sair no meio, seu quebra-cabeça fica salvo com as peças onde você deixou, esperando a próxima vez que abrir aquela cena no mesmo tamanho.']},
                     {'h': 'Estrelas no Quebra-cabeça',
                      'p': ['As estrelas do quebra-cabeça dependem do tempo por peça, então os maiores têm mais folga. Terminando em cerca de 8 segundos por peça ou menos, são três estrelas; '
                            'em cerca de 18 segundos por peça, duas. Mais devagar que isso, uma. Um quebra-cabeça de 12 peças em menos de um minuto e meio vale três estrelas.',
                            'Mesmo assim, não há contagem regressiva na tela. Você pode levar o tempo que quiser e o quebra-cabeça sempre termina. O tempo só decide quantas estrelas você leva.']},
                     {'h': 'Dicas nos dois jogos',
                      'p': ['O botão da lâmpada dá uma dica. Em Encontre as diferenças ele circula uma diferença que você ainda não achou. No Quebra-cabeça ele coloca uma peça no lugar. '
                            'Cada cena começa com três dicas grátis, mostradas como um número verde sobre a lâmpada. Quando acabam, a lâmpada mostra um sinal de play: assista a um anúncio curto e ganhe mais uma. '
                            'Se não houver anúncio disponível, o jogo avisa e você pode tentar de novo em instantes.',
                            'As dicas afetam as estrelas do mesmo jeito nos dois jogos. Uma dica limita a cena a duas estrelas, e duas ou mais dicas dão uma estrela.']},
                     {'h': 'O conjunto de hoje e sua sequência',
                      'p': ['Todo dia a tela inicial mostra O conjunto de hoje: quatro cenas iguais para todo mundo, três de diferenças e um quebra-cabeça de 12 peças. Cada uma que você termina ganha uma marca, '
                            'e ao concluir uma cena do conjunto o cartão de resultado oferece Próxima do conjunto de hoje, para você jogar as quatro em sequência.',
                            'Não é preciso terminar as quatro para manter a sequência. A primeira cena que você conclui em cada dia soma um dia, e a faixa passa a dizer Sequência garantida por hoje. '
                            'Se passar um dia inteiro sem nenhuma, a sequência volta a zero. Uma caixinha com a palavra Amanhã mostra quando chega o próximo conjunto.']},
                     {'h': 'O álbum, as cenas novas e o Play Games',
                      'p': ['O álbum reúne todas as cenas em seções por tema, como o mar, o inverno, os quartos aconchegantes, as oficinas e a fantasia e o espaço. Cada cartão de cena tem duas marcas, uma para cada jogo. '
                            'Se você terminar os dois jogos de uma cena, a moldura dela fica dourada. Tocando em um cartão, você escolhe qual jogo quer jogar.',
                            'Com o tempo podem chegar cenas novas, baixadas em segundo plano quando você está online. Elas aparecem em uma seção própria com um selo de Novo até você jogá-las. As cenas que vêm com o jogo funcionam totalmente sem internet.',
                            'No Android, o Google Play Games acrescenta duas classificações, a maior sequência e o total de estrelas, e dez conquistas, de achar todas as diferenças da sua primeira cena até uma sequência de 30 dias. '
                            'Os botões do pódio e do troféu na tela inicial abrem tudo isso. Entrar na conta é opcional e também liga um salvamento na nuvem que leva seu progresso para um celular novo.']},
                     {'h': 'Dicas para os dois jogos',
                      'ul': ['Procure por partes. Compare o canto superior esquerdo das duas imagens e depois avance para o lado, em vez de pular pela cena inteira.',
                             'Procure o que falta, não só o que mudou. Um objeto removido passa despercebido com facilidade, porque o olho preenche o vazio.',
                             'Amplie os cantos cheios de coisas. Prateleiras, janelas e grupos de personagens escondem as menores mudanças.',
                             'No Quebra-cabeça, monte primeiro a moldura com Mostrar bordas e depois preencha as áreas grandes de uma só cor, como o céu ou a água.',
                             'Guarde as dicas grátis para a última diferença ou peça teimosa; com uma única dica ainda dá para ganhar duas estrelas.'],
                      'p2': ['Dioralings é grátis com anúncios. Uma compra opcional em Ajustes, Remover anúncios, tira os anúncios, e Restaurar compra a recupera em um celular novo. '
                             'Em Ajustes, na parte Sobre, há sempre uma página curta de Como jogar.']}],
        'faq': [['Quantas diferenças há em cada cena?', 'A maioria tem entre cinco e nove. No alto há um ponto para cada diferença, que se preenche quando você a encontra, e as duas imagens ganham um anel a cada achado.'],
                ['Toques errados fazem perder o jogo?', 'Não. Toques errados não custam nada e não há limite de tempo. Menos toques errados só significam mais estrelas: quatro ou menos sem dicas dão três estrelas.'],
                ['Quais tamanhos de quebra-cabeça existem?', 'Seis, 12, 24 e 48 peças. O padrão é 12, e 48 é o tamanho Mestre, para um quebra-cabeça longo e detalhado.'],
                ['Como mantenho minha sequência diária?', 'Termine qualquer cena de O conjunto de hoje a cada dia. Não precisa concluir as quatro. Se passar um dia sem nenhuma, a sequência recomeça.'],
                ['Dá para jogar Dioralings sem internet?', 'Sim. Todas as cenas que vêm com o jogo funcionam sem internet. Os pacotes de cenas novas, as classificações e o salvamento na nuvem precisam de conexão.']]},
}
