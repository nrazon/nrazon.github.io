# Rehber: Dama nasil oynanir (Turk damasi + Capraz/Brezilya). Dayanak: Tablelings/rules/DAMA.md (D-01..D-05, TD-01..TD-10, BD-01..BD-08, birim testli),
# dama/Dama.kt (DamaRules, beraberlik: 3 tekrar ya da 60 sessiz yarim hamle), dama/DamaSave.kt (DamaCareer: Turk damasi, tek oyun; yildiz kalan tasa gore),
# dama/DamaPuzzle.kt (gunluk: rakibin her cevabi zorunlu alma, en az 2 tas), ui/DamaHubScreen.kt (hizli mac: Turk / Capraz), i18n/Dict.kt, PROJE_NOTLARI.md.
GUIDE = {'id': 'tablelings-dama',
 'app': 'tablelings',
 'date': '2026-12-13',
 'en': {'slug': 'how-to-play-turkish-and-brazilian-checkers',
        'title': 'How to Play Checkers: Turkish and Brazilian Rules',
        'desc': 'Learn two classic checkers games: Turkish draughts on every square and Brazilian checkers on the diagonals, with captures, kings, chains and tips.',
        'intro': "Checkers (draughts) is not one game but a family. Two of its best-known members are played on the same 8x8 board yet feel completely different. "
                 "Turkish draughts uses every square and moves straight, while Brazilian checkers uses only the dark squares and moves on the diagonals. "
                 "This guide explains the rules both share, then each game in turn, and finishes with tips that work in both.",
        'sections': [{'h': 'Rules both games share',
                      'p': ["Two players, white and black, take turns moving one piece. White moves first. You win when your rival cannot move, either because all their pieces are gone or because every piece left is blocked.",
                            "Capturing is compulsory. If you can take a rival piece, you must; a quiet move is not allowed while a capture is available. "
                            "On top of that, you must choose the capture that takes the most pieces. Men and kings count the same for this rule, one each. If two routes take the same number, you may pick either.",
                            "A capture can continue as a chain: after jumping one piece, if your piece can jump another, it keeps going in the same turn. A piece can never capture the same rival piece twice in one chain.",
                            "Both games end in a draw if the same position appears for the third time, or if a long stretch of moves passes with no capture and no man moving forward."]},
                     {'h': 'Turkish draughts: setup and moving',
                      'p': ["Turkish draughts uses all 64 squares, light and dark. Each player has 16 men on the second and third rows of their own side, and the first row stays empty.",
                            "A man moves one square straight forward or one square sideways. It never moves diagonally and never moves backward. "
                            "It captures the same way: it jumps over a rival piece that is directly in front of it or beside it and lands on the empty square just behind. A man cannot capture backward.",
                            "When a man reaches the far row it becomes a king. A Turkish king flies: it moves any number of empty squares in a straight line, forward, backward or sideways."]},
                     {'h': 'Turkish draughts: kings and chains',
                      'p': ["A king captures along a straight line even when there are empty squares between it and its target. It jumps one rival piece and may land on any empty square beyond it, "
                            "as long as it lands on a square that lets the chain continue when a longer capture is possible.",
                            "Two details make Turkish chains special. First, each captured piece is removed at once, in the middle of the chain, so the same square can be crossed again later in the chain. "
                            "Second, a chain may turn 90 degrees but may not turn back 180 degrees to capture in the direction it just came from.",
                            "If a man reaches the far row during a chain, it becomes a king on the spot and, if it can, continues the chain as a king. "
                            "Because men also move sideways, Turkish games are full of long chains that sweep across the board, and the majority rule often forces you into a capture you would rather avoid."]},
                     {'h': 'Brazilian checkers: setup and moving',
                      'p': ["Brazilian checkers uses only the 32 dark squares, with a dark square in each player's bottom-left corner. Each player has 12 men on the dark squares of their first three rows.",
                            "A man moves one square diagonally forward. It captures diagonally both forward and backward, jumping an adjacent rival piece and landing on the empty square right behind it. "
                            "Being able to capture backward with men is one of the biggest differences from the checkers many people learned as children.",
                            "A man that reaches the far row without capturing becomes a king and makes its first king move on its next turn."]},
                     {'h': 'Brazilian checkers: flying kings and chain rules',
                      'p': ["A Brazilian king flies along the diagonals: it moves any number of empty squares, and it can capture a rival piece from a distance and land on any empty square beyond it.",
                            "In a chain, captured pieces stay on the board until the whole chain is finished. You cannot jump the same piece twice, and those captured-but-not-yet-removed pieces still block the way. "
                            "This makes the order of jumps important, and sometimes a chain stops early because a piece you already took is in the path.",
                            "A man that passes through the far row in the middle of a chain and keeps capturing does not become a king; it only becomes one if the chain ends on the far row."]},
                     {'h': 'Tips for both games',
                      'ul': ["Look for forced captures before every move. Since capturing is compulsory, you can offer one piece to drag a rival piece where you want it.",
                             "Count the longest capture. The majority rule decides which capture must be played, so check every route, not just the obvious one.",
                             "Keep your pieces connected. A piece with a friend behind it is much harder to capture.",
                             "Race for a king when the board opens up. A flying king is worth several men in the endgame.",
                             "In Turkish draughts, watch sideways moves: they open lines that a rival king can use from far away."]},
                     {'h': 'Turkish and Brazilian at a glance', 'ul': ['Squares: Turkish uses all 64; Brazilian uses the 32 dark ones.', 'Pieces: Turkish has 16 each on rows two and three; Brazilian has 12 each on the first three rows.', 'Men move: Turkish one square forward or sideways; Brazilian one square diagonally forward.', 'Men capture: Turkish forward or sideways; Brazilian diagonally forward and backward.', 'Kings: both fly, Turkish in straight lines, Brazilian on diagonals.', 'Captured pieces: Turkish removes each one at once; Brazilian removes them when the chain ends.', 'Crowning in a chain: Turkish crowns on the spot and keeps capturing as a king; Brazilian crowns only if the chain ends on the far row.'], 'p2': ['If you already know diagonal checkers, Turkish draughts is the bigger surprise. Pieces block each other in straight lines, and a single sideways step can open a lane across the whole board. If you grew up with Turkish draughts, the Brazilian game feels quieter at first, until a man captures backward and a king strikes from the far corner.']},
                     {'h': 'Checkers in Tablelings',
                      'p': ["Tablelings has both games on a hand-crafted 3D board with walnut frame and inlaid squares. The career uses Turkish draughts, one game per match, against nine plush rivals; "
                            "you earn up to three stars depending on how many of your pieces are still on the board when you win. In a quick match you choose any unlocked rival and either Turkish draughts or Brazilian checkers.",
                            "When a capture is compulsory, the pieces that start the longest capture pulse so you never miss one. Chains are played square by square, and Undo takes them back step by step. "
                            "A daily puzzle gives you a position in which every rival reply is a forced capture and you must finish ahead by at least two pieces, and a hint draws a strong route on the board."]}],
        'faq': [['Is capturing compulsory in checkers?', 'In both Turkish draughts and Brazilian checkers, yes. You must capture when you can, and you must take the route that captures the most pieces.'],
                ['How do men move in Turkish draughts?', 'One square straight forward or sideways, never diagonally and never backward. They capture forward or sideways by jumping an adjacent piece.'],
                ['Can men capture backward in Brazilian checkers?', 'Yes. Men move only diagonally forward, but they capture diagonally both forward and backward.'],
                ['What is a flying king?', 'A king that moves any number of empty squares in a line and can capture a piece from a distance. Both games use flying kings.'],
                ['How does a game of checkers end?', 'A player who cannot move loses. The game is a draw if a position repeats three times or a long run of moves passes without captures or men moving forward.']]},
 'tr': {'slug': 'dama-nasil-oynanir-turk-damasi-ve-capraz-dama',
        'title': 'Dama Nasıl Oynanır? Türk Daması ve Çapraz Dama Kuralları',
        'desc': 'Dama nasıl oynanır: her karede oynanan Türk daması ve çaprazda oynanan Brezilya kuralı. Zorunlu alma, dama çıkarma, zincir alma ve ipuçları.',
        'intro': "Dama tek bir oyun değil, bir ailedir. Ailenin en bilinen iki üyesi aynı 8x8 tahtada oynanır ama bambaşka hissettirir. "
                 "Türk daması bütün kareleri kullanır ve düz gider; çapraz dama (Brezilya kuralı) yalnız koyu kareleri kullanır ve çaprazda gider. "
                 "Bu rehber önce iki oyunun ortak kurallarını, sonra her birini ayrı ayrı anlatıyor ve ikisinde de işe yarayan ipuçlarıyla bitiyor.",
        'sections': [{'h': 'İki oyunun ortak kuralları',
                      'p': ["Beyaz ve siyah iki oyuncu sırayla birer taş oynar, beyaz başlar. Rakibin hamle yapamaz hâle gelince kazanırsın: ya taşı kalmamıştır ya da kalan taşlarının hepsi kapanmıştır.",
                            "Alma zorunludur. Rakip taşını alabiliyorsan almak zorundasın; alma varken alma olmayan hamle yapılamaz. "
                            "Üstelik en çok taşı alan yolu seçmek zorundasın. Bu kuralda taş da dama da birer sayılır. Aynı sayıda taş alan iki yol varsa istediğini seçersin.",
                            "Alma zincir hâlinde sürebilir: bir taşı atladıktan sonra taşın başka bir taşı da alabiliyorsa aynı sırada devam eder. Bir zincirde aynı rakip taşı iki kez alınamaz.",
                            "Aynı konum üçüncü kez oluşursa ya da uzun süre ne alma ne de taş ilerlemesi olursa oyun berabere biter."]},
                     {'h': 'Türk daması: diziliş ve hareket',
                      'p': ["Türk daması açık-koyu ayırmadan 64 karenin hepsinde oynanır. Her oyuncunun 16 taşı kendi tarafındaki ikinci ve üçüncü sıralara dizilir, birinci sıra boş kalır.",
                            "Taş bir kare düz ileri ya da bir kare yana gider. Çapraz gitmez, geri gitmez. "
                            "Alırken de aynı yönleri kullanır: hemen önündeki ya da yanındaki rakip taşının üstünden atlar ve tam arkasındaki boş kareye konar. Taş geriye doğru alamaz.",
                            "Karşı tarafın son sırasına ulaşan taş dama olur. Türk daması uçar: düz doğrultuda ileri, geri ya da yana istediği kadar boş kare gider."]},
                     {'h': 'Türk daması: dama ve zincir alma',
                      'p': ["Dama, arada boş kareler olsa bile düz bir doğrultuda alabilir. Bir rakip taşını atlar ve onun ötesindeki herhangi bir boş kareye konabilir; "
                            "ancak daha uzun bir alma mümkünse zinciri sürdürmeye izin veren kareye konmak zorundadır.",
                            "Türk zincirini özel yapan iki ayrıntı var. Birincisi, alınan her taş zincirin ortasında hemen tahtadan kalkar; bu yüzden aynı kareden zincirin ilerisinde yeniden geçilebilir. "
                            "İkincisi, zincir 90 derece dönebilir ama az önce geldiği yönün tersine, 180 derece dönerek alamaz.",
                            "Zincir sırasında son sıraya ulaşan taş o anda dama olur ve alabiliyorsa zinciri dama olarak sürdürür. "
                            "Taşlar yana da gidebildiği için Türk damasında tahtayı baştan başa süpüren uzun zincirler sık görülür ve çoğunluk kuralı seni çoğu zaman istemediğin bir almaya zorlar."]},
                     {'h': 'Çapraz dama (Brezilya): diziliş ve hareket',
                      'p': ["Brezilya kuralı yalnız 32 koyu karede oynanır; her oyuncunun sol alt köşesi koyu karedir. Her oyuncunun 12 taşı kendi tarafındaki ilk üç sıranın koyu karelerine dizilir.",
                            "Taş bir kare çapraz ileri gider. Alırken ise hem ileri hem geri çapraz alır: yanındaki rakip taşının üstünden atlayıp tam arkasındaki boş kareye konar. "
                            "Taşların geriye doğru alabilmesi, birçok kişinin çocukken öğrendiği damadan en büyük farklardan biridir.",
                            "Alma yapmadan son sıraya ulaşan taş dama olur ve dama olarak ilk hamlesini bir sonraki sırasında yapar."]},
                     {'h': 'Çapraz dama: uçan dama ve zincir kuralları',
                      'p': ["Brezilya daması çaprazlarda uçar: istediği kadar boş kare gider, uzaktan bir rakip taşını alabilir ve onun ötesindeki herhangi bir boş kareye konabilir.",
                            "Zincirde alınan taşlar zincir tamamen bitene kadar tahtada kalır. Aynı taş iki kez atlanamaz ve alınmış ama henüz kalkmamış taşlar yolu kapatmaya devam eder. "
                            "Bu yüzden atlama sırası önemlidir; bazen zincir, daha önce aldığın bir taş yolda durduğu için erken biter.",
                            "Zincirin ortasında son sıradan geçip almaya devam eden taş dama olmaz; ancak zincir son sırada biterse dama olur."]},
                     {'h': 'İki oyunda da işe yarayan ipuçları',
                      'ul': ["Her hamleden önce zorunlu almalara bak. Alma zorunlu olduğu için bir taş vererek rakip taşını istediğin yere çekebilirsin.",
                             "En uzun almayı say. Hangi almanın oynanacağını çoğunluk kuralı belirler; yalnız göze çarpan yolu değil, hepsini kontrol et.",
                             "Taşlarını birbirine yakın tut. Arkasında kendi taşı olan taşı almak çok daha zordur.",
                             "Tahta açılınca dama çıkarmaya koş. Oyun sonunda uçan dama birkaç taşa bedeldir.",
                             "Türk damasında yan hamlelere dikkat et: rakip damanın uzaktan kullanabileceği yolları açarlar."]},
                     {'h': 'Türk daması ve çapraz dama karşılaştırması', 'ul': ['Kareler: Türk damasında 64 karenin hepsi, çapraz damada 32 koyu kare.', 'Taşlar: Türk damasında oyuncu başına 16 taş ikinci ve üçüncü sırada; çapraz damada 12 taş ilk üç sırada.', 'Taşın hareketi: Türk damasında bir kare ileri ya da yana; çapraz damada bir kare çapraz ileri.', 'Taşın alması: Türk damasında ileri ya da yana; çapraz damada çapraz ileri ve geri.', 'Dama: ikisinde de uçar; Türk damasında düz doğrultuda, çapraz damada çaprazda.', 'Alınan taşlar: Türk damasında hemen kalkar; çapraz damada zincir bitince kalkar.', 'Zincirde dama olma: Türk damasında taş o anda dama olur ve dama olarak almaya devam eder; çapraz damada ancak zincir son sırada biterse dama olur.'], 'p2': ['Çapraz damayı biliyorsan Türk daması daha büyük bir sürprizdir: taşlar düz doğrultularda birbirini kapatır ve tek bir yan hamle tahtanın bir ucundan öbürüne yol açabilir. Türk damasıyla büyüdüysen çapraz dama ilk başta daha sakin gelir; ta ki bir taş geriye doğru alıp bir dama uzak köşeden vuruncaya kadar.']},
                     {'h': "Tablelings'te dama",
                      'p': ["Tablelings'te iki oyun da ceviz çerçeveli, kakma kareli, elle tasarlanmış 3D bir tahtada oynanır. Kariyer Türk damasıyla ve her maç tek oyun olarak dokuz peluş rakibe karşı oynanır; "
                            "kazandığında tahtada kalan taş sayına göre üç yıldıza kadar alırsın. Hızlı maçta açtığın herhangi bir rakibi ve Türk ya da çapraz damayı seçersin.",
                            "Alma zorunluyken en uzun almayı başlatan taşlar nabız gibi parlar, böylece hiçbir almayı kaçırmazsın. Zincirler kare kare oynanır, geri al da onları adım adım geri alır. "
                            "Günlük bulmaca, rakibin her cevabının zorunlu alma olduğu ve en az iki taş önde bitirmen gereken bir konum verir; ipucu da güçlü bir yolu tahtanın üstüne çizer."]}],
        'faq': [['Damada alma zorunlu mu?', 'Türk damasında da çapraz damada da evet. Alabiliyorsan almak ve en çok taşı alan yolu seçmek zorundasın.'],
                ['Türk damasında taş nasıl gider?', 'Bir kare düz ileri ya da yana gider; çapraz ve geri gitmez. Önündeki ya da yanındaki taşın üstünden atlayarak alır.'],
                ['Çapraz damada taş geri alabilir mi?', 'Evet. Taş yalnız çapraz ileri gider ama hem ileri hem geri çapraz alabilir.'],
                ['Uçan dama nedir?', 'Bir doğrultuda istediği kadar boş kare giden ve uzaktaki taşı alabilen damadır. İki oyunda da dama uçar.'],
                ['Dama oyunu nasıl biter?', 'Hamle yapamayan oyuncu kaybeder. Aynı konum üç kez oluşursa ya da uzun süre alma ve taş ilerlemesi olmazsa oyun berabere biter.']]},
 'es': {'slug': 'como-jugar-damas-turcas-y-brasilenas',
        'title': 'Cómo jugar a las damas: reglas turcas y brasileñas',
        'desc': 'Aprende dos damas clásicas: las damas turcas en todas las casillas y las brasileñas en diagonal, con capturas obligatorias, damas voladoras y consejos.',
        'intro': "Las damas no son un solo juego, sino una familia. Dos de sus miembros más conocidos se juegan en el mismo tablero de 8x8 y, aun así, se sienten muy distintos. "
                 "Las damas turcas usan todas las casillas y se mueven en línea recta; las damas brasileñas usan solo las casillas oscuras y se mueven en diagonal. "
                 "Esta guía explica primero las reglas comunes, luego cada juego por separado y termina con consejos útiles en los dos.",
        'sections': [{'h': 'Reglas comunes a los dos juegos',
                      'p': ["Dos jugadores, blancas y negras, mueven una pieza por turno. Empiezan las blancas. Ganas cuando el rival no puede mover, porque ya no le quedan piezas o porque todas las que le quedan están bloqueadas.",
                            "Capturar es obligatorio. Si puedes comer una pieza rival, debes hacerlo; no se permite un movimiento sin captura mientras haya una disponible. "
                            "Además, debes elegir la captura que come más piezas. Para esta regla, peones y damas cuentan igual, uno cada uno. Si dos caminos comen las mismas piezas, eliges el que quieras.",
                            "Una captura puede seguir en cadena: después de saltar una pieza, si tu pieza puede saltar otra, continúa en el mismo turno. En una cadena no se puede comer dos veces la misma pieza.",
                            "La partida termina en tablas si la misma posición aparece por tercera vez o si pasa una larga serie de movimientos sin capturas ni avances de peones."]},
                     {'h': 'Damas turcas: colocación y movimiento',
                      'p': ["Las damas turcas usan las 64 casillas, claras y oscuras. Cada jugador tiene 16 peones en la segunda y la tercera fila de su lado, y la primera fila queda vacía.",
                            "Un peón avanza una casilla recto hacia delante o una casilla hacia un lado. Nunca se mueve en diagonal ni hacia atrás. "
                            "Captura de la misma forma: salta una pieza rival que tenga justo delante o al lado y cae en la casilla vacía de detrás. Un peón no puede capturar hacia atrás.",
                            "Cuando un peón llega a la última fila se convierte en dama. La dama turca vuela: recorre en línea recta las casillas vacías que quiera, hacia delante, hacia atrás o hacia los lados."]},
                     {'h': 'Damas turcas: damas y cadenas',
                      'p': ["La dama captura en línea recta aunque haya casillas vacías entre ella y su objetivo. Salta una pieza rival y puede caer en cualquier casilla vacía más allá, "
                            "siempre que, si hay una captura más larga, caiga en una casilla desde la que la cadena pueda seguir.",
                            "Dos detalles hacen especiales las cadenas turcas. Primero, cada pieza capturada se retira en el acto, en mitad de la cadena, así que la misma casilla puede volver a cruzarse más adelante. "
                            "Segundo, la cadena puede girar 90 grados, pero no puede dar media vuelta de 180 grados para capturar en la dirección de la que viene.",
                            "Si un peón llega a la última fila durante una cadena, se convierte en dama en ese momento y, si puede, sigue la cadena como dama. "
                            "Como los peones también se mueven hacia los lados, en las damas turcas abundan las cadenas largas que barren el tablero, y la regla de la mayoría a menudo te obliga a una captura que preferirías evitar."]},
                     {'h': 'Damas brasileñas: colocación y movimiento',
                      'p': ["Las damas brasileñas usan solo las 32 casillas oscuras, con una casilla oscura en la esquina inferior izquierda de cada jugador. Cada jugador tiene 12 peones en las casillas oscuras de sus tres primeras filas.",
                            "Un peón avanza una casilla en diagonal hacia delante. Captura en diagonal tanto hacia delante como hacia atrás: salta una pieza rival vecina y cae en la casilla vacía justo detrás. "
                            "Que los peones puedan comer hacia atrás es una de las grandes diferencias con las damas que muchos aprendimos de niños.",
                            "Un peón que llega a la última fila sin capturar se convierte en dama y hace su primer movimiento de dama en el turno siguiente."]},
                     {'h': 'Damas brasileñas: dama voladora y reglas de la cadena',
                      'p': ["La dama brasileña vuela por las diagonales: recorre las casillas vacías que quiera, puede capturar una pieza rival a distancia y caer en cualquier casilla vacía más allá.",
                            "En una cadena, las piezas capturadas se quedan en el tablero hasta que termina la cadena completa. No se puede saltar dos veces la misma pieza, y esas piezas ya comidas pero aún no retiradas siguen cerrando el paso. "
                            "Por eso el orden de los saltos importa, y a veces la cadena se detiene antes porque una pieza que ya comiste está en el camino.",
                            "Un peón que pasa por la última fila en mitad de una cadena y sigue capturando no se convierte en dama; solo corona si la cadena termina en la última fila."]},
                     {'h': 'Consejos para los dos juegos',
                      'ul': ["Antes de cada jugada, busca capturas obligatorias. Como comer es obligatorio, puedes ofrecer una pieza para arrastrar una rival adonde quieras.",
                             "Cuenta la captura más larga. La regla de la mayoría decide qué captura se juega, así que revisa todos los caminos, no solo el evidente.",
                             "Mantén tus piezas unidas. Una pieza con otra propia detrás es mucho más difícil de comer.",
                             "Corre a coronar cuando el tablero se abra. En el final, una dama voladora vale por varios peones.",
                             "En las damas turcas, vigila los movimientos laterales: abren líneas que una dama rival puede usar desde lejos."]},
                     {'h': 'Damas turcas y brasileñas de un vistazo', 'ul': ['Casillas: las turcas usan las 64; las brasileñas, las 32 oscuras.', 'Piezas: en las turcas, 16 por jugador en la segunda y tercera fila; en las brasileñas, 12 en las tres primeras filas.', 'Movimiento del peón: en las turcas, una casilla adelante o a un lado; en las brasileñas, una casilla en diagonal hacia delante.', 'Captura del peón: en las turcas, hacia delante o a un lado; en las brasileñas, en diagonal hacia delante y hacia atrás.', 'Damas: en los dos juegos vuelan, en línea recta en las turcas y en diagonal en las brasileñas.', 'Piezas comidas: en las turcas se retiran al momento; en las brasileñas, al acabar la cadena.', 'Coronar en una cadena: en las turcas se corona en el acto y se sigue comiendo como dama; en las brasileñas solo se corona si la cadena termina en la última fila.'], 'p2': ['Si ya conoces las damas en diagonal, las turcas son la gran sorpresa: las piezas se bloquean en línea recta y un solo paso lateral puede abrir un pasillo de punta a punta. Si creciste con las damas turcas, las brasileñas parecen más tranquilas al principio, hasta que un peón come hacia atrás y una dama ataca desde la otra esquina.']},
                     {'h': 'Las damas en Tablelings',
                      'p': ["Tablelings tiene los dos juegos en un tablero 3D hecho a mano, con marco de nogal y casillas con incrustaciones. La carrera usa las damas turcas, una partida por encuentro, contra nueve rivales de peluche; "
                            "ganas hasta tres estrellas según cuántas piezas te queden en el tablero al ganar. En una partida rápida eliges cualquier rival desbloqueado y damas turcas o brasileñas.",
                            "Cuando una captura es obligatoria, las piezas que empiezan la captura más larga laten para que no se te escape ninguna. Las cadenas se juegan casilla a casilla y Deshacer las retrocede paso a paso. "
                            "El puzle diario te da una posición en la que cada respuesta del rival es una captura obligatoria y debes terminar con al menos dos piezas de ventaja, y la pista dibuja una buena ruta en el tablero."]}],
        'faq': [['¿Es obligatorio capturar en las damas?', 'En las damas turcas y en las brasileñas, sí. Debes comer cuando puedas y elegir el camino que come más piezas.'],
                ['¿Cómo se mueven los peones en las damas turcas?', 'Una casilla recto hacia delante o hacia un lado, nunca en diagonal ni hacia atrás. Capturan saltando una pieza que tengan delante o al lado.'],
                ['¿Los peones pueden comer hacia atrás en las damas brasileñas?', 'Sí. Solo avanzan en diagonal hacia delante, pero capturan en diagonal hacia delante y hacia atrás.'],
                ['¿Qué es una dama voladora?', 'Una dama que recorre en línea las casillas vacías que quiera y puede capturar a distancia. Los dos juegos usan damas voladoras.'],
                ['¿Cómo termina una partida de damas?', 'Pierde quien no puede mover. Son tablas si una posición se repite tres veces o pasan muchos movimientos sin capturas ni avances de peones.']]},
 'pt': {'slug': 'como-jogar-damas-turcas-e-brasileiras',
        'title': 'Como jogar damas: regras turcas e brasileiras',
        'desc': 'Aprenda duas damas clássicas: as damas turcas em todas as casas e as brasileiras na diagonal, com captura obrigatória, dama voadora e dicas.',
        'intro': "Damas não é um jogo só, é uma família. Dois dos seus membros mais conhecidos usam o mesmo tabuleiro de 8x8 e, mesmo assim, parecem jogos bem diferentes. "
                 "As damas turcas usam todas as casas e andam em linha reta; as damas brasileiras, as mais jogadas no Brasil, usam só as casas escuras e andam na diagonal. "
                 "Este guia explica primeiro as regras em comum, depois cada jogo separadamente e termina com dicas que funcionam nos dois.",
        'sections': [{'h': 'Regras comuns aos dois jogos',
                      'p': ["Dois jogadores, brancas e pretas, movem uma peça por vez. As brancas começam. Você vence quando o rival não consegue mover, seja porque não tem mais peças, seja porque todas as que restam estão bloqueadas.",
                            "Capturar é obrigatório. Se você pode tomar uma peça do rival, precisa tomar; não vale fazer um lance sem captura enquanto houver uma disponível. "
                            "Além disso, você precisa escolher a captura que toma mais peças. Para essa regra, pedras e damas valem o mesmo, uma cada. Se dois caminhos tomam o mesmo número, você escolhe qualquer um.",
                            "A captura pode continuar em cadeia: depois de pular uma peça, se a sua peça pode pular outra, ela segue na mesma vez. Numa cadeia não se toma a mesma peça duas vezes.",
                            "A partida termina empatada se a mesma posição aparecer pela terceira vez ou se passar uma longa sequência de lances sem capturas nem avanço de pedras."]},
                     {'h': 'Damas turcas: arrumação e movimento',
                      'p': ["As damas turcas usam as 64 casas, claras e escuras. Cada jogador tem 16 pedras na segunda e na terceira fileira do seu lado, e a primeira fileira fica vazia.",
                            "A pedra anda uma casa reto para a frente ou uma casa para o lado. Nunca anda na diagonal e nunca volta. "
                            "Ela captura do mesmo jeito: pula uma peça do rival que esteja logo à frente ou ao lado e para na casa vazia logo atrás. A pedra não captura para trás.",
                            "Quando uma pedra chega à última fileira, vira dama. A dama turca voa: anda quantas casas vazias quiser em linha reta, para a frente, para trás ou para os lados."]},
                     {'h': 'Damas turcas: damas e cadeias',
                      'p': ["A dama captura em linha reta mesmo com casas vazias entre ela e o alvo. Ela pula uma peça do rival e pode parar em qualquer casa vazia além dela, "
                            "desde que, se houver captura mais longa, pare numa casa que deixe a cadeia continuar.",
                            "Dois detalhes tornam as cadeias turcas especiais. Primeiro, cada peça capturada sai do tabuleiro na hora, no meio da cadeia, então a mesma casa pode ser cruzada de novo mais adiante. "
                            "Segundo, a cadeia pode virar 90 graus, mas não pode dar meia-volta de 180 graus para capturar na direção de onde acabou de vir.",
                            "Se uma pedra chega à última fileira durante a cadeia, ela vira dama na hora e, se puder, continua a cadeia como dama. "
                            "Como as pedras também andam para os lados, as damas turcas são cheias de cadeias longas que varrem o tabuleiro, e a regra da maioria muitas vezes obriga você a uma captura que preferiria evitar."]},
                     {'h': 'Damas brasileiras: arrumação e movimento',
                      'p': ["As damas brasileiras usam só as 32 casas escuras, com uma casa escura no canto inferior esquerdo de cada jogador. Cada jogador tem 12 pedras nas casas escuras das suas três primeiras fileiras.",
                            "A pedra anda uma casa na diagonal para a frente. Ela captura na diagonal tanto para a frente quanto para trás: pula uma peça vizinha do rival e para na casa vazia logo atrás. "
                            "Quem aprendeu outra versão costuma se surpreender com essa captura para trás das pedras.",
                            "A pedra que chega à última fileira sem capturar vira dama e faz seu primeiro lance de dama na vez seguinte."]},
                     {'h': 'Damas brasileiras: dama voadora e regras da cadeia',
                      'p': ["A dama brasileira voa pelas diagonais: anda quantas casas vazias quiser, pode capturar uma peça à distância e parar em qualquer casa vazia além dela.",
                            "Numa cadeia, as peças capturadas ficam no tabuleiro até a cadeia inteira terminar. Não se pula a mesma peça duas vezes, e essas peças já tomadas mas ainda não retiradas continuam bloqueando o caminho. "
                            "Por isso a ordem dos pulos importa, e às vezes a cadeia para antes porque uma peça que você já tomou está no caminho.",
                            "A pedra que passa pela última fileira no meio da cadeia e continua capturando não vira dama; ela só é promovida se a cadeia terminar na última fileira."]},
                     {'h': 'Dicas para os dois jogos',
                      'ul': ["Antes de cada lance, procure capturas obrigatórias. Como capturar é obrigatório, você pode oferecer uma peça para atrair uma peça do rival para onde quiser.",
                             "Conte a captura mais longa. A regra da maioria decide qual captura vale, então confira todos os caminhos, não só o óbvio.",
                             "Mantenha suas peças juntas. Uma peça com outra sua atrás é muito mais difícil de tomar.",
                             "Corra para fazer dama quando o tabuleiro abrir. No final, uma dama voadora vale por várias pedras.",
                             "Nas damas turcas, cuidado com os lances laterais: eles abrem linhas que uma dama rival pode usar de longe."]},
                     {'h': 'Damas turcas e brasileiras lado a lado', 'ul': ['Casas: as turcas usam as 64; as brasileiras, as 32 escuras.', 'Peças: nas turcas, 16 por jogador na segunda e terceira fileiras; nas brasileiras, 12 nas três primeiras fileiras.', 'Movimento da pedra: nas turcas, uma casa para a frente ou para o lado; nas brasileiras, uma casa na diagonal para a frente.', 'Captura da pedra: nas turcas, para a frente ou para o lado; nas brasileiras, na diagonal para a frente e para trás.', 'Damas: nos dois jogos elas voam, em linha reta nas turcas e na diagonal nas brasileiras.', 'Peças tomadas: nas turcas saem na hora; nas brasileiras, quando a cadeia termina.', 'Promoção na cadeia: nas turcas a pedra vira dama na hora e continua capturando como dama; nas brasileiras só vira dama se a cadeia terminar na última fileira.'], 'p2': ['Para quem já joga damas brasileiras, as turcas são a grande surpresa: as peças se bloqueiam em linha reta e um único passo lateral pode abrir um corredor de ponta a ponta. Para quem cresceu com as damas turcas, as brasileiras parecem mais calmas no começo, até uma pedra capturar para trás e uma dama atacar do outro canto.']},
                     {'h': 'Damas no Tablelings',
                      'p': ["O Tablelings tem os dois jogos num tabuleiro 3D feito à mão, com moldura de nogueira e casas marchetadas. A carreira usa as damas turcas, uma partida por confronto, contra nove rivais de pelúcia; "
                            "você ganha até três estrelas conforme quantas peças ainda tem no tabuleiro ao vencer. Na partida rápida você escolhe qualquer rival desbloqueado e damas turcas ou brasileiras.",
                            "Quando há captura obrigatória, as peças que começam a captura mais longa pulsam para você não perder nenhuma. As cadeias são jogadas casa a casa, e Desfazer volta passo a passo. "
                            "O quebra-cabeça diário traz uma posição em que toda resposta do rival é uma captura obrigatória e você precisa terminar com pelo menos duas peças de vantagem, e a dica desenha uma boa rota no tabuleiro."]}],
        'faq': [['Capturar é obrigatório nas damas?', 'Nas damas turcas e nas brasileiras, sim. Você precisa capturar quando puder e escolher o caminho que toma mais peças.'],
                ['Como andam as pedras nas damas turcas?', 'Uma casa reto para a frente ou para o lado, nunca na diagonal e nunca para trás. Capturam pulando uma peça à frente ou ao lado.'],
                ['As pedras capturam para trás nas damas brasileiras?', 'Sim. Elas só andam na diagonal para a frente, mas capturam na diagonal para a frente e para trás.'],
                ['O que é dama voadora?', 'Uma dama que anda em linha quantas casas vazias quiser e pode capturar à distância. Os dois jogos usam dama voadora.'],
                ['Como termina uma partida de damas?', 'Perde quem não consegue mover. É empate se uma posição se repete três vezes ou se passam muitos lances sem capturas nem avanço de pedras.']]},
}
