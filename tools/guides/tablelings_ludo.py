# Rehber: Kizma Birader / Ludo nasil oynanir. Dayanak: Tablelings/rules/LUDO.md (L-01..L-30, LK-xx, LL-xx; birim testli), ludo/Ludo.kt (LudoOptions: KIZMA/LUDO, 2/4 kisi),
# ludo/LudoSave.kt (LudoCareer: 1'e 1, Kizma Birader kurallari), ludo/LudoDaily.kt (L-30: bu zarlarla en cok rakip piyonu kir), ui/LudoHubScreen.kt (hizli mac: kural + 2/4 kisi),
# i18n/Dict.kt (EN/ES/PT oyun adi "Ludo", set adlari "Classic rules" / "Safe-star rules"), PROJE_NOTLARI.md. Tescilli adlar (Schmidt'in Almanca adi, ABD'deki adi) KULLANILMAZ.
GUIDE = {'id': 'tablelings-ludo',
 'app': 'tablelings',
 'date': '2026-12-13',
 'en': {'slug': 'how-to-play-ludo-rules-and-tips',
        'title': 'How to Play Ludo: Classic and Safe-Star Rules',
        'desc': 'Learn how to play Ludo: bringing pieces out with a 6, moving, capturing, the home column and two popular rule sets, with tips to win more games.',
        'intro': "Ludo is a race around a cross-shaped board for two to four players. Everyone rolls one die, moves their four pieces around the track and tries to bring them all home first, "
                 "sending rival pieces back to the start whenever they can. "
                 "Families play it in many slightly different ways, so this guide explains the common core first and then two popular rule sets side by side.",
        'sections': [{'h': 'The board and the goal',
                      'p': ["The board is a cross with a track of 52 squares running around it. Each of the four colours has a yard in one corner where its pieces wait, a start square on the track, "
                            "and a home column of five squares leading to the centre. In a two-player game the players usually take opposite colours.",
                            "Each player has four pieces. They travel clockwise once around the track, turn into their own home column at the end of the lap and finish in the centre. "
                            "No piece may enter another colour's home column. The first player to bring all four pieces home wins."]},
                     {'h': 'Rolling and moving',
                      'p': ["On your turn you roll one die and move one piece exactly that many squares. Pieces jump over other pieces, and the squares they pass are counted normally.",
                            "To finish, a piece must land exactly in the centre. If the roll would take it past the end, that piece cannot use that roll.",
                            "When you can move more than one piece, you choose which. If no piece can move, your turn passes. "
                            "A 6 is the most important number in the game: it brings a new piece out of the yard and gives you another roll."]},
                     {'h': 'Capturing',
                      'p': ["If your piece ends its move exactly on a square where a rival piece stands, it captures that piece, which goes back to its yard and has to come out again with a 6. "
                            "Passing over a rival piece does nothing; only landing exactly on it counts.",
                            "Capturing is not compulsory. Sometimes it is wiser to leave a rival piece alone and move a piece that is in danger instead.",
                            "Home columns belong to one colour only, so a piece that has turned into its home column can no longer be captured."]},
                     {'h': 'Rule set one: the classic family rules',
                      'p': ["The classic rules, the ones many families grew up with, are strict and full of captures. Each player starts with one piece already on their start square and three in the yard.",
                            "When you roll a 6 and still have pieces in the yard, you must bring a new one out. A piece standing on your own start square has to move on first, so the start square is free for the next one. "
                            "A 6 always gives another roll, and there is no limit on how many 6s in a row you may roll.",
                            "Only one piece may stand on a square, so you cannot land on your own piece. There are no safe squares at all: even a piece on its start square can be captured, for example by a rival piece coming out of its yard onto that square.",
                            "One friendly extra: if you have no piece on the track and the pieces in your home column cannot move, you may roll up to three times to get a 6."]},
                     {'h': 'Rule set two: safe stars',
                      'p': ["The second set is the one most Ludo apps use today. All four pieces start in the yard, and you need a 6 to bring one out, but bringing a piece out is a choice: you may move a piece on the track instead.",
                            "A 6 gives another roll, but a third 6 in a row is cancelled and your turn ends.",
                            "Some squares are safe. The four start squares and four star squares, eight squares after each start, protect any piece standing on them, and pieces of different colours may share them. "
                            "Your own pieces may also stack on the same square anywhere on the track, but a rival that lands on an unsafe stack sends the whole stack home.",
                            "This set rewards bold play: capturing a rival piece gives you an extra roll, and so does bringing a piece home if the game is not over yet."]},
                     {'h': 'Tips for winning at Ludo',
                      'ul': ["Get pieces out early. A piece in the yard is useless, and in the classic rules a 6 has to bring one out anyway.",
                             "Count the squares between your pieces and the rival pieces behind them. A rival one to six squares behind you can capture you with a single roll.",
                             "In the safe-star rules, rest on stars and start squares when a rival is close behind.",
                             "Do not leave a piece sitting on your start square in the classic rules: rival pieces coming out of their yards can land on it.",
                             "Spread your risk. Moving one piece far ahead while the others wait is fast, but one capture can cost you the whole lead.",
                             "Near the end, plan the exact rolls you need. A piece stuck a few squares from the centre often wastes turns."]},
                     {'h': 'The two rule sets side by side', 'ul': ['Start: classic has one piece on the board and three in the yard; safe-star has all four in the yard.', 'Rolling a 6: classic forces you to bring a piece out; safe-star lets you choose.', 'Sixes in a row: classic has no limit; safe-star cancels the third.', 'Sharing a square: classic allows one piece per square; safe-star lets your own pieces stack.', 'Safe squares: classic has none; safe-star protects starts and stars.', 'Extra rolls: classic gives one only for a 6; safe-star also gives one for a capture and for bringing a piece home.', 'Three tries: classic lets you roll up to three times for a 6 when you have nothing to move on the track.'], 'p2': ['The classic rules make for sharp, quick games in which every piece is always at risk. The safe-star rules are gentler and more tactical: you can hop from star to star and pick the right moment to run. Try both and keep the one your table enjoys most.']},
                     {'h': 'Ludo in Tablelings',
                      'p': ["Tablelings has Ludo on a 3D board with both rule sets, called Classic rules and Safe-star rules in the game. The career is one-on-one with the classic rules against nine plush rivals, "
                            "and you earn up to three stars depending on how many pieces your rival managed to bring home. In a quick match you choose the rule set and two or four players.",
                            "The die comes from a single random source that the rivals cannot see or change. When more than one piece can move, the pieces you can move glow; if only one move is possible, it is played for you. "
                            "The daily puzzle gives you a four-player position and the dice for your turn, and asks you to capture as many rival pieces as you can with them. The bulb lights up a strong move when you want a hint."]}],
        'faq': [['How do you get a piece out in Ludo?', 'You need to roll a 6. In the classic rules you must bring a piece out on a 6 if you have one in the yard; in the safe-star rules it is your choice.'],
                ['What happens when you land on another piece?', 'If you land exactly on a rival piece, it is captured and goes back to its yard. Capturing is not compulsory, and passing over a piece does nothing.'],
                ['Do you get another turn after rolling a 6?', 'Yes, in both rule sets. In the safe-star rules a third 6 in a row is cancelled and the turn ends.'],
                ['Are there safe squares in Ludo?', 'It depends on the rules. The classic family rules have none. The safe-star rules protect the four start squares and four star squares.'],
                ['Do you need an exact roll to finish?', 'Yes. A piece has to land exactly in the centre; a roll that would go past the end cannot be used by that piece.']]},
 'tr': {'slug': 'kizma-birader-nasil-oynanir-kurallar-ve-ipuclari',
        'title': 'Kızma Birader Nasıl Oynanır? Kurallar ve İpuçları',
        'desc': 'Kızma Birader nasıl oynanır: 6 ile piyon çıkarma, hamle, kırma, ev sütunu ve yıldızlı Ludo kuralları, daha çok kazandıran ipuçlarıyla birlikte.',
        'intro': "Kızma Birader, iki ile dört kişinin artı biçimli bir tahta çevresinde yarıştığı bir oyundur. Herkes tek zar atar, dört piyonunu turun çevresinde yürütür ve hepsini ilk eve sokmaya çalışır; "
                 "fırsat buldukça da rakibin piyonlarını başlangıca geri gönderir. "
                 "Aileler bu oyunu birbirinden biraz farklı kurallarla oynar. Bu rehber önce ortak temeli, sonra en yaygın iki kural setini yan yana anlatıyor.",
        'sections': [{'h': 'Tahta ve amaç',
                      'p': ["Tahta bir artı biçimindedir ve çevresinde 52 karelik bir yol döner. Dört rengin her birinin köşede piyonlarının beklediği bir yuvası, yol üstünde bir başlangıç karesi "
                            "ve ortaya giden beş karelik bir ev sütunu vardır. İki kişilik oyunda oyuncular genelde karşılıklı renkleri alır.",
                            "Her oyuncunun dört piyonu vardır. Piyonlar yolda saat yönünde bir tur atar, turun sonunda kendi ev sütununa döner ve ortada bitirir. "
                            "Hiçbir piyon başka rengin ev sütununa giremez. Dört piyonunu ilk eve sokan kazanır."]},
                     {'h': 'Zar atma ve hamle',
                      'p': ["Sıran gelince tek zar atarsın ve bir piyonu tam o kadar kare ilerletirsin. Piyonlar diğer piyonların üstünden atlar, atlanan kareler de normal sayılır.",
                            "Bitirmek için piyonun tam olarak ortaya gelmesi gerekir. Zar piyonu sonun ötesine taşıyacaksa o piyon o zarla oynanamaz.",
                            "Birden çok piyonu oynayabiliyorsan hangisini oynayacağını sen seçersin. Hiçbir piyon oynanamıyorsa sıra geçer. "
                            "Oyunun en önemli sayısı 6'dır: yuvadan yeni bir piyon çıkarır ve sana bir zar daha attırır."]},
                     {'h': 'Kırma',
                      'p': ["Piyonun hamlesini tam olarak bir rakip piyonun durduğu karede bitirirse onu kırar. Kırılan piyon yuvasına döner ve yeniden 6 ile çıkmak zorundadır. "
                            "Rakip piyonun üstünden geçmek bir şey yapmaz; yalnızca tam üstüne gelmek sayılır.",
                            "Kırmak zorunlu değildir. Bazen bir rakip piyonu rahat bırakıp tehlikedeki kendi piyonunu kaçırmak daha akıllıcadır.",
                            "Ev sütunu yalnızca o rengin piyonlarına aittir; bu yüzden ev sütununa dönmüş bir piyon artık kırılamaz."]},
                     {'h': 'Birinci kural seti: klasik Kızma Birader',
                      'p': ["Birçok ailenin bildiği klasik kurallar sıkıdır ve bol kırmalıdır. Her oyuncu bir piyonu başlangıç karesinde, üçü yuvada olarak başlar.",
                            "6 attığında yuvada piyonun varsa yeni bir piyon çıkarmak zorundasın. Başlangıç karesinde duran kendi piyonun önce yola devam etmelidir ki kare sıradaki piyona boşalsın. "
                            "6 her zaman bir zar daha attırır ve üst üste kaç tane 6 atabileceğinin sınırı yoktur.",
                            "Bir karede yalnızca bir piyon durabilir; bu yüzden kendi piyonunun üstüne gelemezsin. Güvenli kare hiç yoktur: başlangıç karesindeki piyon bile kırılabilir, örneğin yuvasından o kareye çıkan bir rakip piyonla.",
                            "Bir de dostça bir kolaylık var: yolda hiç piyonun yoksa ve ev sütunundaki piyonların ilerleyemiyorsa, 6 getirmek için üç kez zar atabilirsin."]},
                     {'h': 'İkinci kural seti: yıldızlı Ludo',
                      'p': ["İkinci set, bugün çoğu Ludo uygulamasının kullandığı kurallardır. Dört piyonun dördü de yuvada başlar ve çıkmak için 6 gerekir; ama piyon çıkarmak bir seçimdir, onun yerine yoldaki bir piyonu da oynayabilirsin.",
                            "6 yine bir zar daha attırır, ancak üst üste üçüncü 6 geçersizdir ve sıran biter.",
                            "Bazı kareler güvenlidir. Dört başlangıç karesi ve her başlangıçtan sekiz kare sonra gelen dört yıldız karesi, üstündeki piyonu korur; farklı renkler bu karelerde birlikte durabilir. "
                            "Kendi piyonların yolun her yerinde aynı karede üst üste durabilir, ama güvenli olmayan bir karedeki yığının üstüne gelen rakip bütün yığını eve yollar.",
                            "Bu set cesur oyunu ödüllendirir: rakip piyon kırmak sana bir zar daha kazandırır, oyun bitmediyse bir piyonu eve sokmak da öyle."]},
                     {'h': 'Kızma Birader için ipuçları',
                      'ul': ["Piyonlarını erken çıkar. Yuvadaki piyon işe yaramaz; klasik kurallarda zaten 6 ile çıkarmak zorundasın.",
                             "Piyonlarınla arkalarındaki rakip piyonlar arasındaki kareleri say. Bir ile altı kare arkandaki rakip seni tek zarla kırabilir.",
                             "Yıldızlı kurallarda rakip yakınındayken yıldızlarda ve başlangıç karelerinde bekle.",
                             "Klasik kurallarda başlangıç karende piyon bekletme: yuvasından çıkan rakip piyonlar oraya gelebilir.",
                             "Riski dağıt. Tek piyonu çok öne sürüp diğerlerini bekletmek hızlıdır ama tek bir kırma bütün avantajını götürebilir.",
                             "Oyunun sonunda gereken zarları önceden düşün. Ortaya birkaç kare kala takılan piyon sık sık sıra kaybettirir."]},
                     {'h': 'İki kural seti yan yana', 'ul': ['Başlangıç: klasikte bir piyon yolda, üçü yuvada; yıldızlıda dördü de yuvada.', '6 gelince: klasikte piyon çıkarmak zorunlu; yıldızlıda seçim senin.', 'Üst üste 6: klasikte sınır yok; yıldızlıda üçüncüsü geçersiz.', 'Aynı kare: klasikte bir karede tek piyon; yıldızlıda kendi piyonların üst üste durabilir.', 'Güvenli kare: klasikte yok; yıldızlıda başlangıçlar ve yıldızlar güvenli.', 'Ek zar: klasikte yalnız 6 için; yıldızlıda kırınca ve piyonu eve sokunca da.', 'Üç atış: klasikte yolda oynayacak piyonun yoksa 6 için üç kez atabilirsin.'], 'p2': ['Klasik kurallar her piyonun hep tehlikede olduğu, sert ve hızlı oyunlar çıkarır. Yıldızlı kurallar daha yumuşak ve daha taktiktir: yıldızdan yıldıza sekip koşmak için doğru anı seçebilirsin. İkisini de dene, masanın en çok sevdiğini oyna.']},
                     {'h': "Tablelings'te Kızma Birader",
                      'p': ["Tablelings'te Kızma Birader 3D bir tahtada, oyunda Kızma Birader kuralları ve Yıldızlı Ludo kuralları adıyla geçen iki setle oynanır. Kariyer, klasik kurallarla dokuz peluş rakibe karşı bire birdir; "
                            "rakibin eve sokabildiği piyon sayısına göre üç yıldıza kadar kazanırsın. Hızlı maçta kural setini ve iki ya da dört kişiyi seçersin.",
                            "Zar, rakiplerin göremediği ve değiştiremediği tek bir rastgele kaynaktan gelir. Birden çok piyon oynayabiliyorsan oynayabileceğin piyonlar parlar; tek hamle varsa senin yerine oynanır. "
                            "Günlük bulmaca dört kişilik bir konum ve bu sıranın zarlarını verir, bu zarlarla olabildiğince çok rakip piyonu kırmanı ister. İpucu istediğinde ampul güçlü bir hamleyi gösterir."]}],
        'faq': [['Kızma Birader\'de piyon nasıl çıkar?', '6 atman gerekir. Klasik kurallarda yuvada piyonun varsa 6 ile çıkarmak zorunludur; yıldızlı Ludo kurallarında seçim senindir.'],
                ['Rakip piyonun üstüne gelince ne olur?', 'Tam üstüne gelirsen rakip piyon kırılır ve yuvasına döner. Kırmak zorunlu değildir; üstünden geçmek ise bir şey yapmaz.'],
                ['6 atınca bir zar daha atılır mı?', 'İki kural setinde de evet. Yıldızlı Ludo kurallarında üst üste üçüncü 6 geçersizdir ve sıra biter.'],
                ['Kızma Birader\'de güvenli kare var mı?', 'Kurala bağlı. Klasik kurallarda hiç yoktur. Yıldızlı kurallarda dört başlangıç karesi ve dört yıldız karesi güvenlidir.'],
                ['Bitirmek için tam zar gerekir mi?', 'Evet. Piyon ortaya tam olarak gelmelidir; sonun ötesine taşıyacak zar o piyonla oynanamaz.']]},
 'es': {'slug': 'como-jugar-ludo-reglas-y-consejos',
        'title': 'Cómo jugar al Ludo: reglas clásicas y con estrellas',
        'desc': 'Aprende a jugar al Ludo: sacar fichas con un 6, mover, comer, la columna de casa y dos reglamentos populares, con consejos para ganar más partidas.',
        'intro': "El Ludo es una carrera alrededor de un tablero en forma de cruz para dos a cuatro jugadores. Cada uno tira un dado, mueve sus cuatro fichas por el recorrido e intenta llevarlas todas a casa antes que nadie, "
                 "mandando las fichas rivales de vuelta al inicio siempre que puede. "
                 "Cada familia lo juega con pequeñas diferencias, así que esta guía explica primero la base común y después dos reglamentos populares, uno al lado del otro.",
        'sections': [{'h': 'El tablero y el objetivo',
                      'p': ["El tablero es una cruz con un recorrido de 52 casillas alrededor. Cada uno de los cuatro colores tiene en una esquina un corral donde esperan sus fichas, una casilla de salida en el recorrido "
                            "y una columna de casa de cinco casillas que lleva al centro. En una partida de dos jugadores, lo normal es usar colores opuestos.",
                            "Cada jugador tiene cuatro fichas. Dan una vuelta al recorrido en el sentido de las agujas del reloj, al final de la vuelta entran en su propia columna de casa y terminan en el centro. "
                            "Ninguna ficha puede entrar en la columna de otro color. Gana quien lleva primero sus cuatro fichas a casa."]},
                     {'h': 'Tirar y mover',
                      'p': ["En tu turno tiras un dado y mueves una ficha exactamente ese número de casillas. Las fichas saltan por encima de las demás, y las casillas que pasan se cuentan con normalidad.",
                            "Para terminar, una ficha debe llegar justo al centro. Si la tirada la llevaría más allá del final, esa ficha no puede usarla.",
                            "Cuando puedes mover más de una ficha, eliges cuál. Si no puedes mover ninguna, pasas el turno. "
                            "El 6 es el número más importante del juego: saca una ficha nueva del corral y te da otra tirada."]},
                     {'h': 'Comer fichas',
                      'p': ["Si tu ficha termina su movimiento justo en la casilla de una ficha rival, se la come: la ficha rival vuelve a su corral y tiene que salir otra vez con un 6. "
                            "Pasar por encima de una ficha rival no hace nada; solo cuenta caer exactamente sobre ella.",
                            "Comer no es obligatorio. A veces es más sensato dejar tranquila una ficha rival y salvar una propia que está en peligro.",
                            "Cada columna de casa es de un solo color, así que una ficha que ya ha entrado en la suya no puede ser comida."]},
                     {'h': 'Primer reglamento: las reglas clásicas de siempre',
                      'p': ["Las reglas clásicas, las que muchas familias conocen de toda la vida, son estrictas y están llenas de capturas. Cada jugador empieza con una ficha ya en su casilla de salida y tres en el corral.",
                            "Si sacas un 6 y aún tienes fichas en el corral, estás obligado a sacar una nueva. La ficha que está en tu casilla de salida tiene que avanzar primero para dejar sitio a la siguiente. "
                            "El 6 siempre da otra tirada, y no hay límite de seises seguidos.",
                            "En cada casilla solo puede haber una ficha, así que no puedes caer sobre una tuya. No existe ninguna casilla segura: incluso una ficha en su salida puede ser comida, por ejemplo por una ficha rival que sale de su corral a esa casilla.",
                            "Hay además una ayuda amable: si no tienes fichas en el recorrido y las de tu columna de casa no pueden avanzar, puedes tirar hasta tres veces para sacar un 6."]},
                     {'h': 'Segundo reglamento: estrellas seguras',
                      'p': ["El segundo reglamento es el que usan hoy la mayoría de las apps de Ludo. Las cuatro fichas empiezan en el corral y necesitas un 6 para sacar una, pero sacarla es opcional: puedes mover una ficha del recorrido en su lugar.",
                            "El 6 también da otra tirada, pero el tercer 6 seguido se anula y tu turno termina.",
                            "Algunas casillas son seguras. Las cuatro salidas y cuatro estrellas, ocho casillas después de cada salida, protegen a las fichas que están sobre ellas, y fichas de colores distintos pueden compartirlas. "
                            "Tus propias fichas pueden apilarse en la misma casilla en cualquier punto del recorrido, pero un rival que cae sobre una pila en una casilla no segura manda toda la pila a casa.",
                            "Este reglamento premia el juego atrevido: comer una ficha rival te da una tirada extra, y llevar una ficha a casa también, si la partida no ha terminado."]},
                     {'h': 'Consejos para ganar al Ludo',
                      'ul': ["Saca fichas pronto. Una ficha en el corral no sirve de nada, y con las reglas clásicas el 6 te obliga a sacarla igualmente.",
                             "Cuenta las casillas entre tus fichas y las rivales que vienen detrás. Un rival a entre una y seis casillas puede comerte con una sola tirada.",
                             "Con las reglas de estrellas, descansa en estrellas y salidas cuando un rival te sigue de cerca.",
                             "Con las reglas clásicas, no dejes una ficha parada en tu salida: las fichas rivales que salen de su corral pueden caer en ella.",
                             "Reparte el riesgo. Adelantar mucho una ficha mientras las demás esperan es rápido, pero una sola captura te quita toda la ventaja.",
                             "Al final, piensa en las tiradas exactas que necesitas. Una ficha atascada a pocas casillas del centro suele perder turnos."]},
                     {'h': 'Los dos reglamentos, uno al lado del otro', 'ul': ['Inicio: en las clásicas hay una ficha en el recorrido y tres en el corral; con estrellas, las cuatro en el corral.', 'Al sacar un 6: en las clásicas es obligatorio sacar ficha; con estrellas, eliges tú.', 'Seises seguidos: en las clásicas no hay límite; con estrellas, el tercero se anula.', 'Compartir casilla: en las clásicas, una ficha por casilla; con estrellas, tus fichas se pueden apilar.', 'Casillas seguras: en las clásicas no hay; con estrellas, las salidas y las estrellas lo son.', 'Tiradas extra: en las clásicas solo con el 6; con estrellas, también al comer y al llevar una ficha a casa.', 'Tres intentos: en las clásicas, si no tienes nada que mover en el recorrido, puedes tirar tres veces buscando un 6.'], 'p2': ['Las reglas clásicas dan partidas rápidas y afiladas en las que cada ficha está siempre en peligro. Las de estrellas son más suaves y tácticas: puedes saltar de estrella en estrella y elegir el momento de correr. Prueba las dos y quédate con la que más guste en tu mesa.']},
                     {'h': 'El Ludo en Tablelings',
                      'p': ["Tablelings tiene Ludo en un tablero 3D con los dos reglamentos, que en el juego se llaman Reglas clásicas y Reglas con estrellas. La carrera es un uno contra uno con las reglas clásicas frente a nueve rivales de peluche, "
                            "y ganas hasta tres estrellas según cuántas fichas haya llevado a casa tu rival. En una partida rápida eliges el reglamento y dos o cuatro jugadores.",
                            "El dado sale de una única fuente aleatoria que los rivales no pueden ver ni cambiar. Cuando puedes mover más de una ficha, brillan las que puedes mover; si solo hay un movimiento posible, se juega solo. "
                            "El puzle diario te da una posición de cuatro jugadores y los dados de tu turno, y te pide comer con ellos todas las fichas rivales que puedas. La bombilla muestra una buena jugada cuando quieres una pista."]}],
        'faq': [['¿Cómo se saca una ficha en el Ludo?', 'Hace falta un 6. Con las reglas clásicas, si tienes fichas en el corral, es obligatorio sacar una con el 6; con las reglas de estrellas, es opcional.'],
                ['¿Qué pasa si caes sobre otra ficha?', 'Si caes justo sobre una ficha rival, te la comes y vuelve a su corral. Comer no es obligatorio, y pasar por encima no hace nada.'],
                ['¿Se vuelve a tirar después de un 6?', 'Sí, con los dos reglamentos. Con las reglas de estrellas, el tercer 6 seguido se anula y termina el turno.'],
                ['¿Hay casillas seguras en el Ludo?', 'Depende del reglamento. Las reglas clásicas no tienen ninguna; las de estrellas protegen las cuatro salidas y cuatro estrellas.'],
                ['¿Hace falta una tirada exacta para terminar?', 'Sí. La ficha tiene que llegar justo al centro; una tirada que la pasaría del final no sirve para esa ficha.']]},
 'pt': {'slug': 'como-jogar-ludo-regras-e-dicas',
        'title': 'Como jogar Ludo: regras clássicas e com estrelas',
        'desc': 'Aprenda a jogar Ludo: tirar peões com 6, mover, capturar, a coluna final e dois conjuntos de regras populares, com dicas para vencer mais partidas.',
        'intro': "O Ludo é uma corrida em volta de um tabuleiro em forma de cruz, para dois a quatro jogadores. Cada um lança um dado, move seus quatro peões pelo percurso e tenta levar todos para casa antes dos outros, "
                 "mandando os peões rivais de volta ao início sempre que pode. "
                 "Cada família joga com pequenas diferenças, então este guia explica primeiro a base comum e depois dois conjuntos de regras populares, lado a lado.",
        'sections': [{'h': 'O tabuleiro e o objetivo',
                      'p': ["O tabuleiro é uma cruz com um percurso de 52 casas em volta. Cada uma das quatro cores tem, num canto, uma base onde seus peões esperam, uma casa de saída no percurso "
                            "e uma coluna final de cinco casas que leva ao centro. Numa partida de dois jogadores, o normal é usar cores opostas.",
                            "Cada jogador tem quatro peões. Eles dão uma volta no percurso no sentido horário, no fim da volta entram na própria coluna final e terminam no centro. "
                            "Nenhum peão pode entrar na coluna de outra cor. Vence quem levar primeiro os quatro peões para casa."]},
                     {'h': 'Lançar e mover',
                      'p': ["Na sua vez você lança um dado e move um peão exatamente esse número de casas. Os peões pulam por cima dos outros, e as casas atravessadas contam normalmente.",
                            "Para terminar, o peão precisa chegar exatamente ao centro. Se o dado o levaria além do fim, aquele peão não pode usar esse número.",
                            "Quando você pode mover mais de um peão, escolhe qual. Se nenhum peão pode mover, a vez passa. "
                            "O 6 é o número mais importante do jogo: tira um peão novo da base e dá direito a mais um lance."]},
                     {'h': 'Capturar',
                      'p': ["Se o seu peão termina o movimento exatamente na casa de um peão rival, ele o captura: o peão rival volta para a base e precisa sair de novo com um 6. "
                            "Passar por cima de um peão rival não faz nada; só conta parar exatamente sobre ele.",
                            "Capturar não é obrigatório. Às vezes é mais esperto deixar um peão rival em paz e salvar um peão seu que está em perigo.",
                            "Cada coluna final é de uma cor só, então um peão que já entrou na sua não pode mais ser capturado."]},
                     {'h': 'Primeiro conjunto: as regras clássicas de família',
                      'p': ["As regras clássicas, as que muitas famílias conhecem desde sempre, são rígidas e cheias de capturas. Cada jogador começa com um peão já na casa de saída e três na base.",
                            "Se você tira 6 e ainda tem peões na base, é obrigado a tirar um novo. O peão parado na sua casa de saída precisa andar primeiro para liberar o lugar para o próximo. "
                            "O 6 sempre dá mais um lance, e não há limite de seis seguidos.",
                            "Só pode haver um peão por casa, então você não pode parar sobre um peão seu. Não há nenhuma casa segura: até um peão na casa de saída pode ser capturado, por exemplo por um peão rival que sai da base para aquela casa.",
                            "Há ainda uma ajuda simpática: se você não tem peões no percurso e os da coluna final não podem avançar, pode lançar até três vezes para tirar um 6."]},
                     {'h': 'Segundo conjunto: estrelas seguras',
                      'p': ["O segundo conjunto é o que a maioria dos apps de Ludo usa hoje. Os quatro peões começam na base e você precisa de um 6 para tirar um, mas tirar é opcional: você pode mover um peão do percurso no lugar.",
                            "O 6 também dá mais um lance, mas o terceiro 6 seguido é anulado e a sua vez termina.",
                            "Algumas casas são seguras. As quatro saídas e quatro estrelas, oito casas depois de cada saída, protegem os peões que estão nelas, e peões de cores diferentes podem dividi-las. "
                            "Seus próprios peões podem se empilhar na mesma casa em qualquer ponto do percurso, mas um rival que para sobre uma pilha numa casa não segura manda a pilha inteira para a base.",
                            "Esse conjunto premia a ousadia: capturar um peão rival dá um lance extra, e levar um peão para casa também, se a partida não tiver acabado."]},
                     {'h': 'Dicas para vencer no Ludo',
                      'ul': ["Tire peões cedo. Peão na base não serve para nada, e nas regras clássicas o 6 obriga você a tirá-lo de qualquer jeito.",
                             "Conte as casas entre seus peões e os rivais que vêm atrás. Um rival de uma a seis casas atrás pode capturar você com um único lance.",
                             "Nas regras com estrelas, descanse nas estrelas e nas saídas quando um rival estiver perto.",
                             "Nas regras clássicas, não deixe um peão parado na sua saída: peões rivais saindo da base podem cair nele.",
                             "Divida o risco. Avançar muito um peão enquanto os outros esperam é rápido, mas uma única captura leva toda a vantagem.",
                             "No final, planeje os números exatos de que precisa. Um peão travado a poucas casas do centro costuma perder vezes."]},
                     {'h': 'Os dois conjuntos de regras lado a lado', 'ul': ['Início: nas clássicas há um peão no percurso e três na base; com estrelas, os quatro na base.', 'Ao tirar 6: nas clássicas é obrigatório tirar um peão; com estrelas, você escolhe.', 'Seis seguidos: nas clássicas não há limite; com estrelas, o terceiro é anulado.', 'Dividir casa: nas clássicas, um peão por casa; com estrelas, seus peões podem se empilhar.', 'Casas seguras: nas clássicas não há; com estrelas, as saídas e as estrelas são seguras.', 'Lances extras: nas clássicas só com o 6; com estrelas, também ao capturar e ao levar um peão para casa.', 'Três tentativas: nas clássicas, sem nada para mover no percurso, você pode lançar três vezes atrás de um 6.'], 'p2': ['As regras clássicas rendem partidas rápidas e afiadas, em que todo peão está sempre em perigo. As regras com estrelas são mais suaves e táticas: dá para pular de estrela em estrela e escolher a hora de correr. Experimente as duas e fique com a que a sua mesa mais curtir.']},
                     {'h': 'O Ludo no Tablelings',
                      'p': ["O Tablelings tem Ludo num tabuleiro 3D com os dois conjuntos de regras, chamados no jogo de Regras clássicas e Regras com estrelas. A carreira é um contra um com as regras clássicas diante de nove rivais de pelúcia, "
                            "e você ganha até três estrelas conforme quantos peões o rival conseguiu levar para casa. Na partida rápida você escolhe as regras e dois ou quatro jogadores.",
                            "O dado vem de uma única fonte aleatória que os rivais não podem ver nem alterar. Quando você pode mover mais de um peão, os que podem andar brilham; se só há um movimento possível, ele é jogado sozinho. "
                            "O quebra-cabeça diário traz uma posição de quatro jogadores e os dados da sua vez, e pede que você capture com eles o máximo de peões rivais. A lâmpada mostra uma boa jogada quando você quer uma dica."]}],
        'faq': [['Como se tira um peão da base no Ludo?', 'É preciso tirar 6. Nas regras clássicas, se há peões na base, tirar um com o 6 é obrigatório; nas regras com estrelas, é opcional.'],
                ['O que acontece ao parar sobre outro peão?', 'Se você para exatamente sobre um peão rival, ele é capturado e volta para a base. Capturar não é obrigatório, e passar por cima não faz nada.'],
                ['Joga-se de novo depois de um 6?', 'Sim, nos dois conjuntos. Nas regras com estrelas, o terceiro 6 seguido é anulado e a vez termina.'],
                ['Existem casas seguras no Ludo?', 'Depende das regras. As regras clássicas não têm nenhuma; as regras com estrelas protegem as quatro saídas e quatro estrelas.'],
                ['Precisa de número exato para terminar?', 'Sim. O peão precisa chegar exatamente ao centro; um número que o levaria além do fim não serve para aquele peão.']]},
}
