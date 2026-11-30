# Rehber: Flowlings (boru/enerji bulmacasi), "nasil oynanir". Dayanak: Flowlings/shared core/Board.kt, core/Gen.kt,
# ui/Levels.kt, ui/GameScreen.kt (yildiz, dokunma/uzun basma), ui/Screens.kt (Nasil oynanir, Sera), ui/FlowlingsApp.kt (gunluk),
# Hints.kt, ads/AdPolicy.kt, market_assets/listing.md.
GUIDE = {
    "id": "flowlings-how-to-play", "app": "flowlings", "date": "2026-11-30",
    "en": {
        "slug": "how-to-play-flowlings-pipe-puzzle",
        "title": "How to Play Flowlings: Pipes, Plates, Two Colours and Valves",
        "desc": "Learn how to play Flowlings, a cosy pipe puzzle: turning pipes, rotating plates, the no-leak rule, two kinds of energy, bridges, valves, hexes and stars.",
        "intro": "Flowlings is a pipe puzzle about waking up sleepy plant creatures. Energy starts at the Sun, and your job is to turn the pipes until it reaches every flower. There is no timer, so you can look at the board for as long as you like. This guide goes through the rules in the order the six gardens introduce them and shares a method that works on the harder boards.",
        "sections": [
            {"h": "The basic move", "p": [
                "Tap a pipe and it turns clockwise by one step. Press and hold it and it turns the other way, which saves taps when the shape you need is just behind the current one. The Sun and the flowers never move: only the pipes between them do. Energy flows from the Sun through every pipe whose openings meet, and you can watch it spread as you turn.",
                "Two openings connect only if both tiles point at each other. A pipe that faces an empty space, the edge of the board or the closed side of its neighbour does not pass anything on. When a flower is reached through its own opening, it wakes up."]},
            {"h": "Easy boards first, then the no-leak rule", "p": [
                "The first boards of the Meadow ask for only one thing: get energy to all the flowers. Leftover pipes may point anywhere. These boards are there to teach how connections work, and finishing them gives three stars however many taps you use.",
                "From the fourth level the rule becomes stricter. Every pipe must be part of the network, no open end may be left dripping (it is marked in red) and the pipes must not form a closed loop. This sounds like extra work, but it actually helps: since every opening needs a partner, many positions can be ruled out immediately. The first levels of some later gardens relax the rule again while a new idea is being introduced."]},
            {"h": "Coloured plates: tiles that turn together", "p": [
                "In the Gear Garden some tiles sit on a coloured plate. Tapping any of them turns all the tiles on that plate at once. Plates hold two, three or four tiles, and the same plate keeps appearing in later gardens.",
                "The trick with a plate is to find the position that satisfies all of its tiles together. Start with the tile that has the fewest possibilities, for example one in a corner, work out how many turns it needs, then check whether the others are happy with the same number. If they are not, try the next position that suits the first tile."]},
            {"h": "Two kinds of energy and bridges", "p": [
                "The Rain Greenhouse adds a second source. Gold energy comes from the Sun and blue energy from the Cloud, and each flower wants its own colour, shown in its bubble. The two colours must never meet in the same pipe, so you are building two separate networks that share one board.",
                "Later in the same garden you meet bridges. On a bridge two lines cross without mixing: one runs from top to bottom and the other from left to right. A bridge cannot be turned, so treat it as a fixed landmark and connect your pipes to it."]},
            {"h": "Hexagons, valves and ice", "ul": [
                "The Honeycomb uses hexagonal tiles. Each has six directions, so a tile can take up to six positions; holding to turn backwards is especially handy here.",
                "The Valve Garden adds arrow valves. Energy passes a valve only in the direction of the arrow, so an arrow pointing back towards the source blocks the way.",
                "The Winter Garden has icy pipes. They are frozen in place and cannot be turned, and they thaw visually when energy arrives.",
                "A few other pipes are set in stone and do not turn either. Anything that cannot move is useful information: build outwards from it."],
             "p2": ["The six gardens hold 90 levels, 15 each. Levels open one after another, and the next garden unlocks when you have solved eight levels in the previous one."]},
            {"h": "A method for difficult boards", "p": [
                "Begin at the edges. A pipe on the border cannot point outside under the strict rule, which often leaves only one possible position for straight and T-shaped pieces. Corners are even more restrictive. Once a tile is certain, look at its neighbours: they now have to accept or reject its openings.",
                "Keep working outwards from certain tiles instead of turning things at random. If two choices remain, try one and follow it until something drips or a loop appears, then go back. With two colours, solve the network that has less room first, because it limits where the other one can go."]},
            {'h': 'Common mistakes', 'ul': ['Turning the tile next to the Sun again and again. Decide the edges first; the middle follows from them.', 'Judging a pipe on its own. A position is right only when every neighbour can answer it.', 'Forgetting that a plate moves several tiles. Check all of them before you count a turn as progress.', 'Lighting a flower with the wrong colour and building on it. In two-colour gardens look at the bubble first.', 'Tapping to see what happens on a strict board. Each extra tap counts against the stars.'], 'p2': ['If a board feels stuck, look for the place where something drips. A red end tells you that this pipe or its neighbour is wrong, and following the line back usually finds the first mistaken choice. When several ends drip at once, fix the one closest to a tile that cannot move.']},
            {'h': 'What to expect from each garden', 'p': ['Think of the six gardens as one long lesson. The Meadow teaches connections and then the no-leak rule. The Gear Garden keeps that rule and asks you to plan around plates, so a single tap changes more of the board than you expect. The Rain Greenhouse is about keeping two networks apart, and the bridge is the only place where they may cross.', 'The Honeycomb changes the shape of the grid, which is why it starts gently again: six neighbours take a little getting used to. The Valve Garden asks which way the energy travels, not only whether two openings meet. The Winter Garden removes freedom, since frozen pipes stay as they are, and mixes in ideas you already know. If one level holds you up, replaying an easier one from the same garden often shows the pattern you were missing.']},
            {"h": "Stars, hints, the daily garden and the greenhouse", "p": [
                "On strict boards, stars depend on how many taps you used compared with the shortest solution. Turning pipes back and forth costs stars, so think before tapping. You can always restart a board with the reset button and replay it later for a better result.",
                "The bulb button shows where to tap and how many times. You have three free hints each day, and when they are gone a short optional video gives two more. A level solved with a hint is capped at two stars.",
                "The Garden of the Day is a new board every day, the same for everyone, with a streak for playing on consecutive days. The stars you collect wake up new plants in the Greenhouse: a daisy, a tulip and a mushroom join the first little bud. There are also 23 badges.",
                "Flowlings is free on Android and works offline. Ads are short and spaced out, none appear during your first levels, and a one-time purchase removes the between-level ads."]},
        ],
        "faq": [
            ["How do I turn a pipe the other way?", "Press and hold it. A normal tap turns it clockwise, a long press turns it back."],
            ["All my flowers are lit but the level is not finished. Why?", "On strict boards every pipe must be connected, with no dripping ends and no closed loop, and each flower needs its own colour."],
            ["Can the Sun or the flowers be turned?", "No. They stay where they are; only pipes and plates turn."],
            ["How are stars decided?", "On strict boards by the number of taps compared with the shortest solution. Using a hint caps the level at two stars."],
            ["Is there a time limit?", "No. There is no timer and there are no lives."],
        ],
    },
    "tr": {
        "slug": "flowlings-nasil-oynanir-boru-bulmacasi",
        "title": "Flowlings Nasıl Oynanır? Borular, Plakalar, İki Renk, Vana",
        "desc": "Flowlings nasıl oynanır? Boru çevirme, birlikte dönen plakalar, sızıntısız bağlantı kuralı, iki enerji, köprü, vana, altıgen karolar ve yıldızlar.",
        "intro": "Flowlings, uykulu bitki yaratıklarını uyandırmaya dayanan bir boru bulmacasıdır. Enerji Güneş'ten çıkar; senin işin boruları, enerji bütün çiçeklere ulaşana kadar çevirmek. Süre sınırı yoktur, tahtaya istediğin kadar bakabilirsin. Bu rehber kuralları altı bahçenin tanıttığı sırayla anlatıyor ve zor tahtalarda işe yarayan bir yöntem öneriyor.",
        "sections": [
            {"h": "Temel hamle", "p": [
                "Bir boruya dokunduğunda saat yönünde bir adım döner. Parmağını basılı tutarsan ters yöne döner; ihtiyacın olan duruş şimdikinin hemen gerisindeyse bu seni boş dokunuşlardan kurtarır. Güneş ve çiçekler hiç dönmez, yalnız aralarındaki borular döner. Enerji, ağızları birbirine denk gelen bütün borulardan akar ve çevirdikçe yayılışını izleyebilirsin.",
                "İki ağız ancak iki karo da birbirine bakıyorsa bağlanır. Boşluğa, tahtanın kenarına ya da komşusunun kapalı tarafına bakan bir boru hiçbir şey aktarmaz. Bir çiçeğe kendi ağzından enerji ulaştığında çiçek uyanır."]},
            {"h": "Önce kolay tahtalar, sonra sızıntısız kural", "p": [
                "Çayır'ın ilk tahtaları tek bir şey ister: bütün çiçeklere enerji ulaştır. Artan borular nereye bakarsa baksın fark etmez. Bu tahtalar bağlantının nasıl çalıştığını öğretmek içindir ve kaç kez dokunursan dokun bitirdiğinde üç yıldız alırsın.",
                "Dördüncü bölümden itibaren kural sıkılaşır. Her boru ağın parçası olmalı, açıkta kalan damlayan uç kalmamalı (kırmızıyla gösterilir) ve borular kapalı bir halka oluşturmamalıdır. Bu ek iş gibi görünür ama aslında yardımcıdır: her ağzın bir eşi olması gerektiği için pek çok duruşu baştan eleyebilirsin. Sonraki bazı bahçelerin ilk bölümlerinde, yeni bir fikir tanıtılırken kural yeniden gevşer."]},
            {"h": "Renkli plakalar: birlikte dönen karolar", "p": [
                "Dişli Bahçesi'nde bazı karolar renkli bir plakanın üstünde durur. Bunlardan herhangi birine dokunmak plakadaki bütün karoları birlikte çevirir. Plakalarda iki, üç ya da dört karo bulunur ve aynı düşünce sonraki bahçelerde de karşına çıkar.",
                "Plakanın püf noktası, bütün karolarını aynı anda memnun eden duruşu bulmaktır. En az seçeneği olan karoyla başla, örneğin köşedekiyle. Onun kaç dönüş istediğini bul, sonra diğerlerinin aynı sayıyla doğru durup durmadığına bak. Durmuyorsa ilk karoya uyan bir sonraki duruşu dene."]},
            {"h": "İki tür enerji ve köprüler", "p": [
                "Yağmur Serası ikinci bir kaynak ekler. Altın enerji Güneş'ten, mavi enerji Bulut'tan gelir ve her çiçek balonunda gösterdiği kendi rengini ister. İki renk aynı boruda buluşmamalıdır; yani aynı tahtayı paylaşan iki ayrı ağ kuruyorsun.",
                "Aynı bahçenin ilerisinde köprülerle tanışırsın. Köprüde iki hat üst üste geçer ve birbirine karışmaz: biri yukarıdan aşağıya, öteki soldan sağa akar. Köprü dönmez, bu yüzden onu sabit bir işaret gibi düşün ve borularını ona bağla."]},
            {"h": "Altıgenler, vanalar ve buz", "ul": [
                "Petek bahçesi altıgen karolar kullanır. Her karonun altı yönü olduğu için duruş sayısı artar; geri çevirmek için basılı tutmak burada özellikle işe yarar.",
                "Vana Bahçesi oklu vanaları ekler. Enerji vanadan yalnız okun gösterdiği yöne geçer; kaynağa doğru bakan bir ok yolu keser.",
                "Kış Bahçesi'nde buzlu borular vardır. Yerlerine donmuşlardır, çevrilemezler; enerji ulaşınca buzları erir.",
                "Taşa oturmuş görünen bazı borular da dönmez. Kıpırdamayan her şey değerli bir bilgidir: çözümü ondan dışarı doğru kur."],
             "p2": ["Altı bahçede 15'er bölümden toplam 90 bölüm bulunur. Bölümler sırayla açılır; önceki bahçede sekiz bölüm çözdüğünde sonraki bahçe açılır."]},
            {"h": "Zor tahtalar için bir yöntem", "p": [
                "Kenarlardan başla. Sıkı kuralda kenardaki bir boru dışarıya bakamaz; bu çoğu zaman düz ve üç ağızlı parçalara tek bir duruş bırakır. Köşeler daha da kısıtlıdır. Bir karodan emin olduğunda komşularına bak: artık onun ağızlarını ya kabul etmek ya da kapalı durmak zorundalar.",
                "Rastgele çevirmek yerine emin olduğun karolardan dışarı doğru ilerle. Geriye iki seçenek kalırsa birini dene ve bir uç damlayana ya da halka oluşana kadar takip et, sonra geri dön. İki renkli tahtalarda yeri daha dar olan ağı önce çöz, çünkü ötekinin nereden geçebileceğini o belirler."]},
            {'h': 'Sık yapılan hatalar', 'ul': ["Güneş'in yanındaki karoyu tekrar tekrar çevirmek. Önce kenarlara karar ver; ortadakiler onlardan çıkar.", 'Bir boruyu tek başına değerlendirmek. Bir duruş ancak bütün komşuları karşılık verebiliyorsa doğrudur.', 'Plakanın birkaç karoyu birden oynattığını unutmak. Bir dönüşü ilerleme saymadan önce hepsine bak.', 'Bir çiçeği yanlış renkle yakıp üstüne yol kurmak. İki renkli bahçelerde önce balona bak.', 'Sıkı kurallı tahtada ne olacağını görmek için dokunmak. Her fazla dokunuş yıldızdan düşer.'], 'p2': ['Bir tahtada tıkandığını hissedersen damlayan yeri ara. Kırmızı uç, o borunun ya da komşusunun yanlış durduğunu söyler; hattı geriye doğru takip etmek çoğu zaman ilk yanlış seçimi buldurur. Birkaç uç birden damlıyorsa, dönmeyen bir karoya en yakın olandan başla; oradaki doğru duruş daha az seçenek arasındadır ve gerisini de o belirler.']},
            {'h': 'Her bahçeden ne beklemeli?', 'p': ['Altı bahçeyi tek bir uzun ders gibi düşünebilirsin. Çayır önce bağlantıyı, sonra sızıntısız kuralı öğretir. Dişli Bahçesi aynı kuralı korur ve plakaları hesaba katmanı ister; tek bir dokunuş tahtanın beklediğinden büyük bir kısmını değiştirir. Yağmur Serası iki ağı birbirinden ayrı tutmakla ilgilidir; kesişebilecekleri tek yer köprüdür.', 'Petek ızgaranın biçimini değiştirir, bu yüzden yeniden yumuşak başlar: altı komşuya alışmak biraz zaman alır. Vana Bahçesi yalnız iki ağzın buluşup buluşmadığını değil, enerjinin hangi yöne gittiğini de sorar. Kış Bahçesi hareket özgürlüğünü azaltır, çünkü donmuş borular olduğu gibi kalır, ve daha önce öğrendiğin fikirleri bir araya getirir. Bir bölümde uzun süre kaldıysan aynı bahçenin daha kolay bir bölümünü yeniden oynamak, gözünden kaçan kalıbı çoğu zaman gösterir.', 'Acele etmene gerek yok. Süre olmadığı için tahtaya uzun uzun bakabilir, her karonun neden o duruşta olması gerektiğini kendine anlatarak ilerleyebilirsin. Bu alışkanlık büyük tahtalarda boş dokunuşları azaltır ve yıldızlarını korur.']},
            {'h': 'Yeni bir tahtada düşünme sırası', 'p': ["Yeni bir tahtayı açtığında önce Güneş'in ve çiçeklerin ağızlarının nereye baktığına bak; bunlar sabit olduğu için ilk kesin bilgilerindir. Her çiçeğin ağzının karşısındaki boru, o yöne açılmak zorundadır. Ardından dönmeyen karoları işaretle: buzlu borular, taşa oturmuş olanlar ve varsa köprüler. Onların ağızları da komşularına ne yapmaları gerektiğini söyler.", 'Bu iki adımdan sonra kenar ve köşelere geç. Birkaç karo kesinleşince tahtanın geri kalanı hızlanır, çünkü her kesin karo komşusunun seçeneklerini azaltır. Plakaları ise en sona bırakmak yerine, plakadaki karolardan biri kesinleşir kesinleşmez çevir; birkaç karoyu birden doğru yere getirmiş olursun.']},
            {"h": "Yıldızlar, ipuçları, günün bahçesi ve sera", "p": [
                "Sıkı kurallı tahtalarda yıldızlar, en kısa çözüme göre kaç kez dokunduğuna bağlıdır. Boruları ileri geri çevirmek yıldız kaybettirir, o yüzden dokunmadan önce düşün. Sıfırlama düğmesiyle tahtayı her zaman baştan alabilir, sonra yeniden oynayıp sonucunu yükseltebilirsin.",
                "Ampul düğmesi nereye kaç kez dokunacağını gösterir. Her gün üç ücretsiz ipucun vardır; bitince isteğe bağlı kısa bir video iki ipucu daha verir. İpucuyla çözülen bölüm en çok iki yıldız alır.",
                "Günün Bahçesi her gün herkese aynı gelen yeni bir tahtadır ve arka arkaya oynadığın günler seri olarak sayılır. Topladığın yıldızlar Sera'daki yeni bitkileri uyandırır: ilk tomurcuğa papatya, lale ve mantar katılır. Bir de 23 rozet vardır.",
                "Flowlings Android'de ücretsizdir ve internetsiz oynanır. Reklamlar kısa ve seyrektir, ilk bölümlerde hiç çıkmaz; tek seferlik bir satın alma bölüm arası reklamları kaldırır."]},
        ],
        "faq": [
            ["Boruyu ters yöne nasıl çeviririm?", "Basılı tut. Normal dokunuş saat yönünde, uzun basış geri çevirir."],
            ["Bütün çiçekler yandı ama bölüm bitmedi, neden?", "Sıkı kurallı tahtalarda her boru bağlı olmalı, damlayan uç ve kapalı halka kalmamalı, her çiçek de kendi rengini almalıdır."],
            ["Güneş ya da çiçekler dönüyor mu?", "Hayır. Yerlerinde sabittirler; yalnız borular ve plakalar döner."],
            ["Yıldızlar neye göre veriliyor?", "Sıkı kurallı tahtalarda en kısa çözüme göre dokunuş sayısına bakılır. İpucu kullanılan bölüm en çok iki yıldız alır."],
            ["Süre sınırı var mı?", "Hayır. Süre de can da yoktur."],
        ],
    },
    "es": {
        "slug": "como-jugar-a-flowlings-puzle-de-tuberias",
        "title": "Cómo jugar a Flowlings: tuberías, placas, colores y válvulas",
        "desc": "Aprende a jugar a Flowlings: girar tuberías, placas que giran juntas, la regla sin fugas, dos energías, puentes, válvulas, hexágonos y estrellas.",
        "intro": "Flowlings es un puzle de tuberías en el que hay que despertar a unas criaturas vegetales dormilonas. La energía sale del Sol y tu tarea es girar las tuberías hasta que llegue a todas las flores. No hay límite de tiempo, así que puedes observar el tablero cuanto quieras. Esta guía explica las reglas en el orden en que las presentan los seis jardines y propone un método para los tableros difíciles.",
        "sections": [
            {"h": "La jugada básica", "p": [
                "Al tocar una tubería, gira un paso en el sentido de las agujas del reloj. Si la mantienes pulsada, gira al revés, lo que ahorra toques cuando la posición que necesitas está justo detrás. El Sol y las flores nunca se mueven: solo giran las tuberías que hay entre ellos. La energía recorre todas las tuberías cuyas bocas coinciden y puedes ver cómo avanza mientras giras.",
                "Dos bocas se conectan únicamente si las dos fichas se apuntan entre sí. Una tubería orientada hacia un hueco, el borde del tablero o el lado cerrado de su vecina no transmite nada. Cuando la energía entra en una flor por su propia boca, la flor despierta."]},
            {"h": "Primero tableros fáciles, luego la regla sin fugas", "p": [
                "Los primeros tableros de la Pradera piden una sola cosa: llevar energía a todas las flores. Las tuberías sobrantes pueden apuntar a cualquier parte. Sirven para entender las conexiones y al terminarlos recibes tres estrellas, uses los toques que uses.",
                "A partir del cuarto nivel la regla se endurece. Todas las tuberías deben formar parte de la red, no puede quedar ningún extremo goteando (se marca en rojo) y las tuberías no deben cerrar un circuito. Parece más trabajo, pero en realidad ayuda: como cada boca necesita pareja, puedes descartar muchas posiciones desde el principio. En los primeros niveles de algunos jardines posteriores la regla vuelve a relajarse mientras se presenta una idea nueva."]},
            {"h": "Placas de colores: fichas que giran juntas", "p": [
                "En el Jardín de Engranajes algunas fichas descansan sobre una placa de color. Tocar cualquiera de ellas gira a la vez todas las de esa placa. Hay placas de dos, tres y cuatro fichas, y la misma idea reaparece en jardines posteriores.",
                "El secreto de una placa es hallar la posición que convenga a todas sus fichas. Empieza por la que tenga menos posibilidades, por ejemplo una de esquina, calcula cuántos giros necesita y comprueba si las demás quedan bien con ese mismo número. Si no, prueba la siguiente posición válida para la primera."]},
            {"h": "Dos energías y puentes", "p": [
                "El Invernadero de Lluvia añade una segunda fuente. La energía dorada viene del Sol y la azul de la Nube, y cada flor quiere su propio color, que muestra en su globo. Los dos colores nunca deben encontrarse en una tubería: estás construyendo dos redes separadas en un mismo tablero.",
                "Más adelante en ese jardín aparecen los puentes. En un puente dos líneas se cruzan sin mezclarse: una va de arriba abajo y la otra de izquierda a derecha. El puente no gira, así que tómalo como un punto fijo y conecta tus tuberías a él."]},
            {"h": "Hexágonos, válvulas y hielo", "ul": [
                "El Panal usa fichas hexagonales. Cada una tiene seis direcciones y por tanto más posiciones; mantener pulsado para girar hacia atrás resulta muy útil aquí.",
                "El Jardín de Válvulas introduce válvulas con flecha. La energía solo las atraviesa en el sentido de la flecha, así que una flecha que mire hacia la fuente corta el paso.",
                "El Jardín de Invierno tiene tuberías heladas. Están congeladas en su sitio y no giran; se descongelan cuando llega la energía.",
                "Otras pocas tuberías están fijadas en piedra y tampoco giran. Todo lo que no se mueve es una pista valiosa: construye a partir de ello."],
             "p2": ["Los seis jardines suman 90 niveles, 15 en cada uno. Se abren uno tras otro, y el jardín siguiente se desbloquea cuando has resuelto ocho niveles del anterior."]},
            {"h": "Un método para tableros difíciles", "p": [
                "Empieza por los bordes. Con la regla estricta una tubería del borde no puede apuntar hacia fuera, lo que a menudo deja una sola posición a las piezas rectas y en forma de T. Las esquinas son todavía más restrictivas. Cuando estés seguro de una ficha, mira a sus vecinas: ahora tienen que aceptar sus bocas o quedarse cerradas.",
                "Avanza desde las fichas seguras en lugar de girar al azar. Si quedan dos opciones, prueba una y síguela hasta que algo gotee o se cierre un circuito, y entonces retrocede. Con dos colores, resuelve primero la red que tenga menos espacio, porque ella limita por dónde puede pasar la otra."]},
            {'h': 'Errores frecuentes', 'ul': ['Girar una y otra vez la ficha junto al Sol. Decide primero los bordes; el centro sale de ellos.', 'Valorar una tubería por separado. Una posición solo es correcta si todas las vecinas pueden responderle.', 'Olvidar que una placa mueve varias fichas. Revísalas todas antes de dar un giro por bueno.', 'Encender una flor con el color equivocado y construir encima. En los jardines de dos colores mira primero el globo.', 'Tocar para ver qué pasa en un tablero estricto. Cada toque de más cuesta estrellas.'], 'p2': ['Si un tablero parece atascado, busca dónde gotea. Un extremo rojo indica que esa tubería o su vecina están mal, y seguir la línea hacia atrás suele revelar la primera elección equivocada. Si gotean varios extremos, empieza por el más cercano a una ficha que no se mueve.']},
            {'h': 'Qué esperar de cada jardín', 'p': ['Los seis jardines se pueden ver como una sola lección larga. La Pradera enseña las conexiones y después la regla sin fugas. El Jardín de Engranajes mantiene esa regla y te pide planificar con las placas, de modo que un toque cambia más tablero del que esperas. El Invernadero de Lluvia trata de separar dos redes, y el puente es el único sitio donde pueden cruzarse.', 'El Panal cambia la forma de la cuadrícula y por eso vuelve a empezar con calma: acostumbrarse a seis vecinas lleva un momento. El Jardín de Válvulas pregunta hacia dónde viaja la energía, no solo si dos bocas se encuentran. El Jardín de Invierno quita libertad, porque las tuberías heladas se quedan como están, y mezcla ideas que ya conoces. Si un nivel te frena, repetir uno más fácil del mismo jardín suele enseñarte el patrón que faltaba.']},
            {"h": "Estrellas, pistas, jardín del día e invernadero", "p": [
                "En los tableros estrictos las estrellas dependen de cuántos toques has usado frente a la solución más corta. Girar tuberías de un lado a otro cuesta estrellas, así que piensa antes de tocar. Siempre puedes reiniciar el tablero con su botón y repetirlo más tarde para mejorar.",
                "El botón de la bombilla muestra dónde tocar y cuántas veces. Tienes tres pistas gratis al día; cuando se acaban, un vídeo corto opcional da dos más. Un nivel resuelto con pista se queda como máximo en dos estrellas.",
                "El Jardín del Día es un tablero nuevo cada día, igual para todos, con una racha por jugar días seguidos. Las estrellas que reúnes despiertan plantas en el Invernadero: una margarita, un tulipán y una seta se unen al primer brote. También hay 23 insignias.",
                "Flowlings es gratis en Android y funciona sin conexión. Los anuncios son cortos y espaciados, no aparecen en los primeros niveles, y una compra única quita los anuncios entre niveles."]},
        ],
        "faq": [
            ["¿Cómo giro una tubería en sentido contrario?", "Mantenla pulsada. Un toque la gira como las agujas del reloj; una pulsación larga la devuelve."],
            ["Todas las flores están encendidas y el nivel no termina. ¿Por qué?", "En los tableros estrictos todas las tuberías deben estar conectadas, sin goteos ni circuitos cerrados, y cada flor necesita su color."],
            ["¿Se pueden girar el Sol o las flores?", "No. Se quedan fijos; solo giran las tuberías y las placas."],
            ["¿Cómo se dan las estrellas?", "En los tableros estrictos según los toques frente a la solución más corta. Usar una pista limita el nivel a dos estrellas."],
            ["¿Hay límite de tiempo?", "No. No hay tiempo ni vidas."],
        ],
    },
    "pt": {
        "slug": "como-jogar-flowlings-quebra-cabeca-de-canos",
        "title": "Como jogar Flowlings: canos, placas, duas cores e válvulas",
        "desc": "Aprenda a jogar Flowlings: girar canos, placas que giram juntas, a regra sem vazamentos, duas energias, pontes, válvulas, hexágonos e estrelas.",
        "intro": "Flowlings é um quebra-cabeça de canos em que você acorda criaturinhas de plantas dorminhocas. A energia sai do Sol, e a sua tarefa é girar os canos até ela chegar a todas as flores. Não há limite de tempo, então dá para observar o tabuleiro o quanto quiser. Este guia explica as regras na ordem em que os seis jardins as apresentam e sugere um método para os tabuleiros difíceis.",
        "sections": [
            {"h": "A jogada básica", "p": [
                "Ao tocar num cano, ele gira um passo no sentido horário. Se você mantiver o dedo pressionado, ele gira ao contrário, o que poupa toques quando a posição desejada está logo atrás. O Sol e as flores nunca se mexem: só os canos entre eles giram. A energia percorre todos os canos cujas bocas se encontram, e você vê o avanço enquanto gira.",
                "Duas bocas só se ligam se as duas peças apontarem uma para a outra. Um cano virado para um espaço vazio, para a borda do tabuleiro ou para o lado fechado do vizinho não passa nada adiante. Quando a energia entra numa flor pela boca dela, a flor acorda."]},
            {"h": "Primeiro tabuleiros fáceis, depois a regra sem vazamentos", "p": [
                "Os primeiros tabuleiros da Campina pedem uma coisa só: levar energia a todas as flores. Os canos que sobram podem apontar para qualquer lado. Eles servem para ensinar as ligações, e ao terminar você ganha três estrelas, seja qual for o número de toques.",
                "A partir da quarta fase a regra fica mais rígida. Todos os canos precisam fazer parte da rede, nenhuma ponta pode ficar pingando (ela aparece em vermelho) e os canos não podem formar um circuito fechado. Parece trabalho extra, mas ajuda: como cada boca precisa de um par, dá para descartar muitas posições logo de início. Nas primeiras fases de alguns jardins seguintes a regra volta a ficar leve enquanto uma ideia nova é apresentada."]},
            {"h": "Placas coloridas: peças que giram juntas", "p": [
                "No Jardim das Engrenagens algumas peças ficam sobre uma placa colorida. Tocar em qualquer uma delas gira todas as peças da placa de uma vez. Há placas com duas, três e quatro peças, e a mesma ideia volta nos jardins seguintes.",
                "O segredo da placa é achar a posição que sirva a todas as peças. Comece pela que tem menos possibilidades, por exemplo uma de canto, descubra quantos giros ela pede e veja se as outras ficam certas com o mesmo número. Se não ficarem, tente a próxima posição que serve para a primeira."]},
            {"h": "Duas energias e pontes", "p": [
                "A Estufa da Chuva acrescenta uma segunda fonte. A energia dourada vem do Sol e a azul vem da Nuvem, e cada flor quer a sua própria cor, mostrada no balão. As duas cores nunca podem se encontrar num cano: você está montando duas redes separadas no mesmo tabuleiro.",
                "Mais adiante nesse jardim aparecem as pontes. Numa ponte duas linhas se cruzam sem se misturar: uma vai de cima para baixo e a outra da esquerda para a direita. A ponte não gira, então trate-a como um ponto fixo e ligue os seus canos a ela."]},
            {"h": "Hexágonos, válvulas e gelo", "ul": [
                "O Favo usa peças hexagonais. Cada uma tem seis direções e, portanto, mais posições; segurar para girar para trás ajuda bastante aqui.",
                "O Jardim das Válvulas traz válvulas com seta. A energia só passa no sentido da seta, então uma seta voltada para a fonte corta o caminho.",
                "O Jardim de Inverno tem canos gelados. Eles estão congelados no lugar e não giram; descongelam quando a energia chega.",
                "Alguns outros canos estão presos em pedra e também não giram. Tudo o que não se move é uma pista valiosa: monte a solução a partir dali."],
             "p2": ["Os seis jardins somam 90 fases, 15 em cada. Elas abrem em sequência, e o jardim seguinte é liberado quando você resolve oito fases do anterior."]},
            {"h": "Um método para tabuleiros difíceis", "p": [
                "Comece pelas bordas. Na regra rígida um cano da borda não pode apontar para fora, o que muitas vezes deixa uma única posição para as peças retas e em T. Os cantos são ainda mais restritos. Quando tiver certeza de uma peça, olhe as vizinhas: agora elas precisam aceitar as bocas dela ou ficar fechadas.",
                "Avance a partir das peças certas em vez de girar ao acaso. Se sobrarem duas opções, tente uma e siga até algo pingar ou um circuito se fechar, e então volte. Com duas cores, resolva primeiro a rede com menos espaço, porque ela limita por onde a outra pode passar."]},
            {'h': 'Erros comuns', 'ul': ['Girar sem parar a peça ao lado do Sol. Decida primeiro as bordas; o meio vem a partir delas.', 'Avaliar um cano sozinho. Uma posição só está certa se todos os vizinhos puderem responder a ela.', 'Esquecer que uma placa mexe várias peças. Confira todas antes de contar um giro como avanço.', 'Acender uma flor com a cor errada e construir em cima. Nos jardins de duas cores, olhe primeiro o balão.', 'Tocar só para ver o que acontece num tabuleiro rígido. Cada toque a mais custa estrelas.'], 'p2': ['Se um tabuleiro parecer travado, procure onde está pingando. A ponta vermelha avisa que aquele cano ou o vizinho está errado, e seguir a linha para trás costuma revelar a primeira escolha equivocada. Quando várias pontas pingam, comece pela mais próxima de uma peça que não se move.']},
            {'h': 'O que esperar de cada jardim', 'p': ['Dá para ver os seis jardins como uma única aula longa. A Campina ensina as ligações e depois a regra sem vazamentos. O Jardim das Engrenagens mantém essa regra e pede que você planeje com as placas, de modo que um toque muda mais do tabuleiro do que se espera. A Estufa da Chuva trata de manter duas redes separadas, e a ponte é o único lugar onde elas podem se cruzar.', 'O Favo muda o formato da grade e por isso volta a começar com calma: acostumar-se a seis vizinhos leva um instante. O Jardim das Válvulas pergunta para onde a energia vai, e não só se duas bocas se encontram. O Jardim de Inverno tira liberdade, porque os canos gelados ficam como estão, e mistura ideias que você já conhece. Se uma fase segurar você, repetir uma mais fácil do mesmo jardim costuma mostrar o padrão que faltava.']},
            {"h": "Estrelas, dicas, jardim do dia e estufa", "p": [
                "Nos tabuleiros rígidos as estrelas dependem de quantos toques você usou em comparação com a solução mais curta. Ficar girando canos para lá e para cá custa estrelas, então pense antes de tocar. Dá para reiniciar o tabuleiro no botão próprio e jogar de novo mais tarde para melhorar.",
                "O botão da lâmpada mostra onde tocar e quantas vezes. Você tem três dicas grátis por dia; quando acabam, um vídeo curto opcional dá mais duas. Uma fase resolvida com dica fica no máximo com duas estrelas.",
                "O Jardim do Dia é um tabuleiro novo a cada dia, igual para todos, com uma sequência por jogar em dias seguidos. As estrelas que você junta acordam plantas na Estufa: uma margarida, uma tulipa e um cogumelo se juntam ao primeiro broto. Há também 23 emblemas.",
                "Flowlings é grátis no Android e funciona offline. Os anúncios são curtos e espaçados, não aparecem nas primeiras fases, e uma compra única remove os anúncios entre fases."]},
        ],
        "faq": [
            ["Como giro um cano no outro sentido?", "Mantenha pressionado. O toque gira no sentido horário; o toque longo volta."],
            ["Todas as flores acenderam e a fase não terminou. Por quê?", "Nos tabuleiros rígidos todos os canos precisam estar ligados, sem pontas pingando nem circuito fechado, e cada flor precisa da sua cor."],
            ["O Sol ou as flores podem girar?", "Não. Eles ficam parados; só os canos e as placas giram."],
            ["Como as estrelas são dadas?", "Nos tabuleiros rígidos, pelos toques em comparação com a solução mais curta. Usar dica limita a fase a duas estrelas."],
            ["Existe limite de tempo?", "Não. Não há tempo nem vidas."],
        ],
    },
}
