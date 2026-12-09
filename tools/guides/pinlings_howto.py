# Rehber: Pinlings (bowling), "nasil oynanir". Dayanak: Pinlings/shared ui/PauseHelp.kt (4 sayfa yardim), ui/Throwing.kt (Pull: kaydir, geri cek, efekt),
# bowling/Scoring.kt (10 frame, strike/spare, 10. frame), bowling/Career.kt (3 salon x 3 rakip, yildiz 1/2/3 = kazan, 20, 50 pin fark),
# bowling/Puzzle.kt (par, par+2 atis, 40 paket + gunluk havuz), ui/LaneScreen.kt (gunluk skor = yildiz*1000 + 999 - sn, ipucu, kurulum: Solo/Apprentice/Master/Champion),
# ui/Core.kt (3 bedava ipucu, top acma 6/15 yildiz, seri), ui/Games.kt (7 basarim), i18n/Dict.kt (ekran etiketleri), market_assets/listing.md.
GUIDE = {'id': 'pinlings-how-to-play',
 'app': 'pinlings',
 'date': '2026-12-09',
 'en': {'slug': 'how-to-play-pinlings-bowling-rules-throws-tips',
        'title': 'How to Play Pinlings: Bowling Rules, Throws and Tips',
        'desc': 'Learn how to play Pinlings bowling: slide, pull back and curve your throw, scoring with strikes and spares, Career, Puzzles, the daily puzzle and hints.',
        'intro': "Pinlings is a neon bowling game where the pins are little round characters with faces. You can roll a full ten frames alone, play against a bot, work through a Career of nine rivals, "
                 "or clear tricky pin patterns in Puzzles. You do not need to know bowling already. This guide explains the throw controls, how scoring works, how stars are earned and how hints help.",
        'sections': [{'h': 'Three moves make one throw',
                      'p': ["Every throw in Pinlings is built from three separate moves, and none of them disturbs the others. First, slide the ball: drag your finger sideways on the lane floor and the ball moves "
                            "left or right, so you choose where it starts. Second, pull and release: grab the ball, pull it back toward you like a slingshot and let go. The direction of the pull sets the direction of the throw, "
                            "and the length of the pull sets the power. Third, choose a curve with the three buttons on the right side of the screen.",
                            "The curve buttons make the ball bend left, stay straight or bend right once it gets near the pins. Your choice stays selected until you change it, so you can set it once and keep throwing. "
                            "On the left of the screen a power bar shows how hard the throw will be while you pull."]},
                     {'h': 'Reading the dotted line',
                      'p': ["While you pull, a dotted line shows where the ball will roll. The pull works like a slingshot, so pulling to the left sends the ball to the right, and pulling straight back sends it straight. "
                            "A longer pull is a stronger throw. A very short pull does nothing, and if you change your mind you can slide your finger back to where you started and the throw is cancelled.",
                            "The line is not a rough picture. It is drawn from the same calculation that rolls the ball, so what you see is what you get, curve included. The game also scales your finger movement down on purpose: "
                            "a big sideways pull only turns the ball by a small angle, so tiny corrections are easy and a slightly crooked finger is unlikely to send the ball into the gutter."]},
                     {'h': 'Scoring: strikes, spares and open frames',
                      'p': ["A game has ten frames, and you roll up to two balls in each. Knock down all ten pins with your first ball and it is a strike, shown as X. Knock down the rest with your second ball and it is a spare, "
                            "shown as a slash. If pins are still standing after two balls, the frame is open and you simply score the pins you knocked down. A missed ball shows as a dash.",
                            "Strikes and spares earn bonuses. A strike scores ten plus the pins from your next two balls. A spare scores ten plus the pins from your next ball.",
                            "The tenth frame has a twist. A strike or a spare there gives you extra balls, with the pins set up again, so you can roll up to three balls. A perfect game, twelve strikes in a row, is 300 points, the highest score possible."]},
                     {'h': 'Quick game: solo or against a bot',
                      'p': ["Press PLAY on the home screen and you choose your opponent. Solo means you roll all ten frames on your own and try to beat your best score, which the game saves and shows on the home screen. "
                            "Apprentice, Master and Champion are three levels of bot. You and the bot take turns frame by frame, and the higher total at the end wins. A tie is shown as a draw.",
                            "The game announces special moments too: Strike, Spare, Gutter, and Split when the pins left standing are far apart."]},
                     {'h': 'Career: three salons, nine rivals',
                      'p': ["Career is a ladder of nine matches against named rivals in three salons: Rookie Lanes, Arcade Alley and Grand Finals. Each salon has three rivals, from Pip and Dotty to Maxwell, the grand champion, "
                            "and each has a bot level and a short personality note. Every match is a full ten-frame game against that rival.",
                            "Stars depend on how clearly you win, not on a fixed score. A win gives one star. Win by 20 pins or more for two stars, and by 50 pins or more for three. A loss or a draw gives no star, so you simply try again. "
                            "You can replay any match to improve its stars; only a better result is kept.",
                            "Unlocking goes in order. A rival opens after you beat the previous one, and the next salon opens when you have beaten all three rivals of the one before. With all nine matches at three stars you reach 27 stars."]},
                     {'h': 'Puzzles: clear the pins in few throws',
                      'p': ["Puzzles start with a pattern of pins already standing, and you have a few throws to knock them all down. The counter named Throws left shows how many remain. Every puzzle has a par, which is the number of throws "
                            "the best solution needs. You may use the par number of throws and, at most, two more.",
                            "Stars work like this: clear the pins in par throws or fewer for three stars, in one more for two stars, and in two more for one star. If the throws run out you see Not this time and can try again. "
                            "The pack has 40 puzzles. Each one opens after you solve the one before it, and the same puzzle can always be replayed for a better star count.",
                            "There are no hints in Puzzles. A hint would hand you the answer and make the stars meaningless, so you work it out yourself."]},
                     {'h': 'The daily puzzle and your streak',
                      'p': ["Besides the pack there is a daily puzzle. A new one comes every day and it is the same for everyone, picked from a pool of 70 puzzles. Solving it adds a day to your streak, and the streak counter on the Puzzles screen "
                            "shows how many days in a row you have solved. Miss a day and the streak starts again.",
                            "Your daily score is the number of stars times one thousand, plus a speed bonus that shrinks with every second you take. So stars come first and speed only breaks ties. The game keeps your best score of the day, "
                            "and on Android the Daily leaderboard and the Best streaks board can show how you compare with other players."]},
                     {'h': 'Hints: the best line, shown on screen',
                      'p': ["The lightbulb button next to the curve buttons gives a hint in the quick game and in Career. The game works out the best throw for the pins that are standing, moves your ball into position, "
                            "picks the curve button and draws a gold line, with a gold mark on the power bar. You still make the throw yourself: pull until your own line covers the gold line.",
                            "You start with three free hints, and the number is shown on the bulb. After those are used, a hint asks you to watch a short ad first. If no ad is available the game says so and you can try again later. "
                            "The free hints belong to your device and are not given back when you reset progress."]},
                     {'h': 'Balls, achievements and leaderboards',
                      'p': ["Stars from Career and Puzzles are added together. Cyan and pink balls are free from the start, the purple ball opens at 6 stars and the red ball at 15. Locked balls on the home screen show a lock, "
                            "and tapping one tells you how many stars it needs.",
                            "There are seven achievements: 10 stars, finishing Career, three stars in every Career match, solving 10 puzzles, solving the whole pack, and daily streaks of 7 and 30 days. "
                            "With Google Play Games on Android you also get leaderboards for your best solo score, the daily puzzle and your longest streak, and a cloud save that carries your progress to a new phone. Signing in is optional."]},
                     {'h': 'Tips from how the game works',
                      'ul': ["Set your position first, then pull. Sliding and pulling are separate, so a clean setup makes the dotted line easier to read.",
                             "Trust the dotted line. It uses the same calculation as the real throw, so if the line misses a pin, the ball will too.",
                             "Remember when the curve works. It bends the ball only in the last part of the lane, so the ball travels straight at first. A line that already runs close to the edge can drift toward the gutter once you add a curve.",
                             "Keep pulls gentle sideways. Because your finger angle is scaled down, a small pull is enough to aim, and a very long one only adds power.",
                             "Use free hints on awkward leaves such as splits, and keep a few for later matches."],
                      'p2': ["The game works offline, there is no betting, no chips and no real money, and it is free with ads. One optional purchase in Settings, Remove ads, takes the ads away, and Restore purchase brings it back on a new phone. "
                             "You can open the four-page tutorial again at any time from the pause menu with How to play."]}],
        'faq': [['How do you throw the ball in Pinlings?', 'Slide the ball sideways on the lane, grab it, pull it back like a slingshot and let go. The pull direction sets the aim, the pull length sets the power, and the buttons on the right add a curve.'],
                ['How is a strike scored?', 'A strike is all ten pins with the first ball. It scores ten plus the pins from your next two balls. A spare scores ten plus your next ball, and a perfect game is 300.'],
                ['How do I get three stars in a Career match?', 'Win by 50 pins or more. A win by 20 pins or more gives two stars and any win gives one. A loss or a draw gives none.'],
                ['Are there hints in Pinlings?', 'Yes, in the quick game and in Career. You start with three free hints, then you watch a short ad for each one. Puzzles have no hints.'],
                ['Can I play Pinlings offline?', 'Yes. All modes work offline. Leaderboards and cloud save need Google Play Games.']]},
 'tr': {'slug': 'pinlings-nasil-oynanir-bowling-kurallari-ipuclari',
        'title': 'Pinlings Nasıl Oynanır: Bowling Kuralları ve İpuçları',
        'desc': 'Pinlings bowling nasıl oynanır: topu kaydır, geri çek ve efekt ver; strike ve spare puanlaması, Kariyer, Bulmacalar, günlük bulmaca ve ipuçları.',
        'intro': 'Pinlings, lobutların yüzlü küçük yuvarlak karakterler olduğu neon bir bowling oyunudur. On karelik oyunu tek başına oynayabilir, botla yarışabilir, dokuz rakipli Kariyeri bitirebilir ya da '
                 'Bulmacalarda zor lobut dizilişlerini temizleyebilirsin. Bowlingi önceden bilmen gerekmez. Bu rehber atış kontrollerini, puanlamanın nasıl çalıştığını, yıldızların nasıl kazanıldığını ve '
                 'ipucunun nasıl yardım ettiğini anlatır.',
        'sections': [{'h': 'Üç hareket bir atış yapar',
                      'p': ['Pinlings\'te her atış üç ayrı hareketten oluşur ve hiçbiri diğerini bozmaz. Önce topu kaydırırsın: kulvarın zemininde parmağını yana sürüklersin, top sola ya da sağa gider ve nereden başlayacağını seçersin. '
                            'İkinci olarak geri çeker ve bırakırsın: topu tutup sapan gibi kendine doğru çekersin ve bırakırsın. Çekişin yönü atışın yönünü, çekişin uzunluğu gücü belirler. Üçüncü olarak ekranın sağındaki üç düğmeyle efekti seçersin.',
                            'Efekt düğmeleri topun lobutlara yaklaşırken sola mı kıvrılacağını, düz mu gideceğini yoksa sağa mı kıvrılacağını belirler. Seçimin sen değiştirene kadar kalır; bir kez ayarlayıp atmaya devam edebilirsin. '
                            'Ekranın solundaki Güç çubuğu, çekerken atışın ne kadar sert olacağını gösterir.']},
                     {'h': 'Noktalı çizgiyi okumak',
                      'p': ['Çekerken bir noktalı çizgi topun nereye gideceğini gösterir. Çekiş sapan gibi çalışır: sola çekersen top sağa, düz geriye çekersen düz gider. Çekiş uzadıkça atış güçlenir. '
                            'Çok kısa bir çekiş hiçbir şey yapmaz; fikrini değiştirirsen parmağını başladığın noktaya geri götürürsün ve atış iptal olur.',
                            'Çizgi kabaca çizilmiş bir resim değildir. Topu yuvarlayan hesabın aynısından çıkar, yani gördüğün şey, efekt dahil, olacak olandır. Oyun parmak hareketini bilerek küçültür: '
                            'yana doğru büyük bir çekiş topu yalnızca küçük bir açıyla çevirir, böylece ince düzeltmeler kolay olur ve parmağın biraz eğri durması topu pek oluğa göndermez.']},
                     {'h': 'Puanlama: strike, spare ve açık kareler',
                      'p': ['Bir oyun on kareden oluşur ve her karede en fazla iki top atarsın. İlk topla on lobutun hepsini devirirsen strike olur ve X ile gösterilir. Kalanları ikinci topla devirirsen spare olur ve eğik çizgiyle '
                            'gösterilir. İki topdan sonra lobut ayakta kalırsa kare açıktır ve yalnızca devirdiğin lobut sayısını puan olarak alırsın. Iskalanan top tire ile gösterilir.',
                            'Strike ve spare bonus getirir. Strike on puan artı sonraki iki topun lobutlarıdır. Spare on puan artı sonraki topun lobutlarıdır. Bu yüzden bir karenin puanı, bonus toplar atılana kadar boş kalabilir.',
                            'Onuncu karede bir fark vardır. Orada strike ya da spare yaparsan lobutlar yeniden dizilir ve ek top kazanırsın, yani en fazla üç top atabilirsin. Kusursuz oyun, arka arkaya on iki strike, 300 puandır ve ulaşılabilecek en yüksek skordur.']},
                     {'h': 'Hızlı oyun: tek başına ya da botla',
                      'p': ['Ana ekranda OYNA\'ya bas, rakibini seç. Tek başına seçeneğinde on kareyi kendi başına atar ve en iyi skorunu geçmeye çalışırsın; oyun bu skoru kaydeder ve ana ekranda gösterir. '
                            'Çırak, Usta ve Şampiyon üç bot seviyesidir. Sen ve bot kare kare sırayla oynarsınız, sonunda toplamı yüksek olan kazanır. Eşitlik berabere olarak gösterilir.',
                            'Oyun özel anları da duyurur: Strike, Spare, Oluk ve ayakta kalan lobutlar birbirinden uzaksa Split. Split en zor dizilişlerdir, bu yüzden orada güzel bir spare çok keyiflidir.']},
                     {'h': 'Kariyer: üç salon, dokuz rakip',
                      'p': ['Kariyer, üç salonda adları olan dokuz rakibe karşı oynanan bir maç merdivenidir: Çaylak Kulvarları, Salon Sokağı ve Büyük Final. Her salonda üç rakip vardır, Pip ve Dotty\'den büyük şampiyon Maxwell\'e kadar. '
                            'Her birinin bir bot seviyesi ve kısa bir kişilik notu vardır. Her maç o rakibe karşı tam on karelik bir oyundur.',
                            'Yıldızlar sabit bir skora değil, ne kadar rahat kazandığına bağlıdır. Galibiyet bir yıldız verir. 20 lobut ya da daha fazla farkla kazanırsan iki, 50 lobut ya da daha fazla farkla kazanırsan üç yıldız alırsın. '
                            'Mağlubiyet ya da beraberlik yıldız vermez, yeniden denersin. İstediğin maçı yıldızlarını artırmak için tekrar oynayabilirsin; yalnızca daha iyi sonuç saklanır.',
                            'Kilitler sırayla açılır. Bir rakip, önceki rakibi yendikten sonra açılır; sonraki salon da önceki salonun üç rakibini de yendiğinde açılır. Dokuz maçın hepsinde üç yıldız alırsan 27 yıldıza ulaşırsın.']},
                     {'h': 'Bulmacalar: lobutları az atışla devir',
                      'p': ['Bulmacalar, ayakta duran hazır bir lobut dizilişiyle başlar ve hepsini devirmek için birkaç atışın vardır. Kalan atış sayacı kaç atışın kaldığını gösterir. Her bulmacanın bir paru vardır; par, '
                            'en iyi çözümün gerektirdiği atış sayısıdır. Par kadar atışın var, üstüne en fazla iki atış daha hakkın bulunur.',
                            'Yıldızlar şöyle çalışır: lobutları par kadar ya da daha az atışta devirirsen üç, bir fazla atışta iki, iki fazla atışta bir yıldız alırsın. Atışların biterse Bu sefer olmadı yazısını görür ve yeniden denersin. '
                            'Pakette 40 bulmaca vardır. Her biri, öncekini çözünce açılır ve daha iyi yıldız için istediğin bulmacayı yeniden oynayabilirsin.',
                            'Bulmacalarda ipucu yoktur. İpucu cevabı vereceği ve yıldızları anlamsız kılacağı için çözümü kendin bulursun: lobutlar arasındaki boşluklara bak ve hangi lobutun hangisine çarpacağını düşün.']},
                     {'h': 'Günlük bulmaca ve seri',
                      'p': ['Paketin yanında bir günlük bulmaca vardır. Her gün yenisi gelir ve herkes için aynıdır; 70 bulmacalık bir havuzdan seçilir. Çözmek serine bir gün ekler; Bulmacalar ekranındaki seri sayacı '
                            'arka arkaya kaç gün çözdüğünü gösterir. Bir gün atlarsan seri yeniden başlar.',
                            'Günlük skorun, yıldız sayısının bin katı artı her saniyede azalan bir hız payıdır. Yani önce yıldız gelir, hız yalnızca eşitliği bozar. Oyun günün en iyi skorunu saklar; Android\'de '
                            'Günlük sıralama ve En uzun seriler tabloları diğer oyuncularla nasıl kıyaslandığını gösterebilir.']},
                     {'h': 'İpucu: en iyi çizgi ekranda',
                      'p': ['Efekt düğmelerinin yanındaki ampul düğmesi hızlı oyunda ve Kariyerde ipucu verir. Oyun ayakta kalan lobutlar için en iyi atışı hesaplar, topunu konuma götürür, efekt düğmesini seçer ve altın bir çizgi çizer; '
                            'güç çubuğunda da altın bir işaret çıkar. Atışı yine sen yaparsın: kendi çizgin altın çizgiyi örtene kadar çek.',
                            'Başlangıçta üç ücretsiz ipucun vardır ve sayı ampulün üzerinde görünür. Bunlar bitince ipucu için önce kısa bir reklam izlemen gerekir. Reklam yoksa oyun bunu söyler ve sonra yeniden denersin. '
                            'Ücretsiz ipuçları cihazına aittir ve ilerlemeyi sıfırlayınca geri verilmez.']},
                     {'h': 'Toplar, başarımlar ve sıralamalar',
                      'p': ['Kariyer ve Bulmacalardan gelen yıldızlar toplanır. Turkuaz ve pembe toplar baştan açıktır, mor top 6 yıldızda, kırmızı top 15 yıldızda açılır. Ana ekranda kilitli toplarda kilit simgesi görünür '
                            've birine dokunmak kaç yıldız gerektiğini söyler.',
                            'Yedi başarım vardır: 10 yıldız, Kariyeri bitirmek, her Kariyer maçında üç yıldız, 10 bulmaca çözmek, bütün paketi çözmek ve 7 ile 30 günlük günlük seriler. '
                            'Android\'de Google Play Games ile en iyi tek kişilik skorun, günlük bulmaca ve en uzun serin için sıralamalar ve ilerlemeni yeni telefona taşıyan bir bulut kaydı da olur. Giriş yapmak isteğe bağlıdır.']},
                     {'h': 'Oyunun işleyişinden çıkan ipuçları',
                      'ul': ['Önce konumunu ayarla, sonra çek. Kaydırma ve çekme ayrı hareketlerdir; temiz bir hazırlık noktalı çizgiyi okumayı kolaylaştırır.',
                             'Noktalı çizgiye güven. Gerçek atışla aynı hesabı kullanır; çizgi bir lobutu ıskalıyorsa top da ıskalar.',
                             'Efektin ne zaman işlediğini hatırla. Top yalnızca kulvarın son kısmında kıvrılır, yani başta düz gider. Zaten kenara yakın giden bir çizgi, efekt ekleyince oluğa doğru kayabilir.',
                             'Yana çekişlerini hafif tut. Parmak açın küçültüldüğü için nişan almaya küçük bir çekiş yeter; çok uzun çekiş yalnızca güç ekler.',
                             'Ücretsiz ipuçlarını split gibi zor dizilişlerde kullan ve birkaçını sonraki maçlara sakla.'],
                      'p2': ['Oyun internetsiz çalışır; bahis, jeton ve gerçek para yoktur ve reklamlı ücretsizdir. Ayarlardaki isteğe bağlı tek satın alma, Reklamları kaldır, reklamları kapatır; Satın almayı geri yükle ise yeni telefonda geri getirir. '
                             'Dört sayfalık öğreticiyi istediğin zaman duraklat menüsündeki Nasıl oynanır ile yeniden açabilirsin.']}],
        'faq': [['Pinlings\'te topu nasıl atarım?', 'Topu kulvarda yana kaydır, tut, sapan gibi geriye çek ve bırak. Çekişin yönü nişanı, uzunluğu gücü belirler; sağdaki düğmeler efekt ekler.'],
                ['Strike nasıl puanlanır?', 'Strike, ilk topla on lobutun hepsini devirmektir. On puan artı sonraki iki topun lobutlarını kazandırır. Spare on puan artı sonraki topu verir; kusursuz oyun 300 puandır.'],
                ['Kariyer maçında üç yıldızı nasıl alırım?', '50 lobut ya da daha fazla farkla kazan. 20 ya da daha fazla farkla kazanmak iki, her galibiyet bir yıldız verir. Mağlubiyet ve beraberlik yıldız vermez.'],
                ['Pinlings\'te ipucu var mı?', 'Evet, hızlı oyunda ve Kariyerde. Üç ücretsiz ipucuyla başlarsın, sonra her biri için kısa bir reklam izlersin. Bulmacalarda ipucu yoktur.'],
                ['Pinlings\'i internetsiz oynayabilir miyim?', 'Evet. Bütün modlar internetsiz çalışır. Sıralamalar ve bulut kaydı için Google Play Games gerekir.']]},
 'es': {'slug': 'como-jugar-a-pinlings-reglas-de-bolos-consejos',
        'title': 'Cómo jugar a Pinlings: reglas de bolos, tiros y consejos',
        'desc': 'Aprende a jugar a Pinlings: desliza, tira hacia atrás y da efecto; puntuación con plenos y semiplenos, Carrera, Puzles, puzle diario y pistas.',
        'intro': 'Pinlings es un juego de bolos de neón en el que los bolos son personajes redondos con cara. Puedes jugar diez turnos tú solo, enfrentarte a un bot, completar una Carrera de nueve rivales o '
                 'despejar combinaciones difíciles en Puzles. No hace falta saber bolos de antemano. Esta guía explica los controles del tiro, cómo funciona la puntuación, cómo se ganan las estrellas y para qué sirven las pistas.',
        'sections': [{'h': 'Tres movimientos forman un tiro',
                      'p': ['Cada tiro de Pinlings se compone de tres movimientos separados y ninguno estorba a los otros. Primero deslizas la bola: arrastra el dedo hacia los lados sobre el suelo de la pista y la bola se mueve '
                            'a izquierda o derecha, así eliges dónde empieza. Segundo, tiras y sueltas: agarra la bola, tira de ella hacia ti como si fuera una honda y suelta. La dirección del tirón marca la dirección del tiro '
                            'y la longitud del tirón marca la fuerza. Tercero, eliges el efecto con los tres botones del lado derecho de la pantalla.',
                            'Los botones de efecto hacen que la bola curve a la izquierda, siga recta o curve a la derecha cuando se acerca a los bolos. Tu elección se mantiene hasta que la cambies, así que puedes fijarla una vez y seguir tirando. '
                            'A la izquierda de la pantalla, una barra de Fuerza muestra lo fuerte que será el tiro mientras tiras.']},
                     {'h': 'Cómo leer la línea de puntos',
                      'p': ['Mientras tiras, una línea de puntos muestra por dónde irá la bola. El tirón funciona como una honda: si tiras hacia la izquierda, la bola va a la derecha, y si tiras recto hacia atrás, va recta. '
                            'Un tirón más largo es un tiro más fuerte. Un tirón muy corto no hace nada, y si cambias de idea puedes volver con el dedo al punto de partida y el tiro se cancela.',
                            'La línea no es un dibujo aproximado. Sale del mismo cálculo que hace rodar la bola, así que lo que ves es lo que ocurre, efecto incluido. El juego también reduce a propósito el movimiento de tu dedo: '
                            'un tirón muy lateral solo gira la bola un ángulo pequeño, de modo que las correcciones finas son fáciles y es poco probable que un dedo algo torcido mande la bola a la canaleta.']},
                     {'h': 'Puntuación: plenos, semiplenos y turnos abiertos',
                      'p': ['Una partida tiene diez turnos y en cada uno lanzas hasta dos bolas. Si derribas los diez bolos con la primera bola es un pleno (strike), que se marca con una X. Si derribas los que quedan con la segunda, '
                            'es un semipleno (spare), que se marca con una barra. Si tras dos bolas quedan bolos en pie, el turno es abierto y solo sumas los bolos derribados. Una bola fallada se marca con un guion.',
                            'Los plenos y semiplenos dan bonificaciones. Un pleno vale diez más los bolos de tus dos bolas siguientes. Un semipleno vale diez más los bolos de tu bola siguiente.',
                            'El décimo turno tiene una particularidad. Si haces un pleno o un semipleno, los bolos se colocan de nuevo y ganas bolas extra, de modo que puedes lanzar hasta tres. La partida perfecta, doce plenos seguidos, son 300 puntos, la puntuación máxima posible.']},
                     {'h': 'Partida rápida: solo o contra un bot',
                      'p': ['Pulsa JUGAR en la pantalla de inicio y elige a tu rival. Con Solo juegas los diez turnos tú solo e intentas superar tu mejor puntuación, que el juego guarda y muestra en la pantalla de inicio. '
                            'Aprendiz, Maestro y Campeón son tres niveles de bot. Tú y el bot jugáis por turnos, y gana quien tenga el total más alto al final. Un empate se muestra como tal.',
                            'El juego también anuncia los momentos especiales: Pleno, Semipleno, Canaleta y Split cuando los bolos que quedan en pie están separados.']},
                     {'h': 'Carrera: tres salones, nueve rivales',
                      'p': ['La Carrera es una escalera de nueve partidas contra rivales con nombre en tres salones: Pistas Novatas, Callejón Arcade y Gran Final. Cada salón tiene tres rivales, desde Pip y Dotty hasta Maxwell, el gran campeón, '
                            'y cada uno tiene un nivel de bot y una breve nota de carácter. Cada partida son diez turnos completos contra ese rival.',
                            'Las estrellas dependen de lo claro que sea tu triunfo, no de una puntuación fija. Una victoria da una estrella. Si ganas por 20 bolos o más, dos, y por 50 o más, tres. '
                            'Una derrota o un empate no dan estrella, así que lo intentas otra vez. Puedes repetir cualquier partida para mejorar sus estrellas; solo se guarda el mejor resultado.',
                            'El desbloqueo va en orden. Un rival se abre cuando venciste al anterior, y el siguiente salón se abre cuando has vencido a los tres rivales del anterior. Con las nueve partidas a tres estrellas llegas a 27 estrellas.']},
                     {'h': 'Puzles: despeja los bolos con pocos tiros',
                      'p': ['Los puzles empiezan con una disposición de bolos ya en pie y tienes unos pocos tiros para derribarlos todos. El contador Tiros restantes muestra cuántos te quedan. Cada puzle tiene un par, que es el número de tiros '
                            'que necesita la mejor solución. Dispones de los tiros del par y, como máximo, dos más.',
                            'Las estrellas funcionan así: si despejas los bolos en par tiros o menos, tres estrellas; con un tiro más, dos; con dos más, una. Si se acaban los tiros ves Esta vez no y puedes intentarlo de nuevo. '
                            'El paquete tiene 40 puzles. Cada uno se abre al resolver el anterior, y puedes repetir cualquiera para conseguir más estrellas.',
                            'En los puzles no hay pistas. Una pista te daría la respuesta y las estrellas perderían sentido, así que la solución la encuentras tú.']},
                     {'h': 'El puzle diario y tu racha',
                      'p': ['Además del paquete hay un puzle diario. Cada día llega uno nuevo, igual para todos, elegido de un conjunto de 70 puzles. Resolverlo suma un día a tu racha, y el contador de Racha de la pantalla de Puzles '
                            'muestra cuántos días seguidos llevas. Si te saltas un día, la racha vuelve a empezar.',
                            'Tu puntuación diaria es el número de estrellas por mil más una bonificación de velocidad que baja con cada segundo que tardas. Así que primero van las estrellas y la velocidad solo desempata. El juego guarda tu mejor puntuación del día, '
                            'y en Android la Clasificación diaria y las Mejores rachas pueden mostrarte cómo vas frente a otros jugadores.']},
                     {'h': 'Pistas: la mejor línea, en pantalla',
                      'p': ['El botón de bombilla junto a los botones de efecto da una pista en la partida rápida y en la Carrera. El juego calcula el mejor tiro para los bolos que quedan en pie, coloca tu bola en su sitio, '
                            'elige el botón de efecto y dibuja una línea dorada, con una marca dorada en la barra de fuerza. El tiro lo haces tú: tira hasta que tu línea cubra la línea dorada.',
                            'Empiezas con tres pistas gratis, y el número aparece sobre la bombilla. Cuando se acaban, para cada pista tienes que ver antes un anuncio corto. Si no hay anuncio disponible, el juego te lo dice y puedes volver a probar más tarde. '
                            'Las pistas gratis pertenecen a tu dispositivo y no se devuelven al reiniciar el progreso.']},
                     {'h': 'Bolas, logros y clasificaciones',
                      'p': ['Las estrellas de la Carrera y de los Puzles se suman. Las bolas cian y rosa están libres desde el principio, la morada se abre con 6 estrellas y la roja con 15. En la pantalla de inicio, las bolas bloqueadas '
                            'muestran un candado, y al tocar una se indica cuántas estrellas necesita.',
                            'Hay siete logros: 10 estrellas, terminar la Carrera, tres estrellas en todas las partidas de la Carrera, resolver 10 puzles, resolver todo el paquete y rachas diarias de 7 y de 30 días. '
                            'Con Google Play Games en Android tienes además clasificaciones para tu mejor puntuación en solitario, el puzle diario y tu racha más larga, y un guardado en la nube que lleva tu progreso a un teléfono nuevo. Iniciar sesión es opcional.']},
                     {'h': 'Consejos que salen de cómo funciona el juego',
                      'ul': ['Fija primero tu posición y luego tira. Deslizar y tirar son movimientos separados, y una preparación limpia facilita leer la línea de puntos.',
                             'Fíate de la línea de puntos. Usa el mismo cálculo que el tiro real, así que si la línea falla un bolo, la bola también.',
                             'Recuerda cuándo actúa el efecto. Solo curva la bola en la última parte de la pista, de modo que al principio va recta. Una línea que ya pasa cerca del borde puede irse hacia la canaleta al añadir efecto.',
                             'Mantén suaves los tirones laterales. Como el ángulo de tu dedo se reduce, basta un tirón pequeño para apuntar, y uno muy largo solo añade fuerza.',
                             'Usa las pistas gratis en las posiciones incómodas, como los split, y guarda algunas para partidas posteriores.'],
                      'p2': ['El juego funciona sin conexión, no hay apuestas, ni fichas, ni dinero real, y es gratis con anuncios. Una compra opcional en Ajustes, Quitar anuncios, los elimina, y Restaurar compra la recupera en un teléfono nuevo. '
                             'Puedes abrir de nuevo el tutorial de cuatro páginas cuando quieras desde el menú de pausa con Cómo jugar.']}],
        'faq': [['¿Cómo se lanza la bola en Pinlings?', 'Desliza la bola de lado en la pista, agárrala, tira hacia atrás como una honda y suelta. La dirección del tirón marca la puntería, su longitud la fuerza, y los botones de la derecha añaden efecto.'],
                ['¿Cómo se puntúa un pleno?', 'Un pleno son los diez bolos con la primera bola. Vale diez más los bolos de tus dos bolas siguientes. Un semipleno vale diez más tu bola siguiente, y la partida perfecta son 300.'],
                ['¿Cómo consigo tres estrellas en una partida de Carrera?', 'Gana por 50 bolos o más. Ganar por 20 o más da dos estrellas y cualquier victoria da una. Una derrota o un empate no dan ninguna.'],
                ['¿Hay pistas en Pinlings?', 'Sí, en la partida rápida y en la Carrera. Empiezas con tres pistas gratis y después ves un anuncio corto por cada una. En los puzles no hay pistas.'],
                ['¿Puedo jugar a Pinlings sin conexión?', 'Sí. Todos los modos funcionan sin conexión. Las clasificaciones y el guardado en la nube necesitan Google Play Games.']]},
 'pt': {'slug': 'como-jogar-pinlings-regras-do-boliche-dicas',
        'title': 'Como jogar Pinlings: regras do boliche, arremessos e dicas',
        'desc': 'Aprenda a jogar Pinlings: deslize, puxe e dê efeito; pontuação com strikes e spares, Carreira, Quebra-cabeças, desafio diário e dicas.',
        'intro': 'Pinlings é um jogo de boliche neon em que os pinos são personagens redondos com carinha. Você pode jogar dez rodadas sozinho, enfrentar um robô, completar uma Carreira com nove rivais ou '
                 'limpar arranjos difíceis de pinos nos Quebra-cabeças. Não precisa saber boliche antes. Este guia explica os controles do arremesso, como funciona a pontuação, como se ganham estrelas e para que servem as dicas.',
        'sections': [{'h': 'Três movimentos formam um arremesso',
                      'p': ['Cada arremesso em Pinlings é feito de três movimentos separados, e nenhum atrapalha os outros. Primeiro, você desliza a bola: arraste o dedo para os lados no chão da pista e a bola vai para a esquerda '
                            'ou para a direita, assim você escolhe onde ela começa. Segundo, você puxa e solta: segure a bola, puxe-a para trás como um estilingue e solte. A direção da puxada define a direção do arremesso '
                            'e o tamanho da puxada define a força. Terceiro, você escolhe o efeito com os três botões do lado direito da tela.',
                            'Os botões de efeito fazem a bola curvar para a esquerda, seguir reta ou curvar para a direita quando chega perto dos pinos. Sua escolha fica valendo até você mudar, então dá para ajustar uma vez e continuar jogando. '
                            'No lado esquerdo da tela, uma barra de Força mostra quão forte será o arremesso enquanto você puxa.']},
                     {'h': 'Como ler a linha pontilhada',
                      'p': ['Enquanto você puxa, uma linha pontilhada mostra por onde a bola vai rolar. A puxada funciona como um estilingue: puxando para a esquerda, a bola vai para a direita, e puxando reto para trás, ela vai reta. '
                            'Uma puxada mais longa é um arremesso mais forte. Uma puxada muito curta não faz nada, e se mudar de ideia você pode voltar o dedo ao ponto de partida e o arremesso é cancelado.',
                            'A linha não é um desenho aproximado. Ela sai do mesmo cálculo que faz a bola rolar, então o que você vê é o que acontece, efeito incluído. O jogo também reduz de propósito o movimento do seu dedo: '
                            'uma puxada bem lateral gira a bola só um ângulo pequeno, então os ajustes finos são fáceis e é pouco provável que um dedo um pouco torto mande a bola para a canaleta.']},
                     {'h': 'Pontuação: strikes, spares e rodadas abertas',
                      'p': ['Um jogo tem dez rodadas e em cada uma você joga até duas bolas. Se derrubar os dez pinos com a primeira bola, é um strike, marcado com X. Se derrubar os que sobraram com a segunda, '
                            'é um spare, marcado com uma barra. Se ainda restarem pinos em pé depois de duas bolas, a rodada é aberta e você soma apenas os pinos derrubados. Uma bola que errou tudo aparece com um traço.',
                            'Strikes e spares dão bônus. Um strike vale dez mais os pinos das duas próximas bolas. Um spare vale dez mais os pinos da próxima bola. Por isso a pontuação de uma rodada pode ficar em branco '
                            'até as bolas de bônus serem jogadas.',
                            'A décima rodada tem uma particularidade. Se você fizer um strike ou um spare ali, os pinos são montados de novo e você ganha bolas extras, podendo jogar até três. O jogo perfeito, doze strikes seguidos, vale 300 pontos, a maior pontuação possível.']},
                     {'h': 'Partida rápida: sozinho ou contra um robô',
                      'p': ['Toque em JOGAR na tela inicial e escolha seu adversário. Em Solo, você joga as dez rodadas sozinho e tenta superar sua melhor pontuação, que o jogo guarda e mostra na tela inicial. '
                            'Aprendiz, Mestre e Campeão são três níveis de robô. Você e o robô jogam alternando rodada a rodada, e vence quem tiver o total maior no fim. Um empate aparece como empate.',
                            'O jogo também anuncia os momentos especiais: Strike, Spare, Canaleta e Split, quando os pinos que sobram em pé ficam afastados.']},
                     {'h': 'Carreira: três salões, nove rivais',
                      'p': ['A Carreira é uma escada de nove partidas contra rivais com nome em três salões: Pistas Novatas, Beco Arcade e Grande Final. Cada salão tem três rivais, de Pip e Dotty até Maxwell, o grande campeão, '
                            'e cada um tem um nível de robô e uma breve nota de personalidade. Cada partida são dez rodadas completas contra aquele rival.',
                            'As estrelas dependem de quão claramente você vence, não de uma pontuação fixa. Uma vitória dá uma estrela. Vencendo por 20 pinos ou mais, duas, e por 50 ou mais, três. '
                            'Uma derrota ou um empate não dá estrela, então você tenta de novo. Você pode repetir qualquer partida para melhorar as estrelas; só o melhor resultado é guardado.',
                            'O desbloqueio segue a ordem. Um rival abre depois que você vence o anterior, e o próximo salão abre quando você vence os três rivais do salão anterior. Com as nove partidas em três estrelas, você chega a 27 estrelas.']},
                     {'h': 'Quebra-cabeças: limpe os pinos com poucos arremessos',
                      'p': ['Os quebra-cabeças começam com um arranjo de pinos já em pé e você tem poucos arremessos para derrubar todos. O contador Arremessos restantes mostra quantos sobram. Cada quebra-cabeça tem um par, que é o número de arremessos '
                            'que a melhor solução pede. Você tem os arremessos do par e, no máximo, mais dois.',
                            'As estrelas funcionam assim: limpar os pinos em par arremessos ou menos dá três estrelas, com um a mais dá duas e com dois a mais dá uma. Se os arremessos acabarem, você vê Desta vez não e pode tentar de novo. '
                            'O pacote tem 40 quebra-cabeças. Cada um abre depois que você resolve o anterior, e qualquer um pode ser repetido para ganhar mais estrelas.',
                            'Nos quebra-cabeças não há dicas. Uma dica entregaria a resposta e as estrelas perderiam o sentido, então a solução é sua.']},
                     {'h': 'O desafio diário e sua sequência',
                      'p': ['Além do pacote, há um quebra-cabeça diário. Um novo chega todo dia, igual para todos, escolhido de um conjunto de 70 quebra-cabeças. Resolvê-lo soma um dia à sua sequência, e o contador de Sequência na tela de Quebra-cabeças '
                            'mostra quantos dias seguidos você resolveu. Se pular um dia, a sequência recomeça.',
                            'Sua pontuação diária é o número de estrelas vezes mil mais um bônus de velocidade que diminui a cada segundo que você leva. Ou seja, primeiro vêm as estrelas e a velocidade só desempata. O jogo guarda sua melhor pontuação do dia, '
                            'e no Android o Ranking diário e as Melhores sequências podem mostrar como você se sai frente a outros jogadores.']},
                     {'h': 'Dicas: a melhor linha, na tela',
                      'p': ['O botão de lâmpada ao lado dos botões de efeito dá uma dica na partida rápida e na Carreira. O jogo calcula o melhor arremesso para os pinos que estão em pé, leva sua bola até a posição, '
                            'escolhe o botão de efeito e desenha uma linha dourada, com uma marca dourada na barra de força. O arremesso continua sendo seu: puxe até a sua linha cobrir a linha dourada.',
                            'Você começa com três dicas grátis, e o número aparece sobre a lâmpada. Quando elas acabam, cada dica pede que você assista antes a um anúncio curto. Se não houver anúncio disponível, o jogo avisa e você pode tentar mais tarde. '
                            'As dicas grátis pertencem ao seu aparelho e não são devolvidas ao reiniciar o progresso.']},
                     {'h': 'Bolas, conquistas e rankings',
                      'p': ['As estrelas da Carreira e dos Quebra-cabeças são somadas. As bolas ciano e rosa são livres desde o início, a roxa abre com 6 estrelas e a vermelha com 15. Na tela inicial, as bolas bloqueadas '
                            'mostram um cadeado, e tocar em uma diz quantas estrelas ela pede.',
                            'São sete conquistas: 10 estrelas, terminar a Carreira, três estrelas em todas as partidas da Carreira, resolver 10 quebra-cabeças, resolver o pacote inteiro e sequências diárias de 7 e de 30 dias. '
                            'Com o Google Play Games no Android você também tem rankings para sua melhor pontuação solo, para o desafio diário e para sua maior sequência, além de um salvamento na nuvem que leva seu progresso para um celular novo. Entrar na conta é opcional.']},
                     {'h': 'Dicas que vêm do funcionamento do jogo',
                      'ul': ['Ajuste primeiro a posição e depois puxe. Deslizar e puxar são movimentos separados, e um preparo limpo deixa a linha pontilhada mais fácil de ler.',
                             'Confie na linha pontilhada. Ela usa o mesmo cálculo do arremesso real, então se a linha erra um pino, a bola também erra.',
                             'Lembre quando o efeito age. Ele só curva a bola na parte final da pista, então no começo ela vai reta. Uma linha que já passa perto da borda pode escorregar para a canaleta quando você adiciona efeito.',
                             'Mantenha as puxadas laterais suaves. Como o ângulo do seu dedo é reduzido, uma puxada pequena basta para mirar, e uma muito longa só acrescenta força.',
                             'Use as dicas grátis nas sobras incômodas, como os splits, e guarde algumas para partidas futuras.'],
                      'p2': ['O jogo funciona sem internet, não há apostas, fichas nem dinheiro de verdade, e é grátis com anúncios. Uma compra opcional em Ajustes, Remover anúncios, tira os anúncios, e Restaurar compra a recupera em um celular novo. '
                             'Você pode reabrir o tutorial de quatro páginas quando quiser, pelo menu de pausa, em Como jogar.']}],
        'faq': [['Como se arremessa a bola em Pinlings?', 'Deslize a bola de lado na pista, segure-a, puxe para trás como um estilingue e solte. A direção da puxada define a mira, o tamanho define a força, e os botões da direita dão efeito.'],
                ['Como se pontua um strike?', 'Um strike são os dez pinos com a primeira bola. Vale dez mais os pinos das duas próximas bolas. Um spare vale dez mais a próxima bola, e o jogo perfeito tem 300 pontos.'],
                ['Como consigo três estrelas em uma partida da Carreira?', 'Vença por 50 pinos ou mais. Vencer por 20 ou mais dá duas estrelas e qualquer vitória dá uma. Derrota ou empate não dá nenhuma.'],
                ['Existem dicas em Pinlings?', 'Sim, na partida rápida e na Carreira. Você começa com três dicas grátis e depois assiste a um anúncio curto por cada uma. Nos quebra-cabeças não há dicas.'],
                ['Posso jogar Pinlings sem internet?', 'Sim. Todos os modos funcionam sem internet. Os rankings e o salvamento na nuvem precisam do Google Play Games.']]},
}
