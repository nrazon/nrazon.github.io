# Rehber: Holelings (mini golf), "nasil oynanir". Dayanak: Holelings/shared golf/GolfSim.kt (atis, su cezasi, delik yakalama hizi,
# isinlayici, zeminler), golf/HoleDef.kt (engel turleri), ui/Core.kt (yildiz kurali, parkur kilidi, ipucu hakki, gunluk delik),
# ui/Daily.kt (seri odulleri, zorluk etiketi), ui/Skins.kt (8 karakter), i18n/Dict.kt (sonuc sozcukleri, dunya adlari), market_assets/listing.md.
GUIDE = {'id': 'holelings-how-to-play',
 'app': 'holelings',
 'date': '2026-12-07',
 'en': {'slug': 'how-to-play-holelings-mini-golf-tips',
        'title': 'How to Play Holelings: Mini Golf Tips and Stars',
        'desc': 'Learn how to play Holelings mini golf: pull back to aim, control power, use sand, ice and teleporters, earn 3 stars with par and finish the Daily Hole.',
        'intro': 'Holelings is a top-down mini golf game with 14 courses and 126 holes. You pull back, let go and try to sink the ball in as few shots as you can. The idea is simple, '
                 'but each course adds new ground and new obstacles. This guide covers the controls, the star rule, the surfaces and gadgets, hints and the Daily Hole.',
        'sections': [{'h': 'The basics: pull back, aim, let go',
                      'p': ['Put your finger on the screen and drag back, away from the ball, like pulling a slingshot. A dotted line shows the direction the ball will take, which is the opposite '
                            'of where you pull. When the line points where you want, lift your finger and the ball rolls. Each shot counts as one stroke.',
                            'The length of your pull is the power. A short pull sends the ball gently, and a long pull sends it at full speed. Most holes need a mix: a strong shot to cross a long '
                            'straight, and a soft tap when the cup is close. You can only shoot when the ball has stopped, so there is no way to rush a shot.',
                            'There is no timer and there are no lives. If a shot goes wrong, simply take the next one, or restart the hole from the pause card. The game also pauses by itself '
                            'when you press the back button or leave the app, so a phone call never ruins a good round.']},
                     {'h': 'How the ball falls into the hole',
                      'p': ['The ball does not drop in every time it touches the cup. It has to be slow enough. The nearer to the middle of the hole it passes, the more speed it can still have, '
                            'but a fast ball that crosses the edge will roll right over the top and keep going.',
                            'This is the most common reason for a missed hole in one. When the cup is close or behind a short slope, use a soft shot. When a wall stands right behind the cup, you can '
                            'use that wall as a backstop: the ball bounces off it and comes back slowly toward the hole.']},
                     {'h': 'Stars and par',
                      'p': ['Every hole gives one, two or three stars, and the rule is simple. Finish in par or better and you earn three stars. One stroke over par earns two stars. Anything '
                            'more earns one star. The pause card shows the rule while you play, and your best result for each hole is saved.',
                            'Par is not a guess. Every hole is solved by a computer player before it goes into the game, so the par is the best number of shots that is actually possible. That '
                            'means par is always fair. Only the very first course has holes where a hole in one is par, and later courses ask for two, three or more shots.',
                            'The result card names your score: Hole in one, Eagle, Birdie, Par, Bogey or Double bogey, and it tells you when you set a new best. You can replay any hole as '
                            'often as you like, so a missed star is only a short retry away.']},
                     {'h': 'Surfaces: sand, ice, honey and sticky ground',
                      'p': ['Different ground changes how the ball rolls. Sand slows the ball quickly, so you need a stronger shot to cross it. Ice has very little grip, so the ball keeps '
                            'sliding for a long time and bounces off walls many times. Honey and sticky ground slow the ball a lot more, and a gentle shot may stop right inside it.',
                            'Conveyor belts push the ball in one direction while it is on them. Use them as a help when they point toward the cup, and aim a little against them when they push '
                            'you away. Look at the arrows before you shoot.']},
                     {'h': 'Obstacles and gadgets',
                      'p': ['Water is the one hazard that costs you. If the ball lands in water or lava, it goes back to the spot of your last shot and you add one stroke. Plan to stay '
                            'away from it, or use a softer shot to stop before the edge.',
                            'Moving parts add timing. Spinning bars sweep across the field, sliding bars move back and forth, and timed doors open and close in a steady rhythm. Time keeps '
                            'running while the ball is standing still, so you can watch the pattern for as long as you want and shoot at the right moment.',
                            'Bouncy bumpers do not just bounce the ball, they add energy to it, so the ball leaves faster than it came. Gravity wells pull the ball in, and push wells '
                            'throw it away. Teleporters work in both directions: roll into one end and you come out of the other, with a short pause before they work again.']},
                     {'h': 'Using hints',
                      'p': ['The light bulb button in the top left corner gives you a hint, and the small badge shows how many you have. You start with three, and you receive one more every '
                            'time you finish all nine holes of a course. The game plays the best shot for you and draws a dotted gold arrow, so you can see where to pull.',
                            'A hint counts as one stroke, so using it on a hole you want three stars on may cost a star. If the helper cannot find a shot, the hint is given back. When you '
                            'run out, you can watch a short ad to get another one. That ad is always optional.']},
                     {'h': 'Courses and unlocking',
                      'p': ['The first course is open from the start. The next course opens when you have played all nine holes of the one before it, and you do not need three stars for that. '
                            'The 14 courses are Pirate Cove, Coral Reef, Candy Land, Honey Hive, Dino Valley, Cappadocia, Pyramid Sands, Volcano, Dragon Peak, Witch Woods, Christmas Village, '
                            'Frozen Pole, Moon Base and Deep Space.',
                            'Each course has its own look and its own special obstacle. Later holes are harder than earlier ones, and holes late in the later courses need real planning.']},
                     {'h': 'The Daily Hole',
                      'p': ['Once a day, everyone gets the same hole. It is a separate hole, not one from the normal courses, and it shows a difficulty of Easy, Medium or Hard. The screen also '
                            'shows your last seven days and your best result for today. Fewer strokes are better, and your score goes to its own leaderboard.',
                            'Finishing the Daily Hole adds one to your streak. If you skip a whole day, the streak starts again from one. Streaks earn extra hints: three days in a row gives two, seven days '
                            'gives three, and fourteen days gives five. After that, every thirty days adds ten more. Hints are free in the Daily Hole, but they still count as strokes.']},
                     {'h': 'Characters, progress and settings',
                      'p': ['You can pick one of eight ball characters: Pip, Mochi, Bun, Salty, Frosty, Zorp, Buzz and Rex. Their eyes follow where you aim and they blink. It is only a '
                            'look, so every character plays the same.',
                            'You can sign in with Google Play Games for leaderboards, achievements and a cloud save that follows you to a new phone. The game works offline without any account. In Settings '
                            'you can switch sound and vibration, change the language between English, Turkish, Spanish and Portuguese, restore a purchase or reset your progress. Resetting deletes all '
                            'stars and scores, so use it carefully.']}],
        'faq': [['How do I aim in Holelings?', 'Drag back from the ball. The dotted line shows where it will go, which is the opposite of your pull, and the length of the pull sets the power.'],
                ['How do I get three stars on a hole?', 'Finish in par or better. Par is the best number of shots that is possible, because a computer player solves every hole first.'],
                ['What happens when the ball lands in water?', 'It returns to the spot of your last shot and you add one stroke.'],
                ['Why does the ball roll over the hole?', 'It was too fast. The ball only drops in when it is slow enough, so use a softer shot or let a wall slow it down.'],
                ['Can I play Holelings without internet?', 'Yes. All 126 holes and the Daily Hole work offline. Leaderboards and cloud save need Google Play Games.']]},
 'tr': {'slug': 'holelings-nasil-oynanir-mini-golf-ipuclari',
        'title': 'Holelings Nasıl Oynanır: Mini Golf İpuçları ve Yıldızlar',
        'desc': 'Holelings mini golf nasıl oynanır: geriye çekerek nişan al, gücü ayarla, kum, buz ve ışınlayıcıları kullan, parla 3 yıldız kazan ve Günlük Deliği bitir.',
        'intro': 'Holelings, 14 parkur ve 126 delikten oluşan, yukarıdan görünümlü bir mini golf oyunudur. Topu geriye çekip bırakırsın ve en az vuruşla deliğe sokmaya çalışırsın. '
                 'Fikir basit, ama her parkur yeni zemin ve yeni engeller getirir. Bu rehberde kontroller, yıldız kuralı, zeminler ve engeller, ipuçları ve Günlük Delik var.',
        'sections': [{'h': 'Temel: geri çek, nişan al, bırak',
                      'p': ['Parmağını ekrana koy ve topun tersi yönüne doğru geri çek, tıpkı sapan gerer gibi. Noktalı bir çizgi topun gideceği yönü gösterir; bu yön, çektiğin yönün tam '
                            'tersidir. Çizgi istediğin yeri gösterince parmağını kaldır, top yuvarlanır. Her vuruş bir vuruş sayılır.',
                            'Çekişinin uzunluğu güçtür. Kısa çekiş topu yavaşça, uzun çekiş tam hızla gönderir. Çoğu delik ikisinin karışımını ister: uzun bir düzlüğü geçmek için güçlü bir vuruş, '
                            'delik yakınken hafif bir dokunuş. Top durmadan vuruş yapamazsın, yani acele etmenin yolu yok.',
                            'Süre sınırı ve can yok. Vuruş kötü giderse sıradaki vuruşu yap ya da duraklatma kartından deliği baştan başlat. Geri tuşuna basınca ya da uygulamadan çıkınca oyun kendiliğinden '
                            'durur, yani telefon çalması güzel bir turu bozmaz.']},
                     {'h': 'Top deliğe nasıl düşer',
                      'p': ['Top deliğe her değdiğinde düşmez. Yeterince yavaş olması gerekir. Deliğin ortasına ne kadar yakından geçerse o kadar hızlı olsa bile düşebilir, ama kenardan geçen '
                            'hızlı bir top deliğin üstünden yuvarlanıp devam eder.',
                            'Kaçan tek vuruşların en sık nedeni budur. Delik yakınsa ya da kısa bir yokuşun ardındaysa hafif vur. Deliğin hemen arkasında bir duvar varsa o duvarı fren gibi kullanabilirsin: '
                            'top duvardan seker ve yavaşça deliğe geri döner.']},
                     {'h': 'Yıldızlar ve par',
                      'p': ['Her delik bir, iki ya da üç yıldız verir, kural basittir. Par ya da daha azıyla bitirirsen üç yıldız alırsın. Parın bir fazlası iki yıldız getirir. Daha fazlası bir yıldız '
                            'verir. Duraklatma kartı oynarken kuralı gösterir ve her deliğin en iyi sonucu kaydedilir.',
                            'Par tahmin değildir. Her delik oyuna girmeden önce bir bilgisayar oyuncusu tarafından çözülür; yani par, gerçekten mümkün olan en az vuruş sayısıdır. Bu yüzden par her zaman '
                            'adildir. Tek vuruşun par olduğu delikler yalnız ilk parkurdadır, sonraki parkurlar iki, üç ya da daha fazla vuruş ister.',
                            'Sonuç kartı skoruna ad verir: Tek vuruşta, Muhteşem, Çok iyi, Par, Fena değil ya da Biraz fazla, ve yeni bir rekor kırdığında söyler. Her deliği istediğin kadar tekrar '
                            'oynayabilirsin, yani kaçırdığın yıldız kısa bir denemeyle geri gelir.']},
                     {'h': 'Zeminler: kum, buz, bal ve yapışkan zemin',
                      'p': ['Farklı zeminler topun yuvarlanışını değiştirir. Kum topu hızla yavaşlatır, yani üstünden geçmek için daha güçlü vurmalısın. Buzun tutuşu çok azdır; top uzun süre kayar ve '
                            'duvardan defalarca seker. Bal ve yapışkan zemin topu çok daha fazla yavaşlatır, hafif bir vuruş tam içinde durabilir.',
                            'Bantlar üstündeki topu tek yöne iter. Deliğe doğru bakıyorlarsa yardım olarak kullan, seni uzağa itiyorlarsa biraz karşı yöne nişan al. Vurmadan önce oklara bak.']},
                     {'h': 'Engeller ve düzenekler',
                      'p': ['Su, sana bedel ödeten tek tehlikedir. Top suya ya da lava düşerse son vuruşunu yaptığın yere döner ve bir vuruş eklenir. Ya uzak dur ya da kenardan önce durması için '
                            'daha hafif vur.',
                            'Hareketli parçalar zamanlama ister. Dönen çubuklar sahayı süpürür, kayan çubuklar gidip gelir, zamanlı kapılar düzenli bir ritimle açılıp kapanır. Top dururken de zaman akar; '
                            'yani deseni istediğin kadar izleyip doğru anda vurabilirsin.',
                            'Zıplatıcılar topu yalnız sektirmez, ona enerji de katar; top geldiğinden hızlı çıkar. Çekim alanları topu içine çeker, itme alanları uzağa fırlatır. Işınlayıcılar iki yönlüdür: bir '
                            'ucuna gir, öbüründen çık; ardından tekrar çalışmadan önce kısa bir bekleme olur.']},
                     {'h': 'İpuçlarını kullanmak',
                      'p': ['Sol üstteki ampul düğmesi sana ipucu verir, küçük rozet kaç hakkın olduğunu gösterir. Üçle başlarsın ve bir parkurun dokuz deliğini de bitirdiğinde bir tane daha kazanırsın. '
                            'Oyun en iyi vuruşu senin için yapar ve noktalı altın bir ok çizer; nereye çekeceğini görürsün.',
                            'İpucu bir vuruş sayılır; yani üç yıldız istediğin bir delikte kullanırsan bir yıldıza mal olabilir. Yardımcı bir vuruş bulamazsa hakkın geri verilir. Hakkın bitince '
                            'kısa bir reklam izleyip bir tane daha alabilirsin. Bu reklam her zaman isteğe bağlıdır.']},
                     {'h': 'Parkurlar ve kilit açma',
                      'p': ['İlk parkur baştan açıktır. Sonraki parkur, önceki parkurun dokuz deliğini de oynadığında açılır; bunun için üç yıldız gerekmez. 14 parkur şunlardır: Korsan Koyu, Mercan '
                            'Resifi, Şeker Diyarı, Bal Kovanı, Dinozor Vadisi, Kapadokya, Piramit Kumları, Yanardağ, Ejderha Zirvesi, Cadı Ormanı, Noel Köyü, Buzul Kutup, Ay Üssü ve Derin Uzay.',
                            'Her parkurun kendi görünümü ve kendi özel engeli vardır. Sonraki delikler öncekilerden zordur, geç parkurların son delikleri gerçek bir plan ister.']},
                     {'h': 'Günlük Delik',
                      'p': ['Günde bir kez herkes aynı deliği alır. Normal parkurlardan biri değil, ayrı bir delik olur ve Kolay, Orta ya da Zor diye gösterilir. Ekranda son yedi günün ve bugünkü en iyi '
                            'sonucun da var. Az vuruş daha iyidir ve skorun kendi liderlik tablosuna gider.',
                            'Günlük Deliği bitirmek serini bir artırır. Bütün bir günü atlarsan seri yeniden bire döner. Seriler ek ipucu kazandırır: üst üste üç gün iki, yedi gün üç, on dört gün beş ipucu verir. '
                            'Ardından her otuz günde on ipucu daha gelir. Günlük Delikte ipuçları bedavadır ama yine de vuruş sayılır.']},
                     {'h': 'Karakterler, ilerleme ve ayarlar',
                      'p': ['Sekiz top karakterinden birini seçebilirsin: Pip, Mochi, Bun, Salty, Frosty, Zorp, Buzz ve Rex. Gözleri nişan aldığın yeri izler ve kırpışır. Yalnızca görünüştür; '
                            'bütün karakterler aynı oynar.',
                            'Liderlik tabloları, başarımlar ve yeni telefona taşınan bulut kaydı için Google Play Oyunlar ile giriş yapabilirsin. Oyun hesap olmadan çevrimdışı çalışır. Ayarlarda sesi ve titreşimi '
                            'açıp kapatabilir, dili İngilizce, Türkçe, İspanyolca ve Portekizce arasında değiştirebilir, satın almayı geri yükleyebilir ya da ilerlemeni sıfırlayabilirsin. Sıfırlama tüm yıldızları '
                            've skorları siler, dikkatli kullan.']}],
        'faq': [['Holelings\'te nasıl nişan alırım?', 'Topun tersi yönüne geri çekersin. Noktalı çizgi gideceği yönü gösterir, çekişinin uzunluğu gücü belirler.'],
                ['Bir delikte üç yıldızı nasıl alırım?', 'Par ya da daha azıyla bitirirsin. Par, mümkün olan en az vuruş sayısıdır, çünkü her deliği önce bir bilgisayar oyuncusu çözer.'],
                ['Top suya düşerse ne olur?', 'Son vuruşunu yaptığın yere döner ve bir vuruş eklenir.'],
                ['Top neden deliğin üstünden geçiyor?', 'Çok hızlıydı. Top ancak yeterince yavaşken düşer; daha hafif vur ya da hızını bir duvara kestir.'],
                ['Holelings\'i internetsiz oynayabilir miyim?', 'Evet. 126 deliğin hepsi ve Günlük Delik çevrimdışı çalışır. Liderlik tabloları ve bulut kaydı Google Play Oyunlar ister.']]},
 'es': {'slug': 'como-jugar-holelings-minigolf-consejos',
        'title': 'Cómo jugar a Holelings: consejos de minigolf y estrellas',
        'desc': 'Aprende a jugar a Holelings, un minigolf: tira hacia atrás para apuntar, ajusta la fuerza, usa arena, hielo y teletransportadores y gana 3 estrellas.',
        'intro': 'Holelings es un minigolf con vista desde arriba, con 14 campos y 126 hoyos. Tiras hacia atrás, sueltas y tratas de meter la bola con los menos golpes posibles. La idea es '
                 'sencilla, pero cada campo trae terreno y obstáculos nuevos. Esta guía explica los controles, la regla de las estrellas, los terrenos y los aparatos, las pistas y el Hoyo del día.',
        'sections': [{'h': 'Lo básico: tira hacia atrás, apunta, suelta',
                      'p': ['Pon el dedo en la pantalla y arrastra hacia atrás, lejos de la bola, como si estiraras un tirachinas. Una línea de puntos muestra la dirección que tomará la bola, que es '
                            'la contraria a la de tu tirón. Cuando la línea apunte adonde quieres, levanta el dedo y la bola rueda. Cada tiro cuenta como un golpe.',
                            'La longitud del tirón es la fuerza. Un tirón corto manda la bola despacio y uno largo la manda a toda velocidad. La mayoría de los hoyos piden una mezcla: un golpe fuerte para '
                            'cruzar una recta larga y un toque suave cuando el hoyo está cerca. Solo puedes golpear cuando la bola se ha detenido, así que no hay forma de apresurarse.',
                            'No hay temporizador ni vidas. Si un golpe sale mal, haz el siguiente o reinicia el hoyo desde la tarjeta de pausa. El juego también se pausa solo cuando pulsas el botón de '
                            'atrás o sales de la aplicación, así que una llamada no estropea una buena ronda.']},
                     {'h': 'Cómo cae la bola en el hoyo',
                      'p': ['La bola no cae cada vez que toca el hoyo. Tiene que ir lo bastante despacio. Cuanto más cerca del centro pase, más velocidad puede llevar aún, pero una bola rápida que '
                            'cruza el borde rueda por encima y sigue de largo.',
                            'Es la razón más común de un hoyo en uno fallado. Cuando el hoyo está cerca o tras una pendiente corta, golpea suave. Si hay una pared justo detrás del hoyo, úsala como tope: la '
                            'bola rebota en ella y vuelve despacio hacia el hoyo.']},
                     {'h': 'Estrellas y par',
                      'p': ['Cada hoyo da una, dos o tres estrellas, y la regla es simple. Si terminas con el par o mejor, ganas tres estrellas. Un golpe por encima del par da dos estrellas. Más que eso '
                            'da una estrella. La tarjeta de pausa muestra la regla mientras juegas, y se guarda tu mejor resultado en cada hoyo.',
                            'El par no es una suposición. Antes de entrar en el juego, un jugador por ordenador resuelve cada hoyo, así que el par es el menor número de golpes que de verdad es posible. '
                            'Por eso el par siempre es justo. Solo el primer campo tiene hoyos donde el hoyo en uno es el par; los campos siguientes piden dos, tres o más golpes.',
                            'La tarjeta de resultado le pone nombre a tu marca: Hoyo en uno, Espectacular, Muy bien, Par, Nada mal o Casi, y te avisa cuando logras un nuevo récord. Puedes repetir cualquier '
                            'hoyo todas las veces que quieras, así que una estrella perdida está a un reintento de distancia.']},
                     {'h': 'Terrenos: arena, hielo, miel y suelo pegajoso',
                      'p': ['Cada terreno cambia cómo rueda la bola. La arena la frena rápido, así que necesitas más fuerza para cruzarla. El hielo casi no agarra: la bola se desliza mucho tiempo y '
                            'rebota muchas veces en las paredes. La miel y el suelo pegajoso la frenan todavía más, y un golpe suave puede dejarla parada dentro.',
                            'Las cintas empujan la bola en una dirección mientras está sobre ellas. Aprovéchalas cuando apunten hacia el hoyo y apunta un poco en contra cuando te alejen. Mira las flechas antes '
                            'de golpear.']},
                     {'h': 'Obstáculos y aparatos',
                      'p': ['El agua es el único peligro que cuesta algo. Si la bola cae en agua o lava, vuelve al lugar de tu último golpe y se suma un golpe. Mantente lejos o golpea más suave para '
                            'detenerte antes del borde.',
                            'Las piezas móviles añaden sincronía. Las barras giratorias barren el campo, las barras deslizantes van y vienen, y las puertas con temporizador se abren y se cierran a un ritmo '
                            'constante. El tiempo sigue corriendo con la bola quieta, así que puedes mirar el patrón todo lo que quieras y golpear en el momento justo.',
                            'Los rebotadores no solo hacen rebotar la bola, también le dan energía, y sale más rápida de lo que llegó. Los pozos de gravedad atraen la bola y los pozos de empuje la '
                            'lanzan lejos. Los teletransportadores funcionan en los dos sentidos: entras por un extremo y sales por el otro, con una breve pausa antes de que vuelvan a funcionar.']},
                     {'h': 'Cómo usar las pistas',
                      'p': ['El botón de la bombilla, arriba a la izquierda, te da una pista, y la insignia pequeña muestra cuántas tienes. Empiezas con tres y recibes una más cada vez que terminas los nueve '
                            'hoyos de un campo. El juego hace el mejor golpe por ti y dibuja una flecha dorada de puntos, para que veas hacia dónde tirar.',
                            'Una pista cuenta como un golpe, así que usarla en un hoyo donde quieres tres estrellas puede costarte una. Si el ayudante no encuentra un golpe, se te devuelve la pista. Cuando se '
                            'te acaban, puedes ver un anuncio corto para conseguir otra. Ese anuncio siempre es opcional.']},
                     {'h': 'Campos y cómo se desbloquean',
                      'p': ['El primer campo está abierto desde el principio. El siguiente se abre cuando has jugado los nueve hoyos del anterior, y para eso no necesitas tres estrellas. Los 14 campos son '
                            'Cala Pirata, Arrecife de Coral, Tierra de Caramelo, Colmena de Miel, Valle Dino, Capadocia, Arenas de la Pirámide, Volcán, Pico del Dragón, Bosque de las Brujas, Pueblo Navideño, '
                            'Polo Helado, Base Lunar y Espacio Profundo.',
                            'Cada campo tiene su propio aspecto y su propio obstáculo especial. Los hoyos posteriores son más difíciles que los primeros, y los últimos de los campos avanzados piden planificar de verdad.']},
                     {'h': 'El Hoyo del día',
                      'p': ['Una vez al día, todos reciben el mismo hoyo. Es un hoyo aparte, no uno de los campos normales, y se muestra con dificultad Fácil, Medio o Difícil. La pantalla también muestra tus últimos '
                            'siete días y tu mejor resultado de hoy. Menos golpes es mejor, y tu marca va a su propia clasificación.',
                            'Terminar el Hoyo del día suma uno a tu racha. Si te saltas un día entero, la racha vuelve a uno. Las rachas dan pistas extra: tres días seguidos dan dos, siete días dan tres y catorce días dan cinco. '
                            'Después, cada treinta días se suman diez más. Las pistas son gratis en el Hoyo del día, pero igualmente cuentan como golpes.']},
                     {'h': 'Personajes, progreso y ajustes',
                      'p': ['Puedes elegir uno de ocho personajes para la bola: Pip, Mochi, Bun, Salty, Frosty, Zorp, Buzz y Rex. Sus ojos siguen hacia dónde apuntas y parpadean. Es solo estética, así que todos '
                            'juegan igual.',
                            'Puedes iniciar sesión con Google Play Juegos para las clasificaciones, los logros y un guardado en la nube que te sigue a un teléfono nuevo. El juego funciona sin conexión y sin cuenta. En Ajustes '
                            'puedes activar o desactivar el sonido y la vibración, cambiar el idioma entre inglés, turco, español y portugués, restaurar una compra o reiniciar tu progreso. Reiniciar borra todas las estrellas '
                            'y puntuaciones, así que úsalo con cuidado.']}],
        'faq': [['¿Cómo apunto en Holelings?', 'Arrastra hacia atrás desde la bola. La línea de puntos muestra adónde irá, que es lo contrario de tu tirón, y la longitud del tirón marca la fuerza.'],
                ['¿Cómo consigo tres estrellas en un hoyo?', 'Termina con el par o mejor. El par es el menor número de golpes posible, porque un jugador por ordenador resuelve antes cada hoyo.'],
                ['¿Qué pasa si la bola cae al agua?', 'Vuelve al lugar de tu último golpe y se suma un golpe.'],
                ['¿Por qué la bola pasa por encima del hoyo?', 'Iba demasiado rápido. Solo cae cuando va lo bastante despacio, así que golpea más suave o deja que una pared la frene.'],
                ['¿Puedo jugar a Holelings sin internet?', 'Sí. Los 126 hoyos y el Hoyo del día funcionan sin conexión. Las clasificaciones y el guardado en la nube necesitan Google Play Juegos.']]},
 'pt': {'slug': 'como-jogar-holelings-minigolfe-dicas',
        'title': 'Como jogar Holelings: dicas de minigolfe e estrelas',
        'desc': 'Aprenda a jogar Holelings, um minigolfe: puxe para trás para mirar, ajuste a força, use areia, gelo e teletransportes e ganhe 3 estrelas com o par.',
        'intro': 'Holelings é um minigolfe com vista de cima, com 14 campos e 126 buracos. Você puxa para trás, solta e tenta colocar a bola no buraco com o menor número de tacadas. A ideia é simples, '
                 'mas cada campo traz um terreno e obstáculos novos. Este guia explica os controles, a regra das estrelas, os terrenos e os aparelhos, as dicas e o Buraco do dia.',
        'sections': [{'h': 'O básico: puxe para trás, mire, solte',
                      'p': ['Coloque o dedo na tela e arraste para trás, para longe da bola, como se esticasse um estilingue. Uma linha pontilhada mostra a direção que a bola vai tomar, que é a '
                            'oposta à da sua puxada. Quando a linha apontar para onde você quer, levante o dedo e a bola rola. Cada tentativa conta como uma tacada.',
                            'O comprimento da puxada é a força. Uma puxada curta manda a bola devagar e uma longa manda a bola em velocidade total. A maioria dos buracos pede uma mistura: uma tacada forte para '
                            'atravessar uma reta longa e um toque suave quando o buraco está perto. Você só pode bater quando a bola parou, então não há como se apressar.',
                            'Não há cronômetro nem vidas. Se uma tacada der errado, faça a próxima ou reinicie o buraco pelo cartão de pausa. O jogo também pausa sozinho quando você aperta o botão voltar '
                            'ou sai do aplicativo, então uma ligação não estraga uma boa rodada.']},
                     {'h': 'Como a bola cai no buraco',
                      'p': ['A bola não cai toda vez que encosta no buraco. Ela precisa estar devagar o bastante. Quanto mais perto do centro ela passar, mais velocidade ainda pode ter, mas uma bola '
                            'rápida que cruza a borda rola por cima e segue em frente.',
                            'Esse é o motivo mais comum de um buraco numa tacada que não deu certo. Quando o buraco está perto ou atrás de uma pequena subida, bata suave. Se há uma parede logo atrás do buraco, '
                            'use-a como freio: a bola bate nela e volta devagar para o buraco.']},
                     {'h': 'Estrelas e par',
                      'p': ['Cada buraco dá uma, duas ou três estrelas, e a regra é simples. Termine no par ou melhor e você ganha três estrelas. Uma tacada acima do par dá duas estrelas. Mais que isso dá '
                            'uma estrela. O cartão de pausa mostra a regra enquanto você joga, e o melhor resultado de cada buraco fica salvo.',
                            'O par não é um palpite. Antes de entrar no jogo, um jogador de computador resolve cada buraco, então o par é o menor número de tacadas que realmente é possível. Por isso o par '
                            'é sempre justo. Só o primeiro campo tem buracos em que o buraco numa tacada é o par; os campos seguintes pedem duas, três ou mais tacadas.',
                            'O cartão de resultado dá nome à sua marca: Buraco numa tacada, Espetacular, Muito bem, Par, Nada mal ou Quase, e avisa quando você bate um novo recorde. Você pode repetir qualquer '
                            'buraco quantas vezes quiser, então uma estrela perdida está a uma nova tentativa de distância.']},
                     {'h': 'Terrenos: areia, gelo, mel e chão grudento',
                      'p': ['Cada terreno muda a forma como a bola rola. A areia a freia rápido, então você precisa de mais força para atravessá-la. O gelo quase não tem atrito: a bola desliza por muito '
                            'tempo e bate várias vezes nas paredes. O mel e o chão grudento a freiam ainda mais, e uma tacada suave pode deixá-la parada lá dentro.',
                            'As esteiras empurram a bola em uma direção enquanto ela está sobre elas. Aproveite quando apontarem para o buraco e mire um pouco contra quando elas afastarem a bola. Olhe as setas '
                            'antes de bater.']},
                     {'h': 'Obstáculos e aparelhos',
                      'p': ['A água é o único perigo que custa algo. Se a bola cair na água ou na lava, ela volta ao ponto da sua última tacada e soma-se uma tacada. Fique longe ou bata mais suave para '
                            'parar antes da borda.',
                            'As peças móveis pedem timing. As barras giratórias varrem o campo, as barras deslizantes vão e voltam, e as portas com tempo abrem e fecham em um ritmo constante. O tempo continua '
                            'correndo com a bola parada, então você pode observar o padrão o quanto quiser e bater no momento certo.',
                            'Os rebatedores não só fazem a bola quicar, eles também dão energia a ela, e ela sai mais rápida do que chegou. Os poços de gravidade puxam a bola e os poços de empurrão a jogam '
                            'longe. Os teletransportes funcionam nos dois sentidos: você entra por uma ponta e sai pela outra, com uma pausa curta antes de funcionarem de novo.']},
                     {'h': 'Como usar as dicas',
                      'p': ['O botão da lâmpada, no canto superior esquerdo, dá uma dica, e o selo pequeno mostra quantas você tem. Você começa com três e ganha mais uma sempre que termina os nove buracos de um '
                            'campo. O jogo faz a melhor tacada por você e desenha uma seta dourada pontilhada, para você ver onde puxar.',
                            'Uma dica conta como uma tacada, então usá-la em um buraco em que você quer três estrelas pode custar uma. Se o ajudante não encontrar uma tacada, a dica é devolvida. Quando elas '
                            'acabam, você pode assistir a um anúncio curto para ganhar outra. Esse anúncio é sempre opcional.']},
                     {'h': 'Campos e como desbloquear',
                      'p': ['O primeiro campo está aberto desde o início. O seguinte abre quando você jogou os nove buracos do anterior, e para isso você não precisa de três estrelas. Os 14 campos são '
                            'Enseada Pirata, Recife de Coral, Terra dos Doces, Colmeia de Mel, Vale dos Dinos, Capadócia, Areias da Pirâmide, Vulcão, Pico do Dragão, Floresta das Bruxas, Vila de Natal, '
                            'Polo Gelado, Base Lunar e Espaço Profundo.',
                            'Cada campo tem seu próprio visual e seu próprio obstáculo especial. Os buracos finais são mais difíceis que os primeiros, e os últimos dos campos avançados pedem planejamento de verdade.']},
                     {'h': 'O Buraco do dia',
                      'p': ['Uma vez por dia, todos recebem o mesmo buraco. É um buraco à parte, não um dos campos normais, e aparece com dificuldade Fácil, Médio ou Difícil. A tela também mostra seus últimos '
                            'sete dias e seu melhor resultado de hoje. Menos tacadas é melhor, e sua marca vai para o próprio ranking.',
                            'Terminar o Buraco do dia soma um à sua sequência. Se você pular um dia inteiro, a sequência volta para um. As sequências dão dicas extras: três dias seguidos dão duas, sete dias dão três e catorze dias dão cinco. '
                            'Depois disso, a cada trinta dias somam-se mais dez. As dicas são grátis no Buraco do dia, mas ainda contam como tacadas.']},
                     {'h': 'Personagens, progresso e ajustes',
                      'p': ['Você pode escolher um de oito personagens para a bola: Pip, Mochi, Bun, Salty, Frosty, Zorp, Buzz e Rex. Os olhos deles seguem para onde você mira e piscam. É só visual, então todos '
                            'jogam igual.',
                            'Você pode entrar com o Google Play Jogos para os rankings, as conquistas e um salvamento na nuvem que acompanha você em um celular novo. O jogo funciona offline e sem conta. Em Ajustes você '
                            'pode ligar ou desligar o som e a vibração, trocar o idioma entre inglês, turco, espanhol e português, restaurar uma compra ou reiniciar seu progresso. Reiniciar apaga todas as estrelas e '
                            'pontuações, então use com cuidado.']}],
        'faq': [['Como eu miro em Holelings?', 'Arraste para trás a partir da bola. A linha pontilhada mostra para onde ela vai, que é o oposto da sua puxada, e o comprimento da puxada define a força.'],
                ['Como consigo três estrelas em um buraco?', 'Termine no par ou melhor. O par é o menor número de tacadas possível, porque um jogador de computador resolve antes cada buraco.'],
                ['O que acontece se a bola cair na água?', 'Ela volta ao ponto da sua última tacada e soma-se uma tacada.'],
                ['Por que a bola passa por cima do buraco?', 'Ela estava rápida demais. Só cai quando está devagar o bastante, então bata mais suave ou deixe uma parede freá-la.'],
                ['Posso jogar Holelings sem internet?', 'Sim. Os 126 buracos e o Buraco do dia funcionam offline. Os rankings e o salvamento na nuvem precisam do Google Play Jogos.']]}}
