# Rehber: Tavla nasil oynanir (Tablelings). Dayanak: Tablelings/rules/TAVLA.md (T-01..T-27, birim testli), tavla/Tavla.kt (TavlaOptions: matchTo 5,
# katmerli kapali, playOpeningDice kapali), tavla/TavlaSave.kt (TavlaCareer: 3 sayilik mac, yildiz 0->3, 1->2, 2->1), ui/TavlaHubScreen.kt (hizli mac 1/3/5/7 + katmerli),
# tavla/TavlaPuzzle.kt (gunluk toplama bulmacasi), i18n/Dict.kt (etiketler), PROJE_NOTLARI.md (katlama kupu yok, tek zar kaynagi, bot yalniz TavlaView).
GUIDE = {'id': 'tablelings-tavla',
 'app': 'tablelings',
 'date': '2026-12-13',
 'en': {'slug': 'how-to-play-backgammon-rules-for-beginners',
        'title': 'How to Play Backgammon: Rules and Tips for Beginners',
        'desc': 'Learn how to play backgammon step by step: the setup, moving with two dice, hitting, entering from the bar, bearing off, gammons and match play.',
        'intro': "Backgammon is a race for two players, decided by dice and by the choices you make with them. "
                 "This guide walks through the full rules in the order you meet them in a game, then adds the habits that win more matches. "
                 "The rules are the classic Turkish ones (tavla): no doubling cube, and matches are played to a number of points.",
        'sections': [{'h': 'The board and the starting position',
                      'p': ["The board has 24 narrow triangles called points, split into four quarters of six. Each player has 15 checkers. "
                            "You move your checkers from your 24-point down to your 1-point, and your rival moves the same way from the other side, so the two armies travel past each other.",
                            "Counting from your own side, the game starts with 2 checkers on your 24-point, 5 on your 13-point, 3 on your 8-point and 5 on your 6-point. "
                            "Your rival sets up the mirror image. Points 1 to 6 are your home board, and the goal is to bring all 15 checkers there and then take them off the board.",
                            "The strip in the middle of the board is the bar. Checkers that are hit wait there until they can come back in."]},
                     {'h': 'Starting the game and moving',
                      'p': ["Each player rolls one die and the higher number starts. If both dice match, roll again. "
                            "In the Turkish custom the winner of this roll then rolls both dice again and plays them. In international backgammon the starter plays the two opening dice instead.",
                            "On your turn you roll two dice. Each die moves one checker that many points forward. You can move two different checkers, or move one checker twice, once for each die. "
                            "A double is special: roll 4 and 4 and you play four moves of 4.",
                            "A checker may land on an empty point, on a point holding your own checkers, or on a point with a single rival checker. "
                            "It can never land on a point where your rival has two or more checkers; that point is closed. When one checker uses both dice, the point in between must also be open."]},
                     {'h': 'You must use your whole roll',
                      'p': ["Backgammon has a rule that surprises many beginners: if you can play both dice, you must play both. "
                            "With a double you must play as many of the four moves as you legally can.",
                            "If only one of the two dice can be played, you play that one. If either die could be played but not both together, you must play the larger one. "
                            "If no move is possible at all, your turn simply passes. These rules stop a player from sitting still on purpose, and they decide many endgames."]},
                     {'h': 'Hitting and entering from the bar',
                      'p': ["A point with a single checker on it is called a blot. If your checker lands exactly on a rival blot, it hits it and the hit checker goes to the bar. "
                            "Hitting costs your rival time, because that checker has to start its journey again.",
                            "A player with a checker on the bar must bring it back in before moving anything else. It enters in the opponent's home board: a 1 enters on the point farthest from the opponent's start, a 6 on the closest. "
                            "If the entry point for a die is closed, that die cannot be used to enter. If neither die can enter, the turn is lost.",
                            "This is why closed points in your home board are so strong. Every point you close makes it harder for a hit checker to come back."]},
                     {'h': 'Bearing off',
                      'p': ["Once all 15 of your checkers are in your home board, you may start bearing off, which means taking them off the board. "
                            "A die removes a checker from the matching point: a 4 takes a checker off your 4-point.",
                            "If the point for the die is empty and you still have checkers on higher points, you must use the die to move inside your home board instead. "
                            "If there are no checkers on higher points, the die takes off a checker from the highest occupied point. For example, with your highest checker on the 3-point, a roll of 5 bears it off.",
                            "If one of your checkers is hit during bearing off, you stop. It must enter and come all the way home before you continue."]},
                     {'h': 'Winning: points, gammons and matches',
                      'p': ["The first player to bear off all 15 checkers wins the game and scores 1 point. "
                            "If the loser has not borne off a single checker, it is a gammon (mars in Turkish) and the winner scores 2 points.",
                            "Some tables also play the triple gammon (katmerli mars): if the loser has borne off nothing and still has a checker on the bar or in the winner's home board, the win is worth 3. "
                            "Turkish backgammon has no doubling cube, so the score of each game comes only from how it ends.",
                            "A match is played to a target such as 3, 5 or 7 points. Points above the target still count, so a gammon can finish a match early."]},
                     {'h': 'Beginner tips that win games',
                      'ul': ["Make points, not blots. Two checkers together are safe and block your rival; a lone checker is a target.",
                             "Build your home board early. Closed points near home make every hit you land hurt far more.",
                             "Do not run all your back checkers at once. Leaving them together on a point keeps them safe while they wait.",
                             "Count the race. When there is no more contact, the player with fewer pips to go is usually ahead, so stop taking risks if you lead.",
                             "When bearing off, spread checkers across your home points so that every roll can take something off."]},
                     {'h': 'Backgammon words worth knowing', 'ul': ['Point: one of the 24 triangles on the board.', 'Made point (gate): a point holding two or more of your checkers. Your rival cannot land there.', 'Blot: a single checker alone on a point. It can be hit.', 'Bar: the middle strip where hit checkers wait to enter again.', 'Home board: your points 1 to 6, where all your checkers must be before bearing off.', 'Pip count: the total number of points your checkers still have to travel. Lower is better in a race.', 'Gammon (mars): a win before the loser has borne off any checker, worth 2 points.'], 'p2': ['Turkish players use their own words at the table: a made point is a kapı (gate), a blot is an açık pul (open checker), the bar is the kırık (broken) area, and a gammon is mars. You will hear these words in any Turkish coffeehouse where tavla is played, often together with the Persian-Turkish names of the dice numbers.']},
                     {'h': 'Playing backgammon in Tablelings',
                      'p': ["Tablelings has classic Turkish backgammon on a hand-crafted 3D walnut board, played against nine plush rivals in three venues: the Garden, the Coffeehouse and the Palace. "
                            "Career matches are played to 3 points and give up to three stars, depending on how many points the rival scored. A quick match lets you pick any rival you have unlocked, a length of 1, 3, 5 or 7 points, and whether the triple gammon counts.",
                            "Dice come from a single random source that the rivals cannot see or change, and a dice statistics screen shows how your rolls are spread. "
                            "A daily puzzle gives you a bearing-off position with one best move, a hint shows a strong move with numbered arrows, and an unfinished match is saved so you can continue later."]}],
        'faq': [['How many checkers does each player have in backgammon?', 'Fifteen. They start on four points: two on the 24-point, five on the 13-point, three on the 8-point and five on the 6-point, counted from your own side.'],
                ['What happens when you roll a double?', 'You play the number four times. A roll of 3 and 3 gives four moves of 3, which you can split between checkers.'],
                ['Do I have to use both dice?', 'Yes, if you can. If only one die can be played you play it, and if you can play either one but not both, you must play the larger.'],
                ['What is a gammon?', 'A win in which the loser has not borne off any checker. It scores 2 points instead of 1. With the triple gammon rule it can be worth 3.'],
                ['Is there a doubling cube in Turkish backgammon?', 'No. Turkish tavla is played without the doubling cube; matches are simply played to a target number of points.']]},
 'tr': {'slug': 'tavla-nasil-oynanir-kurallar-ve-ipuclari',
        'title': 'Tavla Nasıl Oynanır? Yeni Başlayanlar İçin Kurallar',
        'desc': 'Tavla nasıl oynanır, adım adım: pulların dizilişi, zarla hamle, kırma, kırık pulu sokma, pul toplama, mars ve katmerli mars.',
        'intro': "Tavla iki kişilik bir yarıştır: zar şansı getirir, hamleleri ise sen seçersin. "
                 "Bu rehber kuralları oyunda karşına çıktıkları sırayla anlatıyor, sonra daha çok maç kazandıran alışkanlıkları ekliyor. "
                 "Anlatılan kural klasik Türk tavlasıdır: katlama küpü yoktur, maç sayıyla oynanır.",
        'sections': [{'h': 'Tahta ve başlangıç dizilişi',
                      'p': ["Tavla tahtasında hane denen 24 ince üçgen vardır; tahta altışar haneli dört bölgeye ayrılır. Her oyuncunun 15 pulu bulunur. "
                            "Sen pullarını kendi sayımınla 24. haneden 1. haneye doğru yürütürsün; rakip de karşı taraftan aynısını yapar. İki ordu birbirinin yanından geçerek ilerler.",
                            "Kendi tarafından sayınca başlangıçta 24. hanede 2, 13. hanede 5, 8. hanede 3 ve 6. hanede 5 pulun durur. Rakip bunun aynadaki hâlini dizer. "
                            "1-6. haneler senin evindir. Amaç 15 pulun hepsini eve getirip sonra tahtadan toplamaktır.",
                            "Tahtanın ortasındaki şerit bardır. Kırılan pullar buraya gider ve oyuna yeniden girene kadar orada bekler."]},
                     {'h': 'Oyuna başlama ve hamle',
                      'p': ["İki oyuncu birer zar atar, büyük atan başlar. Zarlar eşit gelirse yeniden atılır. "
                            "Türkiye'de yaygın uygulamada başlayan oyuncu iki zarı yeniden atar ve onları oynar. Uluslararası tavlada ise başlayan, açılışta atılan iki zarı oynar.",
                            "Sıran gelince iki zar atarsın. Her zar, bir pulu o kadar hane ilerletir. İki zarı iki ayrı pulla oynayabilir ya da aynı pulu iki kez ilerletebilirsin. "
                            "Çift gelirse durum değişir: 4-4 atarsan dört kez 4 oynarsın.",
                            "Pul boş haneye, kendi pullarının olduğu haneye ya da rakibin tek pulunun durduğu haneye konabilir. "
                            "Rakibin iki ya da daha çok pulunun olduğu haneye ise asla konamaz; o hane kapıdır. Bir pul iki zarı birden kullanıyorsa aradaki hane de kapı olmamalıdır."]},
                     {'h': 'Zarın tamamını oynamak zorundasın',
                      'p': ["Yeni başlayanları en çok şaşırtan kural şudur: iki zarı da oynayabiliyorsan ikisini de oynamak zorundasın. "
                            "Çift geldiğinde dört hamleden oynayabildiğin kadarını oynamalısın.",
                            "Zarlardan yalnız biri oynanabiliyorsa onu oynarsın. İki zar ayrı ayrı oynanabiliyor ama ikisi birlikte oynanamıyorsa büyük zarı oynamak zorundasın. "
                            "Hiç hamle yoksa sıra rakibe geçer. Bu kurallar kimsenin bile bile yerinde saymasına izin vermez ve birçok oyunun sonunu belirler."]},
                     {'h': 'Kırma ve kırık pulu sokma',
                      'p': ["Bir hanede tek başına duran pula açık pul denir. Pulun tam olarak rakibin açık pulunun olduğu haneye gelirse onu kırar, kırılan pul bara gider. "
                            "Kırmak rakibe zaman kaybettirir, çünkü o pul yolculuğuna baştan başlamak zorundadır.",
                            "Barda pulu olan oyuncu, başka hiçbir pulu oynamadan önce kırık pulunu oyuna sokmak zorundadır. Kırık pul rakibin evine girer: 1 atınca rakibin başlangıcından en uzak haneye, 6 atınca en yakın haneye girer. "
                            "Zarın gösterdiği hane kapıysa o zarla girilemez. İki zarla da girilemiyorsa sıra geçer.",
                            "Evindeki kapıların bu kadar değerli olmasının nedeni budur: kapattığın her hane, kırdığın pulun geri dönmesini zorlaştırır."]},
                     {'h': 'Pul toplama',
                      'p': ["15 pulunun hepsi eve girince pul toplamaya, yani pulları tahtadan çıkarmaya başlayabilirsin. "
                            "Zar, kendi numarasındaki haneden bir pul toplar: 4 atınca 4. hanedeki pulu çıkarırsın.",
                            "Zarın hanesi boşsa ve daha yüksek hanelerde pulun varsa, o zarla ev içinde hamle yapmak zorundasın. "
                            "Daha yüksek hanede pul yoksa zar, pul bulunan en yüksek haneden bir pul toplar. Örneğin en yüksek pulun 3. hanedeyse 5 atınca o pulu toplarsın.",
                            "Toplama sırasında bir pulun kırılırsa toplama durur. O pul oyuna girip eve dönmeden devam edemezsin."]},
                     {'h': 'Kazanmak: sayı, mars ve katmerli mars',
                      'p': ["15 pulunu ilk toplayan oyunu kazanır ve 1 sayı alır. "
                            "Kaybeden tek bir pul bile toplamamışsa bu mars olur ve kazanan 2 sayı alır.",
                            "Bazı masalarda katmerli mars da oynanır: kaybeden hiç pul toplamamışsa ve barda ya da kazananın evinde hâlâ pulu varsa kazanç 3 sayıdır. "
                            "Türk tavlasında katlama küpü yoktur; her oyunun değeri yalnızca nasıl bittiğine bağlıdır.",
                            "Maç 3, 5 ya da 7 gibi bir hedef sayıya kadar oynanır. Hedefi aşan sayı da geçerlidir, yani bir mars maçı erken bitirebilir."]},
                     {'h': 'Yeni başlayana kazandıran ipuçları',
                      'ul': ["Açık pul değil kapı yap. Yan yana iki pul hem güvendedir hem rakibin yolunu keser.",
                             "Evini erken kur. Eve yakın kapılar, yaptığın her kırmayı çok daha etkili kılar.",
                             "Arkadaki pulların hepsini birden kaçırma. Aynı hanede birlikte beklerlerse güvende kalırlar.",
                             "Yarışı say. Temas bitince eve daha az yolu kalan genelde öndedir; öndeysen gereksiz risk alma.",
                             "Toplarken pulları ev hanelerine yay ki her zar bir şey toplayabilsin."]},
                     {'h': 'Bilinmesi gereken tavla terimleri', 'ul': ['Hane: tahtadaki 24 üçgenden her biri.', 'Kapı: iki ya da daha çok pulunun durduğu hane. Rakip oraya pul koyamaz.', 'Açık pul: bir hanede tek başına duran pul. Kırılabilir.', 'Bar (kırık): kırılan pulların yeniden girmeyi beklediği orta şerit.', 'Ev: 1-6. hanelerin; toplamaya başlamadan önce bütün pulların burada olmalıdır.', 'Pip (yol): pullarının daha gitmesi gereken toplam hane sayısı. Yarışta düşük olan öndedir.', 'Mars: kaybeden hiç pul toplamadan kazanılan oyun; 2 sayı değerindedir.'], 'p2': ["Kahvehanelerde zarlar da kendi adlarıyla söylenir: 6-6 düşeş, 5-5 dübeş, 4-4 dörtcihar, 3-3 dü se, 2-2 dubara, 1-1 hep yek, 6-5 şeş beş gibi. Bu adları bilmek zorunlu değil ama masada sık duyarsın; Tablelings'te zarın üstündeki sayılar yeter."]},
                     {'h': "Tablelings'te tavla",
                      'p': ["Tablelings'te klasik Türk tavlası, elle tasarlanmış 3D ceviz bir tahtada oynanır. Bahçe, Kahvehane ve Saray adlı üç mekânda dokuz peluş rakip seni bekler. "
                            "Kariyer maçları 3 sayılıktır ve rakibin aldığı sayıya göre üç yıldıza kadar kazandırır. Hızlı maçta açtığın herhangi bir rakibi, 1, 3, 5 ya da 7 sayılık maçı ve katmerli marsın sayılıp sayılmayacağını seçersin.",
                            "Zarlar rakiplerin göremediği ve değiştiremediği tek bir rastgele kaynaktan gelir; zar istatistikleri ekranı atışlarının dağılımını gösterir. "
                            "Günlük bulmaca tek bir en iyi hamlesi olan bir toplama konumu verir, ipucu güçlü bir hamleyi numaralı oklarla gösterir, yarım kalan maç da kaydedilir ve sonra devam edersin."]}],
        'faq': [['Tavlada her oyuncunun kaç pulu var?', 'On beş. Kendi tarafından sayınca 24. hanede 2, 13. hanede 5, 8. hanede 3 ve 6. hanede 5 pulla başlanır.'],
                ['Çift gelince ne olur?', 'O sayı dört kez oynanır. 3-3 atarsan dört kez 3 oynarsın ve bu hamleleri pullar arasında bölebilirsin.'],
                ['İki zarı da oynamak zorunlu mu?', 'Oynayabiliyorsan evet. Yalnız biri oynanabiliyorsa o oynanır; ikisi ayrı ayrı oynanabiliyor ama birlikte oynanamıyorsa büyük zar oynanır.'],
                ['Mars nedir?', 'Kaybeden oyuncunun hiç pul toplamadığı galibiyettir ve 1 yerine 2 sayı getirir. Katmerli mars kuralı açıksa 3 sayı da olabilir.'],
                ['Türk tavlasında katlama küpü var mı?', 'Hayır. Türk tavlası katlama küpü olmadan oynanır; maç yalnızca hedef sayıya kadar sürer.']]},
 'es': {'slug': 'como-jugar-al-backgammon-reglas-basicas',
        'title': 'Cómo jugar al backgammon: reglas básicas y consejos',
        'desc': 'Aprende a jugar al backgammon paso a paso: la colocación inicial, mover con dos dados, golpear, entrar desde la barra, sacar fichas y el gammon.',
        'intro': "El backgammon es una carrera para dos jugadores: los dados ponen la suerte y tú decides qué hacer con ella. "
                 "Esta guía explica las reglas completas en el orden en que aparecen durante una partida y luego añade los hábitos que hacen ganar más encuentros. "
                 "Las reglas son las clásicas turcas (tavla): sin cubo de doblar y con encuentros a un número de puntos.",
        'sections': [{'h': 'El tablero y la posición inicial',
                      'p': ["El tablero tiene 24 triángulos estrechos llamados puntos, repartidos en cuatro cuadrantes de seis. Cada jugador tiene 15 fichas. "
                            "Tú mueves tus fichas desde tu punto 24 hasta tu punto 1, y el rival hace lo mismo desde el otro lado, así que los dos ejércitos se cruzan por el camino.",
                            "Contando desde tu lado, la partida empieza con 2 fichas en tu punto 24, 5 en el 13, 3 en el 8 y 5 en el 6. El rival coloca la imagen en espejo. "
                            "Los puntos 1 a 6 son tu casa, y el objetivo es llevar allí las 15 fichas y después sacarlas del tablero.",
                            "La franja central del tablero es la barra. Las fichas golpeadas esperan allí hasta que pueden volver a entrar."]},
                     {'h': 'Empezar la partida y mover',
                      'p': ["Cada jugador tira un dado y empieza quien saca el número más alto. Si salen iguales, se vuelve a tirar. "
                            "En la costumbre turca, quien gana esa tirada vuelve a tirar los dos dados y los juega. En el backgammon internacional, en cambio, quien empieza juega los dos dados de la tirada inicial.",
                            "En tu turno tiras dos dados. Cada dado mueve una ficha ese número de puntos hacia delante. Puedes mover dos fichas distintas o la misma ficha dos veces, una por cada dado. "
                            "Los dobles son especiales: con 4 y 4 juegas cuatro movimientos de 4.",
                            "Una ficha puede caer en un punto vacío, en un punto con tus fichas o en un punto con una sola ficha rival. "
                            "Nunca puede caer en un punto donde el rival tenga dos o más fichas: ese punto está cerrado. Si una ficha usa los dos dados, el punto intermedio también debe estar abierto."]},
                     {'h': 'Tienes que usar toda la tirada',
                      'p': ["Hay una regla que sorprende a muchos principiantes: si puedes jugar los dos dados, debes jugar los dos. "
                            "Con un doble debes jugar todos los movimientos que puedas de los cuatro.",
                            "Si solo se puede jugar uno de los dos dados, juegas ese. Si se puede jugar cualquiera de los dos, pero no ambos, tienes que jugar el mayor. "
                            "Si no hay ningún movimiento posible, pierdes el turno. Estas reglas impiden quedarse quieto a propósito y deciden muchos finales."]},
                     {'h': 'Golpear y entrar desde la barra',
                      'p': ["Una ficha sola en un punto se llama ficha descubierta. Si tu ficha cae justo sobre una ficha descubierta del rival, la golpea y la manda a la barra. "
                            "Golpear le hace perder tiempo al rival, porque esa ficha tiene que empezar el viaje de nuevo.",
                            "Quien tiene una ficha en la barra debe hacerla entrar antes de mover cualquier otra. Entra en la casa del rival: un 1 entra en el punto más lejano del inicio del rival y un 6 en el más cercano. "
                            "Si el punto de entrada de un dado está cerrado, ese dado no sirve para entrar. Si no entra con ninguno, pierde el turno.",
                            "Por eso los puntos cerrados en tu casa son tan fuertes: cada punto que cierras hace más difícil que la ficha golpeada vuelva."]},
                     {'h': 'Sacar fichas',
                      'p': ["Cuando tus 15 fichas están en tu casa, puedes empezar a sacarlas del tablero. "
                            "Un dado saca una ficha del punto que coincide con él: un 4 saca una ficha de tu punto 4.",
                            "Si el punto del dado está vacío y aún tienes fichas en puntos más altos, debes usar el dado para mover dentro de tu casa. "
                            "Si no hay fichas en puntos más altos, el dado saca una ficha del punto ocupado más alto. Por ejemplo, si tu ficha más alta está en el punto 3, un 5 la saca.",
                            "Si te golpean una ficha mientras sacas, te detienes: debe entrar y volver a casa antes de seguir sacando."]},
                     {'h': 'Ganar: puntos, gammon y encuentros',
                      'p': ["El primero que saca sus 15 fichas gana la partida y suma 1 punto. "
                            "Si el perdedor no ha sacado ni una ficha, es un gammon (mars en turco) y el ganador suma 2 puntos.",
                            "En algunas mesas se juega también el backgammon triple (katmerli mars): si el perdedor no ha sacado ninguna ficha y aún tiene una en la barra o en la casa del ganador, la victoria vale 3. "
                            "El backgammon turco no tiene cubo de doblar, así que el valor de cada partida depende solo de cómo termina.",
                            "Un encuentro se juega a 3, 5 o 7 puntos, por ejemplo. Los puntos que superan el objetivo también cuentan, así que un gammon puede cerrar el encuentro antes."]},
                     {'h': 'Consejos que ganan partidas',
                      'ul': ["Forma puntos, no dejes fichas sueltas. Dos fichas juntas están a salvo y bloquean al rival.",
                             "Construye tu casa pronto. Los puntos cerrados cerca de casa hacen que cada golpe duela mucho más.",
                             "No escapes con todas las fichas de atrás a la vez. Juntas en un punto esperan seguras.",
                             "Cuenta la carrera. Cuando ya no hay contacto, suele ir por delante quien tiene menos camino; si vas ganando, no arriesgues.",
                             "Al sacar fichas, repártelas entre los puntos de tu casa para que cada dado pueda sacar algo."]},
                     {'h': 'Palabras del backgammon que conviene conocer', 'ul': ['Punto: cada uno de los 24 triángulos del tablero.', 'Punto hecho: un punto con dos o más fichas tuyas. El rival no puede caer ahí.', 'Ficha descubierta: una ficha sola en un punto. Puede ser golpeada.', 'Barra: la franja central donde esperan las fichas golpeadas para volver a entrar.', 'Casa: tus puntos 1 a 6, donde deben estar todas tus fichas antes de empezar a sacarlas.', 'Cuenta de pips: el total de puntos que aún deben recorrer tus fichas. En una carrera, menos es mejor.', 'Gammon (mars): una victoria antes de que el perdedor saque ninguna ficha; vale 2 puntos.'], 'p2': ['En Turquía, los jugadores usan sus propias palabras: el punto hecho es una kapı (puerta), la ficha descubierta es un açık pul (ficha abierta) y el gammon se llama mars. En los cafés donde se juega a la tavla también se nombran las tiradas con nombres tradicionales, como düşeş para el doble seis.']},
                     {'h': 'El backgammon en Tablelings',
                      'p': ["Tablelings tiene backgammon turco clásico en un tablero de nogal en 3D hecho a mano, contra nueve rivales de peluche repartidos en tres lugares: el Jardín, el Café y el Palacio. "
                            "Los encuentros de la carrera son a 3 puntos y dan hasta tres estrellas según los puntos que haya hecho el rival. En una partida rápida eliges cualquier rival desbloqueado, la duración (1, 3, 5 o 7 puntos) y si cuenta el backgammon triple.",
                            "Los dados salen de una única fuente aleatoria que los rivales no pueden ver ni cambiar, y una pantalla de estadísticas muestra cómo se reparten tus tiradas. "
                            "El puzle diario te da una posición de sacar fichas con una sola jugada mejor, la pista dibuja una buena jugada con flechas numeradas y el encuentro sin terminar se guarda para seguir después."]}],
        'faq': [['¿Cuántas fichas tiene cada jugador?', 'Quince. Empiezan en cuatro puntos: dos en el 24, cinco en el 13, tres en el 8 y cinco en el 6, contando desde tu lado.'],
                ['¿Qué pasa si saco un doble?', 'Juegas ese número cuatro veces. Con 3 y 3 tienes cuatro movimientos de 3 que puedes repartir entre fichas.'],
                ['¿Es obligatorio usar los dos dados?', 'Sí, si puedes. Si solo se puede jugar uno, juegas ese, y si puedes jugar cualquiera pero no los dos, debes jugar el mayor.'],
                ['¿Qué es un gammon?', 'Una victoria en la que el perdedor no ha sacado ninguna ficha. Vale 2 puntos en lugar de 1 y, con la regla del backgammon triple, puede valer 3.'],
                ['¿El backgammon turco usa cubo de doblar?', 'No. La tavla turca se juega sin cubo de doblar; los encuentros simplemente se juegan a un número de puntos.']]},
 'pt': {'slug': 'como-jogar-gamao-regras-para-iniciantes',
        'title': 'Como jogar gamão: regras e dicas para iniciantes',
        'desc': 'Aprenda a jogar gamão passo a passo: a posição inicial, mover com dois dados, capturar, entrar pela barra, retirar as peças e o gammon.',
        'intro': "O gamão é uma corrida para dois jogadores: os dados trazem a sorte e você decide o que fazer com ela. "
                 "Este guia explica as regras completas na ordem em que aparecem numa partida e depois mostra os hábitos que fazem ganhar mais confrontos. "
                 "As regras são as clássicas turcas (tavla): sem cubo de dobra, com confrontos jogados até um número de pontos.",
        'sections': [{'h': 'O tabuleiro e a posição inicial',
                      'p': ["O tabuleiro tem 24 triângulos estreitos chamados casas, divididos em quatro quadrantes de seis. Cada jogador tem 15 peças. "
                            "Você move suas peças da sua casa 24 até a sua casa 1, e o rival faz o mesmo do outro lado, então os dois exércitos se cruzam no caminho.",
                            "Contando do seu lado, o jogo começa com 2 peças na sua casa 24, 5 na 13, 3 na 8 e 5 na 6. O rival monta a imagem espelhada. "
                            "As casas 1 a 6 são o seu campo interno, e o objetivo é levar as 15 peças até lá e depois retirá-las do tabuleiro.",
                            "A faixa no meio do tabuleiro é a barra. Peças capturadas esperam ali até poderem voltar ao jogo."]},
                     {'h': 'Começar a partida e mover',
                      'p': ["Cada jogador lança um dado e começa quem tirar o número maior. Se der empate, lança-se de novo. "
                            "No costume turco, quem vence essa disputa lança os dois dados outra vez e joga com eles. No gamão internacional, quem começa joga os dois dados da disputa inicial.",
                            "Na sua vez você lança dois dados. Cada dado move uma peça esse número de casas para a frente. Você pode mover duas peças diferentes ou a mesma peça duas vezes, uma por dado. "
                            "Os duplos são especiais: com 4 e 4 você faz quatro movimentos de 4.",
                            "Uma peça pode parar numa casa vazia, numa casa com suas peças ou numa casa com uma única peça do rival. "
                            "Nunca pode parar numa casa onde o rival tem duas ou mais peças: essa casa está fechada. Se uma peça usa os dois dados, a casa do meio também precisa estar aberta."]},
                     {'h': 'Você precisa usar a jogada inteira',
                      'p': ["Uma regra surpreende muitos iniciantes: se você pode jogar os dois dados, é obrigado a jogar os dois. "
                            "Com um duplo, você deve jogar quantos dos quatro movimentos forem possíveis.",
                            "Se só um dos dados pode ser jogado, você joga esse. Se qualquer um dos dois pode ser jogado, mas não os dois juntos, você deve jogar o maior. "
                            "Se nenhum movimento é possível, a vez passa. Essas regras impedem que alguém fique parado de propósito e decidem muitos finais."]},
                     {'h': 'Capturar e entrar pela barra',
                      'p': ["Uma peça sozinha numa casa fica descoberta. Se a sua peça para exatamente numa peça descoberta do rival, ela a captura e a peça vai para a barra. "
                            "Capturar faz o rival perder tempo, porque aquela peça precisa recomeçar a viagem.",
                            "Quem tem peça na barra precisa fazê-la entrar antes de mover qualquer outra. Ela entra no campo interno do rival: um 1 entra na casa mais distante do início do rival, um 6 na mais próxima. "
                            "Se a casa de entrada de um dado está fechada, esse dado não serve para entrar. Se nenhum dos dois entra, a vez é perdida.",
                            "É por isso que casas fechadas no seu campo interno valem tanto: cada casa fechada dificulta a volta da peça capturada."]},
                     {'h': 'Retirar as peças',
                      'p': ["Quando as suas 15 peças estão no seu campo interno, você pode começar a retirá-las do tabuleiro. "
                            "Um dado retira uma peça da casa correspondente: um 4 retira uma peça da sua casa 4.",
                            "Se a casa do dado está vazia e ainda há peças em casas mais altas, você deve usar o dado para mover dentro do campo interno. "
                            "Se não há peças em casas mais altas, o dado retira uma peça da casa ocupada mais alta. Por exemplo, com a peça mais alta na casa 3, um 5 a retira.",
                            "Se uma peça sua for capturada durante a retirada, você para: ela precisa entrar e voltar ao campo interno antes de continuar."]},
                     {'h': 'Vencer: pontos, gammon e confrontos',
                      'p': ["O primeiro a retirar as 15 peças vence a partida e marca 1 ponto. "
                            "Se o perdedor não retirou nenhuma peça, é um gammon (mars em turco) e o vencedor marca 2 pontos.",
                            "Algumas mesas jogam também o gamão triplo (katmerli mars): se o perdedor não retirou nada e ainda tem peça na barra ou no campo do vencedor, a vitória vale 3. "
                            "O gamão turco não tem cubo de dobra, então o valor de cada partida depende só de como ela termina.",
                            "Um confronto é jogado até 3, 5 ou 7 pontos, por exemplo. Pontos acima do alvo também valem, então um gammon pode encerrar o confronto mais cedo."]},
                     {'h': 'Dicas que ganham partidas',
                      'ul': ["Faça casas, não deixe peças soltas. Duas peças juntas ficam seguras e bloqueiam o rival.",
                             "Monte seu campo interno cedo. Casas fechadas perto de casa tornam cada captura muito mais forte.",
                             "Não fuja com todas as peças de trás ao mesmo tempo. Juntas numa casa, elas esperam em segurança.",
                             "Conte a corrida. Quando não há mais contato, quem tem menos caminho costuma estar na frente; se você lidera, evite riscos.",
                             "Ao retirar, espalhe as peças pelas casas do campo interno para que todo dado retire alguma coisa."]},
                     {'h': 'Palavras do gamão que vale a pena saber', 'ul': ['Casa: cada um dos 24 triângulos do tabuleiro.', 'Casa feita (porta): uma casa com duas ou mais peças suas. O rival não pode parar ali.', 'Peça descoberta: uma peça sozinha numa casa. Pode ser capturada.', 'Barra: a faixa do meio onde as peças capturadas esperam para entrar de novo.', 'Campo interno: as suas casas 1 a 6, onde todas as peças precisam estar antes da retirada.', 'Contagem de pips: o total de casas que suas peças ainda precisam andar. Na corrida, menos é melhor.', 'Gammon (mars): uma vitória antes de o perdedor retirar qualquer peça; vale 2 pontos.'], 'p2': ['Na Turquia, os jogadores usam palavras próprias: a casa feita é uma kapı (porta), a peça descoberta é um açık pul (peça aberta) e o gammon se chama mars. Nos cafés onde se joga tavla, as jogadas também têm nomes tradicionais, como düşeş para o duplo seis.']},
                     {'h': 'O gamão no Tablelings',
                      'p': ["O Tablelings tem gamão turco clássico num tabuleiro de nogueira em 3D feito à mão, contra nove rivais de pelúcia em três lugares: o Jardim, o Café e o Palácio. "
                            "Os confrontos da carreira vão até 3 pontos e dão até três estrelas conforme os pontos que o rival fez. Na partida rápida você escolhe qualquer rival desbloqueado, a duração (1, 3, 5 ou 7 pontos) e se o gamão triplo conta.",
                            "Os dados vêm de uma única fonte aleatória que os rivais não podem ver nem alterar, e uma tela de estatísticas mostra como suas jogadas se distribuem. "
                            "O quebra-cabeça diário traz uma posição de retirada com uma única melhor jogada, a dica desenha uma boa jogada com setas numeradas e o confronto inacabado fica salvo para continuar depois."]}],
        'faq': [['Quantas peças cada jogador tem no gamão?', 'Quinze. Elas começam em quatro casas: duas na 24, cinco na 13, três na 8 e cinco na 6, contando do seu lado.'],
                ['O que acontece quando sai um duplo?', 'Você joga o número quatro vezes. Com 3 e 3 são quatro movimentos de 3, que podem ser divididos entre as peças.'],
                ['É obrigatório usar os dois dados?', 'Sim, se for possível. Se só um pode ser jogado, joga-se esse; se qualquer um pode, mas não os dois, joga-se o maior.'],
                ['O que é um gammon?', 'Uma vitória em que o perdedor não retirou nenhuma peça. Vale 2 pontos em vez de 1 e, com a regra do gamão triplo, pode valer 3.'],
                ['O gamão turco usa cubo de dobra?', 'Não. A tavla turca é jogada sem cubo de dobra; os confrontos vão simplesmente até um número de pontos.']]},
}
