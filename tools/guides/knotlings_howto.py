# Rehber: Knotlings, "nasil oynanir". Dayanak: Knotlings/shared game/Levels.kt (Element.intro: Capa 2 Rihtim, Ikizler 5 Meyve Bahcesi, Kayalar 8 Kanyon,
# Kisa ip 11 Deniz Feneri, Ray 14 Tren Deposu, Tombul 17 Akvaryum; eski ogeler 3'un katlari + 10 + 15. bolumde), game/Play.kt (geri al, bastan, ipucu plani),
# game/Geometry.kt (birakinca en yakin gecerli yere oturtma), ui/PlayScreen.kt (alt cubuk: geri al | hamle | bastan; surukleneni parmagin ~46 dp ustunde tasir;
# ogretici bolumde ilk ipucu yildiz dusurmez), ui/Core.kt (knotStarsFor: 0 ipucu 3, 1 ipucu 2, 2+ 1; en az hamle rekoru), ui/Ads.kt (HintRules.FREE = 3, sonra odullu reklam),
# ui/App.kt (DAILY_UNLOCK = Cayir 5. bolum), game/Friends.kt (60 arkadas, dunya basina 3: Cayir'da 1. bolum yoksa 7., 15. bolum, dunyanin tum yildizlari),
# ui/Games.kt (tablolar longest_streak + clean_solves, 11 basarim), i18n/Dict.kt (ekran etiketleri 4 dil), PROJE_NOTLARI.md, market_assets/listing.md.
GUIDE = {'id': 'knotlings-how-to-play',
 'app': 'knotlings',
 'date': '2026-12-12',
 'en': {'slug': 'how-to-play-knotlings-untangle-puzzle-tips',
        'title': 'How to Play Knotlings: Untangle Puzzle Rules and Tips',
        'desc': 'Learn how to play Knotlings: drag the Knotlings until no rope crosses, master the six twists, earn stars without hints and keep a daily streak.',
        'intro': "Knotlings is a calm untangle puzzle. Round little characters are tied together with ropes, and your job is to move them until no two ropes cross. "
                 "This guide covers the basic rule, how moving works, the six twists that join in later worlds, hints and stars, the Daily Knot and the friends you collect along the way.",
        'sections': [{'h': 'The goal: no crossing ropes',
                      'p': ["Every level starts as a tangle. Some ropes cross each other, and each crossing is marked by a small red spark. The number next to the spark at the top of the screen tells you how many problems are left. "
                            "Drag the Knotlings around the board to pull the ropes apart. When the counter reaches zero, the ropes turn green, the Knotlings hop and cheer, and the level is solved.",
                            "A rope that crosses another is drawn red and thicker, and a free rope is thin and green, so you can read the board even without the colours. "
                            "The faces help too: a Knotling looks worried while one of its ropes is red and smiles when all of them are clear.",
                            "There is no timer, no move limit and no way to lose. You can take as long as you like on any level."]},
                     {'h': 'Moving Knotlings',
                      'p': ["Touch a Knotling and drag it. While you hold it, it floats a little above your fingertip, so your finger never hides it or the ropes around it. "
                            "Let go and it stays where you dropped it. If that spot is too close to another Knotling or sits right on a rope, it slides to the nearest free spot instead. "
                            "Knotlings you did not touch never move on their own.",
                            "The level is only checked after you let go. If the counter touches zero for a moment while you are still dragging, nothing happens until you drop the Knotling in a spot that keeps it at zero.",
                            "Three buttons sit under the board. Undo on the left takes back your last move. The number in the middle counts your moves. Restart on the right puts every Knotling back where the level began. "
                            "Neither Undo nor Restart costs anything, so feel free to experiment."]},
                     {'h': 'How to untangle faster',
                      'ul': ["Start with the Knotling that has the most ropes. Moving a busy one often clears several sparks at once.",
                             "Build an outer ring first. Knotlings with only two ropes usually belong on the edge of the shape, and the rest can be tucked inside.",
                             "Use the whole board. Pulling one Knotling to an empty corner makes it easier to see which ropes really cross.",
                             "Watch the counter as you drag. It updates live, so you can feel out a good spot before you let go.",
                             "If the board gets messy, Restart is often quicker than undoing ten moves."],
                      'p2': ["Every level has been checked to be solvable, and most have more than one solution. Any layout with zero problems counts."]},
                     {'h': 'Worlds and the six twists',
                      'p': ["Knotlings has 300 levels in 20 worlds of 15 levels each, from Meadow and Docks to Volcano, Sky Castle and Observatory. Finish a world to open the next one. "
                            "The number of Knotlings grows slowly through the game, and levels 5 and 10 of each world are a little gentler before the world finale at level 15.",
                            "Every three worlds a new twist joins in. Its first two levels teach it with a moving hand and no text:"],
                      'ul': ["Anchors (Docks): a Knotling with an anchor badge cannot move. Plan the others around it.",
                             "Twins (Orchard): two Knotlings joined by a short stick. Move one and the other comes along. The stick counts like a rope, so it must not cross anything either.",
                             "Rocks (Canyon): no rope may pass over a rock, and Knotlings cannot stand on rocks.",
                             "Short ropes (Lighthouse): a striped rope only stretches a little. Pull its ends too far apart and it turns red.",
                             "Rails (Railyard): a Knotling on a rail can only slide along its track.",
                             "Chunky Knotlings (Aquarium): bigger Knotlings that need more room."],
                      'p2': ["The counter counts every problem, not only crossings. A rope over a rock or an overstretched short rope also keeps it above zero. "
                             "In later worlds the older twists come back and mix together, mostly on every third level and in the finale."]},
                     {'h': 'Hints and stars',
                      'p': ["The lightbulb in the top corner gives a hint. It looks at your own board, not at a stored answer, and shows a good next move: the Knotling to move glows and a golden path leads to a faint copy of it at the target spot. "
                            "It keeps your own layout whenever it can, so you rarely lose the work you have already done.",
                            "Each level starts with three free hints. When they are used up, the bulb shows a play mark, and a short video gives you one more. If no video is available, the game says so and you can try again a little later.",
                            "Stars depend only on hints. Solve a level without hints for three stars, with one hint for two, and with more for one. Moves and time do not matter, and Undo and Restart never cost stars. "
                            "In the teaching levels the first hint is free and does not lower your stars. The result card also shows your move count and says New best! when you beat your own record for that level."]},
                     {'h': 'The Daily Knot and your streak',
                      'p': ["After level 5 of Meadow, the Daily Knot opens from the calendar button on the map. Every day brings one new knot, the same for everyone, and it gets harder toward Sunday. "
                            "A row of seven dots shows the week, each solved day gets a small flame, and the screen shows your current streak in days.",
                            "Solve the Daily Knot every day to grow your streak. Miss a day and the streak starts again. Once today's knot is solved, the screen shows a countdown to the next one."]},
                     {'h': 'Friends and your leader',
                      'p': ["There are 60 friends to meet, three in every world. In Meadow the first one joins at level 1; in the other worlds the first arrives at level 7. The second comes with the world finale at level 15, "
                            "and the third when you collect all 45 stars in that world. Each friend has a name, a look and a one-line personality.",
                            "Open Friends from the map to see your collection. Friends you have not met yet are shown as silhouettes, with a short note on where to find them. "
                            "Tap a friend and choose Make leader. Your leader stands next to your next level on the map and peeks over the board while you play: it gasps when you grab a Knotling, hops when the counter drops and dozes off if you wait too long. "
                            "Friends are just for fun and do not make levels easier."]},
                     {'h': 'Play Games, settings and ads',
                      'p': ["On Android, signing in to Google Play Games adds two leaderboards, Longest streak and levels solved without hints, eleven achievements and a cloud save that carries your progress to a new phone. "
                            "Signing in is optional and the game works fully offline without an account.",
                            "Settings has sound, vibration and language (English, Turkish, Spanish and Portuguese), plus a How to play page with small animated examples. "
                            "Knotlings is free with ads; an optional purchase, Remove ads, turns them off, and Restore purchase brings it back on a new phone. Rewarded videos are always your choice and only give an extra hint."]}],
        'faq': [['What is the goal in Knotlings?', 'Drag the Knotlings until no two ropes cross. A spark marks each crossing, and when the counter at the top reaches zero the ropes turn green and the level is solved.'],
                ['Can I lose a level?', 'No. There is no timer, no move limit and no game over. Undo and Restart are free and never cost stars.'],
                ['How are stars earned?', 'Only hints matter: no hints gives three stars, one hint two stars and more hints one star. Your move count is only a personal record.'],
                ['Why is the counter not zero when no ropes cross?', 'The counter counts every problem. A rope passing over a rock or a striped short rope pulled too far also counts, so fix those too.'],
                ['When does the Daily Knot open?', 'After you finish level 5 of the first world, Meadow. Solve it every day to grow your streak; it gets harder toward Sunday.']]},
 'tr': {'slug': 'knotlings-nasil-oynanir-ip-cozme-bulmacasi-ipuclari',
        'title': 'Knotlings Nasıl Oynanır: İp Çözme Bulmacası Kuralları',
        'desc': "Knotlings nasıl oynanır: Knotling'leri hiçbir ip kesişmeyecek şekilde sürükle, altı yeni ögeyi öğren, ipucusuz yıldız topla, günlük serini koru.",
        'intro': "Knotlings sakin bir ip çözme bulmacasıdır. Yuvarlak, küçük karakterler birbirine iplerle bağlıdır; senin işin onları hiçbir iki ip kesişmeyecek şekilde yerleştirmek. "
                 "Bu rehber temel kuralı, taşımanın nasıl işlediğini, ileriki dünyalarda gelen altı ögeyi, ipuçlarını ve yıldızları, Günün Düğümü'nü ve yol boyunca tanıştığın arkadaşları anlatır.",
        'sections': [{'h': 'Amaç: hiçbir ip kesişmesin',
                      'p': ["Her bölüm karışık bir düğümle başlar. Bazı ipler birbirini keser ve her kesişme noktasında küçük, kırmızı bir kıvılcım çıkar. Ekranın üstündeki kıvılcımın yanındaki sayı kaç sorun kaldığını gösterir. "
                            "Knotling'leri tahtada sürükleyerek ipleri birbirinden ayır. Sayaç sıfıra inince ipler yeşile döner, Knotling'ler zıplayıp sevinir ve bölüm çözülür.",
                            "Başka bir ipi kesen ip kırmızı ve daha kalın, serbest ip ise ince ve yeşil çizilir; yani renkleri ayırt etmeden de tahtayı okuyabilirsin. "
                            "Yüzler de yardım eder: iplerinden biri kırmızıyken Knotling endişeli bakar, hepsi açılınca gülümser.",
                            "Süre sınırı, hamle sınırı ya da kaybetmek yoktur. Her bölümde istediğin kadar düşünebilirsin; acele etmeden denemek, yanlış yere bırakıp geri almak bu oyunun doğal bir parçasıdır."]},
                     {'h': "Knotling'leri taşımak",
                      'p': ["Bir Knotling'e dokun ve sürükle. Tuttuğun sürece parmağının biraz üstünde süzülür; böylece parmağın ne onu ne de çevresindeki ipleri kapatır. "
                            "Bıraktığında bıraktığın yerde kalır. O nokta başka bir Knotling'e fazla yakınsa ya da tam bir ipin üstündeyse, en yakın boş yere kayar. "
                            "Dokunmadığın Knotling'ler kendi kendine asla yer değiştirmez.",
                            "Bölüm ancak bıraktıktan sonra denetlenir. Sürüklerken sayaç bir an sıfıra değse bile, Knotling'i sayacı sıfırda tutan bir yere bırakana kadar bir şey olmaz.",
                            "Tahtanın altında üç öge vardır. Soldaki Geri al son hamleni geri alır. Ortadaki sayı hamlelerini sayar. Sağdaki Baştan başlat bütün Knotling'leri bölümün başındaki yerlerine koyar. "
                            "Geri al da Baştan başlat da hiçbir şeye mal olmaz; gönül rahatlığıyla deneme yapabilirsin."]},
                     {'h': 'Daha hızlı çözmenin yolları',
                      'ul': ["En çok ipi olan Knotling'le başla. Kalabalık bir Knotling'i taşımak çoğu zaman birkaç kıvılcımı birden söndürür.",
                             "Önce dış halkayı kur. Yalnız iki ipi olan Knotling'ler genellikle şeklin kenarına aittir; diğerleri içeri yerleştirilebilir.",
                             "Tahtanın tamamını kullan. Bir Knotling'i boş bir köşeye çekmek, hangi iplerin gerçekten kesiştiğini görmeyi kolaylaştırır.",
                             "Sürüklerken sayaca bak. Sayaç anında güncellenir; bırakmadan önce iyi bir yer bulabilirsin.",
                             "Tahta iyice karıştıysa on hamle geri almak yerine Baştan başlat çoğu zaman daha hızlıdır.",
                             "Çapalı ya da raydaki gibi hareketi kısıtlı Knotling'ler varsa önce onlara bak. Sabit noktalar şeklin nereye kurulacağını çoğu zaman kendileri söyler.",
                             "Kesişen iki ipi gördüğünde dört ucundan hangisinin en az ipe bağlı olduğuna bak; genellikle onu karşı tarafa taşımak en kolay çözümdür."],
                      'p2': ["Her bölümün çözülebildiği denetlenmiştir ve çoğunun birden fazla çözümü vardır. Sorun sayısı sıfır olan her yerleşim geçerlidir."]},
                     {'h': 'Dünyalar ve altı yeni öge',
                      'p': ["Knotlings'te 15'er bölümlük 20 dünyada 300 bölüm var: Çayır ve Rıhtım'dan Yanardağ'a, Gök Şatosu'na ve Gözlemevi'ne kadar. Bir dünyayı bitirince sıradaki açılır. "
                            "Knotling sayısı oyun boyunca yavaş yavaş artar; her dünyanın 5. ve 10. bölümü biraz daha hafiftir, 15. bölüm ise dünyanın finalidir.",
                            "Her üç dünyada bir yeni bir öge gelir. İlk iki bölümü onu yazısız, hareket eden bir el işaretiyle öğretir:"],
                      'ul': ["Çapalar (Rıhtım): çapa rozetli Knotling yerinden oynamaz. Diğerlerini ona göre yerleştir.",
                             "İkizler (Meyve Bahçesi): kısa bir sapla bağlı iki Knotling. Birini taşıyınca diğeri de gelir. Sap da ip gibi sayılır, yani o da hiçbir şeyi kesmemeli.",
                             "Kayalar (Kanyon): hiçbir ip kayanın üstünden geçemez; Knotling'ler de kayanın üstüne çıkamaz.",
                             "Kısa ipler (Deniz Feneri): çizgili ip yalnız biraz uzar. Uçlarını fazla açarsan kırmızıya döner.",
                             "Raylar (Tren Deposu): raydaki Knotling yalnız kendi hattı boyunca kayar.",
                             "Tombul Knotling'ler (Akvaryum): daha iri Knotling'ler, daha çok yer isterler."],
                      'p2': ["Sayaç yalnız kesişmeleri değil, her sorunu sayar. Kayanın üstünden geçen bir ip ya da fazla gerilmiş kısa ip de sayacı sıfırın üstünde tutar. "
                             "İleriki dünyalarda eski ögeler geri gelir ve birbirine karışır; bu daha çok her üç bölümde bir ve finallerde olur."]},
                     {'h': 'İpuçları ve yıldızlar',
                      'p': ["Üst köşedeki ampul ipucu verir. Kayıtlı bir cevaba değil, senin tahtana bakar ve iyi bir sonraki hamleyi gösterir: taşınacak Knotling parlar, altın renkli bir yol hedefteki soluk kopyasına uzanır. "
                            "Kendi kurduğun düzeni mümkün olduğunca korur; o ana kadar yaptığın iş nadiren bozulur.",
                            "Her bölüm üç ücretsiz ipucuyla başlar. Bitince ampulde bir oynat işareti çıkar ve kısa bir video bir ipucu daha verir. O an video yoksa oyun bunu söyler, biraz sonra yeniden deneyebilirsin.",
                            "Yıldızlar yalnız ipucuna bağlıdır. İpucusuz çözüm üç yıldız, bir ipucuyla iki, daha fazlasıyla bir yıldız kazandırır. Hamle sayısı ve süre önemli değildir; Geri al ve Baştan başlat yıldız götürmez. "
                            "Öğretici bölümlerde ilk ipucu ücretsizdir ve yıldızını düşürmez. Sonuç kartı hamle sayını da gösterir; o bölümdeki kendi rekorunu geçersen Yeni rekor! yazar."]},
                     {'h': 'Günün Düğümü ve serin',
                      'p': ["Çayır'ın 5. bölümünü bitirince haritadaki takvim düğmesinden Günün Düğümü açılır. Her gün herkes için aynı yeni bir düğüm gelir ve pazara doğru zorlaşır. "
                            "Yedi noktalık bir sıra haftayı gösterir; çözdüğün her günde küçük bir alev yanar, ekranda da güncel serin gün olarak yazar.",
                            "Serini büyütmek için Günün Düğümü'nü her gün çöz. Bir gün kaçırırsan seri baştan başlar. Bugünkü düğümü çözünce ekranda bir sonrakine kalan süre görünür."]},
                     {'h': 'Arkadaşlar ve liderin',
                      'p': ["Tanışacağın 60 arkadaş var, her dünyada üç tane. Çayır'da ilki 1. bölümde gelir, diğer dünyalarda ilki 7. bölümde. İkincisi 15. bölümdeki dünya finaliyle, "
                            "üçüncüsü o dünyanın 45 yıldızının hepsini toplayınca gelir. Her arkadaşın bir adı, bir görünüşü ve tek cümlelik bir kişiliği vardır.",
                            "Koleksiyonunu görmek için haritadan Arkadaşlar'ı aç. Henüz tanışmadığın arkadaşlar silüet olarak, nerede bulunacaklarını anlatan kısa bir notla görünür. "
                            "Bir arkadaşa dokun ve Lider yap'ı seç. Liderin haritada sıradaki bölümünün yanında durur, oynarken tahtanın üstünden bakar: bir Knotling'i tuttuğunda şaşırır, sayaç düşünce zıplar, uzun süre beklersen uyuklar. "
                            "Arkadaşlar yalnız eğlence içindir, bölümleri kolaylaştırmaz."]},
                     {'h': 'Play Games, ayarlar ve reklamlar',
                      'p': ["Android'de Google Play Games'e giriş yapınca iki liderlik tablosu (en uzun seri ve ipucusuz çözülen bölüm sayısı), on bir başarım ve ilerlemeni yeni telefona taşıyan bulut kaydı açılır. "
                            "Giriş isteğe bağlıdır; oyun hesapsız ve tamamen çevrimdışı çalışır.",
                            "Ayarlar'da ses, titreşim ve dil (İngilizce, Türkçe, İspanyolca, Portekizce) seçenekleri ile küçük canlı örnekli bir Nasıl oynanır sayfası bulunur. "
                            "Knotlings reklamlı ve ücretsizdir; isteğe bağlı Reklamları kaldır satın alımı reklamları kapatır, Satın almayı geri yükle onu yeni telefona getirir. Ödüllü videolar her zaman senin tercihindir ve yalnız ek bir ipucu verir."]}],
        'faq': [["Knotlings'te amaç ne?", "Knotling'leri hiçbir iki ip kesişmeyecek şekilde sürüklemek. Her kesişmede bir kıvılcım çıkar; üstteki sayaç sıfıra inince ipler yeşile döner ve bölüm çözülür."],
                ['Bir bölümü kaybedebilir miyim?', 'Hayır. Süre sınırı, hamle sınırı ya da oyun sonu yoktur. Geri al ve Baştan başlat ücretsizdir, yıldız götürmez.'],
                ['Yıldızlar nasıl kazanılır?', 'Yalnız ipucu sayısı önemlidir: ipucusuz üç, bir ipucuyla iki, daha fazlasıyla bir yıldız. Hamle sayısı yalnız kişisel rekordur.'],
                ['Hiçbir ip kesişmiyor ama sayaç neden sıfır değil?', 'Sayaç her sorunu sayar. Kayanın üstünden geçen bir ip ya da fazla çekilmiş çizgili kısa ip de sayılır; onları da düzelt.'],
                ['Günün Düğümü ne zaman açılır?', "İlk dünya Çayır'ın 5. bölümünü bitirince. Serini büyütmek için her gün çöz; pazara doğru zorlaşır."]]},
 'es': {'slug': 'como-jugar-knotlings-puzle-de-desenredar-cuerdas',
        'title': 'Cómo jugar a Knotlings: reglas y trucos para desenredar',
        'desc': 'Aprende a jugar a Knotlings: mueve a los Knotlings hasta que ninguna cuerda se cruce, domina los seis giros, gana estrellas sin pistas y mantén tu racha.',
        'intro': "Knotlings es un puzle tranquilo de desenredar. Unos personajes pequeños y redondos están atados con cuerdas, y tu tarea es moverlos hasta que ninguna cuerda se cruce con otra. "
                 "Esta guía explica la regla básica, cómo se mueven las piezas, los seis giros que aparecen en mundos posteriores, las pistas y las estrellas, el Nudo del día y los amigos que vas conociendo.",
        'sections': [{'h': 'El objetivo: ninguna cuerda cruzada',
                      'p': ["Cada nivel empieza como un enredo. Algunas cuerdas se cruzan, y cada cruce tiene una pequeña chispa roja. El número junto a la chispa, arriba en la pantalla, indica cuántos problemas quedan. "
                            "Arrastra a los Knotlings por el tablero para separar las cuerdas. Cuando el contador llega a cero, las cuerdas se vuelven verdes, los Knotlings saltan de alegría y el nivel está resuelto.",
                            "Una cuerda que cruza a otra se dibuja roja y más gruesa, y una cuerda libre es fina y verde, así que el tablero se entiende incluso sin distinguir los colores. "
                            "Las caras también ayudan: un Knotling pone cara de preocupación mientras alguna de sus cuerdas está roja y sonríe cuando todas quedan libres.",
                            "No hay tiempo límite, ni límite de movimientos, ni forma de perder. Puedes pensar todo lo que quieras en cada nivel."]},
                     {'h': 'Cómo mover a los Knotlings',
                      'p': ["Toca un Knotling y arrástralo. Mientras lo sostienes, flota un poco por encima de tu dedo, así que el dedo nunca lo tapa a él ni a las cuerdas que lo rodean. "
                            "Al soltarlo, se queda donde lo dejaste. Si ese lugar está demasiado cerca de otro Knotling o justo encima de una cuerda, se desliza al hueco libre más cercano. "
                            "Los Knotlings que no tocas nunca se mueven solos.",
                            "El nivel solo se comprueba cuando sueltas. Si el contador marca cero un instante mientras arrastras, no pasa nada hasta que dejas al Knotling en un sitio que mantenga el cero.",
                            "Debajo del tablero hay tres elementos. Deshacer, a la izquierda, anula tu último movimiento. El número del centro cuenta tus movimientos. Reiniciar, a la derecha, devuelve a todos los Knotlings a su lugar inicial. "
                            "Ni Deshacer ni Reiniciar cuestan nada, así que puedes probar con tranquilidad."]},
                     {'h': 'Trucos para desenredar más rápido',
                      'ul': ["Empieza por el Knotling que tiene más cuerdas. Mover uno muy conectado suele apagar varias chispas a la vez.",
                             "Arma primero un anillo exterior. Los Knotlings con solo dos cuerdas suelen ir en el borde de la figura, y el resto cabe dentro.",
                             "Usa todo el tablero. Llevar un Knotling a una esquina vacía ayuda a ver qué cuerdas se cruzan de verdad.",
                             "Mira el contador mientras arrastras. Se actualiza al momento, así que puedes buscar un buen sitio antes de soltar.",
                             "Si el tablero se complica mucho, Reiniciar suele ser más rápido que deshacer diez movimientos."],
                      'p2': ["Se ha comprobado que todos los niveles tienen solución, y la mayoría tiene más de una. Cualquier disposición con cero problemas es válida."]},
                     {'h': 'Los mundos y los seis giros',
                      'p': ["Knotlings tiene 300 niveles en 20 mundos de 15 niveles cada uno, desde Pradera y Muelle hasta Volcán, Castillo del Cielo y Observatorio. Al terminar un mundo se abre el siguiente. "
                            "La cantidad de Knotlings crece poco a poco, y los niveles 5 y 10 de cada mundo son algo más suaves antes de la gran final en el nivel 15.",
                            "Cada tres mundos aparece un giro nuevo. Sus dos primeros niveles lo enseñan con una mano animada y sin texto:"],
                      'ul': ["Anclas (Muelle): un Knotling con insignia de ancla no se puede mover. Coloca a los demás a su alrededor.",
                             "Gemelos (Huerto): dos Knotlings unidos por un palito corto. Mueve uno y el otro lo acompaña. El palito cuenta como una cuerda, así que tampoco debe cruzar nada.",
                             "Rocas (Cañón): ninguna cuerda puede pasar sobre una roca, y los Knotlings no pueden subirse a ellas.",
                             "Cuerdas cortas (Faro): la cuerda a rayas solo se estira un poco. Si separas demasiado sus extremos, se pone roja.",
                             "Rieles (Patio de Trenes): un Knotling sobre un riel solo puede deslizarse por su vía.",
                             "Knotlings rechonchos (Acuario): son más grandes y necesitan más espacio."],
                      'p2': ["El contador cuenta todos los problemas, no solo los cruces. Una cuerda sobre una roca o una cuerda corta demasiado estirada también lo mantienen por encima de cero. "
                             "En los mundos posteriores los giros anteriores vuelven y se mezclan, sobre todo cada tres niveles y en la final."]},
                     {'h': 'Pistas y estrellas',
                      'p': ["La bombilla de la esquina superior da una pista. Mira tu propio tablero, no una respuesta guardada, y muestra un buen siguiente movimiento: el Knotling que debes mover brilla y un camino dorado lleva hasta una copia transparente en el lugar de destino. "
                            "Respeta tu propia disposición siempre que puede, así que rara vez pierdes lo que ya has logrado.",
                            "Cada nivel empieza con tres pistas gratis. Cuando se acaban, la bombilla muestra un símbolo de reproducir y un video corto te da una más. Si no hay video disponible, el juego te avisa y puedes intentarlo un poco más tarde.",
                            "Las estrellas solo dependen de las pistas. Sin pistas ganas tres estrellas, con una pista dos y con más pistas una. Los movimientos y el tiempo no cuentan, y Deshacer y Reiniciar nunca quitan estrellas. "
                            "En los niveles de enseñanza la primera pista es gratis y no baja tus estrellas. La tarjeta de resultado también muestra tus movimientos y dice ¡Nuevo récord! cuando superas tu propia marca en ese nivel."]},
                     {'h': 'El Nudo del día y tu racha',
                      'p': ["Después del nivel 5 de Pradera, el Nudo del día se abre desde el botón del calendario en el mapa. Cada día llega un nudo nuevo, el mismo para todos, y se vuelve más difícil hacia el domingo. "
                            "Una fila de siete puntos muestra la semana, cada día resuelto lleva una pequeña llama y la pantalla indica tu racha actual en días.",
                            "Resuelve el Nudo del día cada día para aumentar tu racha. Si faltas un día, la racha vuelve a empezar. Cuando ya resolviste el de hoy, la pantalla muestra cuánto falta para el siguiente."]},
                     {'h': 'Los amigos y tu líder',
                      'p': ["Hay 60 amigos por conocer, tres en cada mundo. En Pradera el primero llega en el nivel 1; en los demás mundos, en el nivel 7. El segundo llega con la final del mundo en el nivel 15, "
                            "y el tercero cuando consigues las 45 estrellas de ese mundo. Cada amigo tiene un nombre, un aspecto y una frase que resume su forma de ser.",
                            "Abre Amigos desde el mapa para ver tu colección. Los que aún no conoces aparecen como siluetas, con una nota breve que indica dónde encontrarlos. "
                            "Toca un amigo y elige Hacer líder. Tu líder se coloca junto a tu siguiente nivel en el mapa y se asoma por encima del tablero mientras juegas: se sorprende cuando agarras un Knotling, salta cuando baja el contador y se queda dormido si esperas demasiado. "
                            "Los amigos son solo para divertirse y no hacen más fáciles los niveles."]},
                     {'h': 'Play Juegos, ajustes y anuncios',
                      'p': ["En Android, al iniciar sesión en Google Play Juegos tienes dos clasificaciones (racha más larga y niveles resueltos sin pistas), once logros y un guardado en la nube que lleva tu progreso a un teléfono nuevo. "
                            "Iniciar sesión es opcional y el juego funciona completamente sin conexión y sin cuenta.",
                            "En Ajustes hay sonido, vibración e idioma (inglés, turco, español y portugués), además de una página Cómo se juega con pequeños ejemplos animados. "
                            "Knotlings es gratis con anuncios; una compra opcional, Quitar anuncios, los desactiva, y Restaurar compra la recupera en un teléfono nuevo. Los videos con recompensa siempre son opcionales y solo dan una pista extra."]}],
        'faq': [['¿Cuál es el objetivo en Knotlings?', 'Mover a los Knotlings hasta que ninguna cuerda se cruce con otra. Cada cruce tiene una chispa; cuando el contador de arriba llega a cero, las cuerdas se vuelven verdes y el nivel está resuelto.'],
                ['¿Puedo perder un nivel?', 'No. No hay tiempo límite, ni límite de movimientos, ni fin de partida. Deshacer y Reiniciar son gratis y no quitan estrellas.'],
                ['¿Cómo se ganan las estrellas?', 'Solo cuentan las pistas: sin pistas tres estrellas, con una pista dos y con más pistas una. Los movimientos son solo un récord personal.'],
                ['¿Por qué el contador no está en cero si ninguna cuerda se cruza?', 'El contador cuenta todos los problemas. Una cuerda que pasa sobre una roca o una cuerda corta a rayas demasiado estirada también cuentan.'],
                ['¿Cuándo se abre el Nudo del día?', 'Al terminar el nivel 5 del primer mundo, Pradera. Resuélvelo cada día para aumentar tu racha; se vuelve más difícil hacia el domingo.']]},
 'pt': {'slug': 'como-jogar-knotlings-quebra-cabeca-de-desembaracar-cordas',
        'title': 'Como jogar Knotlings: regras e dicas para desembaraçar',
        'desc': 'Aprenda a jogar Knotlings: arraste os Knotlings até nenhuma corda se cruzar, domine as seis novidades, ganhe estrelas sem dicas e mantenha sua sequência.',
        'intro': "Knotlings é um quebra-cabeça tranquilo de desembaraçar. Pequenos personagens redondos estão amarrados por cordas, e sua tarefa é movê-los até que nenhuma corda cruze outra. "
                 "Este guia explica a regra básica, como mover as peças, as seis novidades que aparecem nos mundos seguintes, dicas e estrelas, o Nó do dia e os amigos que você conhece pelo caminho.",
        'sections': [{'h': 'O objetivo: nenhuma corda cruzada',
                      'p': ["Cada fase começa como um emaranhado. Algumas cordas se cruzam, e cada cruzamento ganha uma pequena faísca vermelha. O número ao lado da faísca, no alto da tela, mostra quantos problemas ainda faltam. "
                            "Arraste os Knotlings pelo tabuleiro para separar as cordas. Quando o contador chega a zero, as cordas ficam verdes, os Knotlings pulam de alegria e a fase está resolvida.",
                            "Uma corda que cruza outra é desenhada vermelha e mais grossa, e uma corda livre é fina e verde, então dá para ler o tabuleiro mesmo sem distinguir as cores. "
                            "As carinhas também ajudam: um Knotling fica preocupado enquanto uma das suas cordas está vermelha e sorri quando todas ficam livres.",
                            "Não há tempo limite, nem limite de movimentos, nem como perder. Você pode pensar o quanto quiser em cada fase."]},
                     {'h': 'Como mover os Knotlings',
                      'p': ["Toque em um Knotling e arraste. Enquanto você segura, ele flutua um pouco acima do dedo, então o dedo nunca esconde o Knotling nem as cordas em volta. "
                            "Ao soltar, ele fica onde você deixou. Se o lugar estiver perto demais de outro Knotling ou bem em cima de uma corda, ele desliza para o espaço livre mais próximo. "
                            "Os Knotlings que você não tocou nunca se mexem sozinhos.",
                            "A fase só é conferida depois que você solta. Se o contador marcar zero por um instante enquanto você arrasta, nada acontece até você deixar o Knotling num lugar que mantenha o zero.",
                            "Embaixo do tabuleiro há três itens. Desfazer, à esquerda, volta seu último movimento. O número do meio conta seus movimentos. Recomeçar, à direita, devolve todos os Knotlings ao lugar inicial. "
                            "Desfazer e Recomeçar não custam nada, então pode testar à vontade."]},
                     {'h': 'Dicas para desembaraçar mais rápido',
                      'ul': ["Comece pelo Knotling que tem mais cordas. Mover um bem conectado costuma apagar várias faíscas de uma vez.",
                             "Monte primeiro um anel externo. Knotlings com só duas cordas normalmente ficam na borda da figura, e o resto cabe dentro.",
                             "Use o tabuleiro inteiro. Levar um Knotling para um canto vazio ajuda a ver quais cordas realmente se cruzam.",
                             "Olhe o contador enquanto arrasta. Ele muda na hora, então dá para achar um bom lugar antes de soltar.",
                             "Se o tabuleiro ficar muito bagunçado, Recomeçar costuma ser mais rápido do que desfazer dez movimentos."],
                      'p2': ["Todas as fases foram conferidas e têm solução, e a maioria tem mais de uma. Qualquer arrumação com zero problemas vale."]},
                     {'h': 'Os mundos e as seis novidades',
                      'p': ["Knotlings tem 300 fases em 20 mundos de 15 fases cada, de Campina e Cais até Vulcão, Castelo do Céu e Observatório. Ao terminar um mundo, o próximo se abre. "
                            "O número de Knotlings cresce aos poucos, e as fases 5 e 10 de cada mundo são um pouco mais leves antes da grande final na fase 15.",
                            "A cada três mundos chega uma novidade. As duas primeiras fases dela ensinam com uma mãozinha animada, sem texto:"],
                      'ul': ["Âncoras (Cais): um Knotling com selo de âncora não se move. Posicione os outros em volta dele.",
                             "Gêmeos (Pomar): dois Knotlings unidos por um palito curto. Mova um e o outro vem junto. O palito conta como corda, então também não pode cruzar nada.",
                             "Pedras (Cânion): nenhuma corda pode passar sobre uma pedra, e os Knotlings não podem ficar em cima delas.",
                             "Cordas curtas (Farol): a corda listrada só estica um pouco. Se você afastar demais as pontas, ela fica vermelha.",
                             "Trilhos (Pátio Ferroviário): um Knotling no trilho só desliza ao longo dele.",
                             "Knotlings gordinhos (Aquário): são maiores e precisam de mais espaço."],
                      'p2': ["O contador conta todos os problemas, não só os cruzamentos. Uma corda sobre uma pedra ou uma corda curta esticada demais também deixam o número acima de zero. "
                             "Nos mundos seguintes as novidades antigas voltam e se misturam, principalmente a cada três fases e na final."]},
                     {'h': 'Dicas e estrelas',
                      'p': ["A lâmpada no canto de cima dá uma dica. Ela olha o seu próprio tabuleiro, não uma resposta guardada, e mostra um bom próximo movimento: o Knotling a mover brilha e um caminho dourado leva até uma cópia transparente dele no lugar certo. "
                            "Ela mantém a sua arrumação sempre que possível, então é raro perder o que você já conseguiu.",
                            "Cada fase começa com três dicas grátis. Quando acabam, a lâmpada mostra um símbolo de play e um vídeo curto dá mais uma. Se não houver vídeo, o jogo avisa e você pode tentar de novo daqui a pouco.",
                            "As estrelas dependem só das dicas. Sem dicas você ganha três estrelas, com uma dica duas e com mais dicas uma. Movimentos e tempo não contam, e Desfazer e Recomeçar nunca tiram estrelas. "
                            "Nas fases de ensino a primeira dica é grátis e não reduz as estrelas. O cartão de resultado também mostra seus movimentos e diz Novo recorde! quando você supera sua própria marca naquela fase."]},
                     {'h': 'O Nó do dia e sua sequência',
                      'p': ["Depois da fase 5 da Campina, o Nó do dia abre pelo botão de calendário no mapa. Todo dia chega um nó novo, o mesmo para todos, e ele fica mais difícil perto de domingo. "
                            "Uma fileira de sete pontos mostra a semana, cada dia resolvido ganha uma pequena chama e a tela mostra sua sequência atual em dias.",
                            "Resolva o Nó do dia todos os dias para aumentar sua sequência. Se faltar um dia, ela recomeça. Depois de resolver o de hoje, a tela mostra quanto falta para o próximo."]},
                     {'h': 'Os amigos e o seu líder',
                      'p': ["São 60 amigos para conhecer, três em cada mundo. Na Campina o primeiro chega na fase 1; nos outros mundos, na fase 7. O segundo vem com a final do mundo na fase 15, "
                            "e o terceiro quando você junta as 45 estrelas daquele mundo. Cada amigo tem um nome, um visual e uma frase que mostra o seu jeito.",
                            "Abra Amigos pelo mapa para ver sua coleção. Os que você ainda não conheceu aparecem como silhuetas, com uma notinha que diz onde encontrá-los. "
                            "Toque em um amigo e escolha Tornar líder. O seu líder fica ao lado da próxima fase no mapa e espia por cima do tabuleiro enquanto você joga: leva um susto quando você pega um Knotling, pula quando o contador cai e cochila se você demorar muito. "
                            "Os amigos são só diversão e não deixam as fases mais fáceis."]},
                     {'h': 'Play Games, ajustes e anúncios',
                      'p': ["No Android, ao entrar no Google Play Games você ganha duas classificações (maior sequência e fases resolvidas sem dicas), onze conquistas e um salvamento na nuvem que leva seu progresso para um celular novo. "
                            "Entrar é opcional, e o jogo funciona totalmente offline e sem conta.",
                            "Em Ajustes há som, vibração e idioma (inglês, turco, espanhol e português), além de uma página Como jogar com pequenos exemplos animados. "
                            "Knotlings é grátis com anúncios; uma compra opcional, Remover anúncios, desliga os anúncios, e Restaurar compra recupera a compra num celular novo. Os vídeos com recompensa são sempre opcionais e só dão uma dica extra."]}],
        'faq': [['Qual é o objetivo em Knotlings?', 'Arrastar os Knotlings até que nenhuma corda cruze outra. Cada cruzamento tem uma faísca; quando o contador no alto chega a zero, as cordas ficam verdes e a fase está resolvida.'],
                ['Posso perder uma fase?', 'Não. Não há tempo limite, nem limite de movimentos, nem fim de jogo. Desfazer e Recomeçar são grátis e não tiram estrelas.'],
                ['Como ganho estrelas?', 'Só as dicas contam: sem dicas três estrelas, com uma dica duas e com mais dicas uma. Os movimentos são só um recorde pessoal.'],
                ['Por que o contador não zera se nenhuma corda se cruza?', 'O contador conta todos os problemas. Uma corda passando sobre uma pedra ou uma corda curta listrada esticada demais também contam.'],
                ['Quando o Nó do dia abre?', 'Quando você termina a fase 5 do primeiro mundo, a Campina. Resolva todos os dias para aumentar sua sequência; ele fica mais difícil perto de domingo.']]},
}
