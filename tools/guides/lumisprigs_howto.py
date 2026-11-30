# Rehber: Lumisprigs (bolumlu merge bulmacasi + Fener Gecesi), "nasil oynanir". Dayanak: Lumisprigs/shared game/Game.kt,
# game/Daily.kt, ui/Play.kt, ui/Teach.kt, ui/Theme.kt, ui/Badges.kt, market_assets/listing.md.
GUIDE = {
    "id": "lumisprigs-how-to-play", "app": "lumisprigs", "date": "2026-11-30",
    "en": {
        "slug": "how-to-play-lumisprigs-merge-puzzle",
        "title": "How to Play Lumisprigs: Merges, Chains, Helpers and Stars",
        "desc": "Learn how to play Lumisprigs, a level-based merge puzzle: placing pieces, dragging along open paths, chain reactions, obstacles, helpers and Lantern Night.",
        "intro": "Lumisprigs is a merge puzzle built from short levels. You place pieces on a small board, drag a piece onto its twin and watch it grow, while a little friend waits for a particular order. There are no timers, no lives and no energy meter, so every move can be thought through. This guide explains the rules in the order the game introduces them and adds the habits that make the later islands easier.",
        "sections": [
            {"h": "The basic move: place, then merge", "p": [
                "The tray above the board shows the next pieces. Tap an empty cell and the first piece in the tray lands there. Two identical pieces can be combined: drag one onto the other and they become a single piece of the next step. A drop becomes a bubble, a bubble becomes a puddle, and so on up the family. The small number in the corner of each piece tells you which step it is, so you do not have to remember the shapes.",
                "The rule that makes this a puzzle is the path. A piece can only travel to its twin through empty cells, moving up, down, left or right. If other pieces or obstacles wall it in, the two cannot meet, even when they are close on screen. While you drag, the open route lights up. No light means no merge.",
                "Every level gives you a fixed queue of pieces. When the queue is empty you can still merge what is on the board, but nothing new arrives. Placing a piece is therefore a decision: each one takes a cell and uses up part of your supply."]},
            {"h": "Chains: let the board work for you", "p": [
                "When a merge creates a piece and an identical piece is already touching it, the two merge on their own. If the result touches another twin, it continues. One drag can set off several merges in a row, and each link counts towards your goal and can clear obstacles around it.",
                "To build a chain, think backwards from the end. Suppose you want a piece of step three. Put a step two piece next to the cell where your next merge will finish, then make that merge. The new step two piece appears beside the old one and they combine immediately. Some orders ask for exactly this: a chain of a certain length in a single move."]},
            {"h": "The pocket, undo and getting unstuck", "p": [
                "The basket in the lower corner is your pocket. Tap it to put the next piece aside, and tap it again later to swap it back. This is the main tool for timing: keep a piece that would clutter the board now and bring it out when its twin is waiting.",
                "Each level also gives you a few undos. The game checks whether the level can still be won with the pieces you have left, and tells you when it cannot, so you are not left playing a lost board. At that point you can undo, restart, or watch an optional short video for three extra pieces chosen to match what is already on the board."]},
            {"h": "Rocks, ice, fog, vines and tunnels", "ul": [
                "Rocks block a cell. Make a merge right next to a rock and it breaks.",
                "Ice cracks on the first neighbouring merge and breaks on the second.",
                "Fog hides a cell, sometimes with a piece underneath. A merge beside it lifts the fog.",
                "A piece tangled in vines cannot move. Bring its twin onto it to set it free.",
                "Tunnels come in pairs. A dragged piece that enters one mouth comes out of the other, which opens routes that walls would otherwise close. Nothing can be placed on a tunnel mouth."],
             "p2": ["Obstacles are not only in the way. Clearing them is often the order itself: some friends ask you to remove all the rocks and ice, free every vine or lift all the fog."]},
            {"h": "Orders, rainbow pieces and the biggest items", "p": [
                "The speech bubble at the top shows what your friend wants. It may be one particular item, several of them, two different items in the same level, a cleared board or a long chain. The counter beside it shows how much is left.",
                "The last step of each family, such as a fruit basket or a crystal crown, flies off the board to your friend as soon as it is made, and the cell becomes free again. That is useful on crowded boards: finishing a family clears space.",
                "On the last island the queue can contain a rainbow piece. It does not go into an empty cell. Tap or drag it onto a piece and that piece grows by one step, which counts as a merge and can start a chain."]},
            {"h": "Pip and Puf, the two helpers", "p": [
                "Some levels let a helper act a limited number of times; the number on the helper shows how often. Pip merges two identical pieces even when there is no open path between them. Puf blows away one rock, block of ice or patch of fog. Tap the helper first, then choose the target.",
                "Helpers do not lower your star rating. Apart from the two short lessons that introduce Pip and Puf, every level can be solved without them. Treat them as insurance for a move you misjudged rather than as a required step."]},
            {"h": "Stars, islands and Lantern Night", "p": [
                "Stars depend on how many pieces you have not used when the order is complete. Finishing always gives at least one, and the result card tells you how many pieces you need to keep for three. Levels can be replayed to improve.",
                "The 120 levels are spread over six islands: Sunny Garden, Seaside, Candy Village, Snowy Mountain, Fun Fair and Sky Islands. Each level you finish for the first time adds a new decoration to the island, and completing an island brings a small celebration. A collection page keeps track of the pieces and friends you have met, and there are 40 medals.",
                "Lantern Night is the daily puzzle added in version 1.1. Everyone gets the same five by five board with three rocks and thirty pieces. There is no helper and no undo, and you play for points: merges score more when they are part of a chain, and breaking rocks and making the largest pieces adds bonuses. Only your first finished try of the day counts; later tries are practice. A new board arrives at 07:00 UTC."]},
            {"h": "Habits that help", "ul": [
                "Keep at least one clear lane through the middle of the board so pieces can reach each other.",
                "Place a piece next to an obstacle when you expect to merge there, so that the same merge also clears it.",
                "Merge low steps early. A board full of single pieces has no routes left.",
                "Look at the whole tray, not just the first piece, before choosing a cell.",
                "Use the pocket before you are in trouble; an empty pocket is an option, a full board is not."],
             "p2": ["Lumisprigs is free on Android, with a few ads, optional videos for extra help and a one-time purchase that removes the banner and between-level ads. It plays offline."]},
        ],
        "faq": [
            ["Is there a timer or an energy system?", "No. There are no timers, lives or energy, so you can think as long as you like."],
            ["Why can I not merge two identical pieces?", "A piece must reach its twin through empty cells. Free a route, or use Pip where available."],
            ["What happens when the pieces run out?", "You can still merge what is on the board, undo, restart, or take three extra pieces with an optional video."],
            ["How are the stars decided?", "By how many pieces remain unused when the order is complete."],
            ["Does Lantern Night count more than once a day?", "No. Only the first finished try is your score; the rest are practice."],
        ],
    },
    "tr": {
        "slug": "lumisprigs-nasil-oynanir-birlestirme-bulmacasi",
        "title": "Lumisprigs Nasıl Oynanır? Birleştirme, Zincir, Yardımcılar",
        "desc": "Lumisprigs nasıl oynanır? Parça yerleştirme, açık yoldan sürükleme, zincirleme birleşme, engeller, yardımcılar, yıldızlar ve günlük Fener Gecesi.",
        "intro": "Lumisprigs, kısa bölümlerden oluşan bir birleştirme bulmacasıdır. Küçük bir tahtaya parçalar koyar, bir parçayı eşinin üstüne sürükler ve büyümesini izlersin; bir yandan da küçük bir dost senden belirli bir şey bekler. Süre, can ve enerji yoktur, her hamleyi düşünerek yapabilirsin. Bu rehber kuralları oyunun tanıttığı sırayla anlatıyor ve sonraki adaları kolaylaştıran alışkanlıkları ekliyor.",
        "sections": [
            {"h": "Temel hamle: koy, sonra birleştir", "p": [
                "Tahtanın üstündeki şerit sıradaki parçaları gösterir. Boş bir göze dokunduğunda sıranın ilk parçası oraya konur. Aynı olan iki parça birleşir: birini ötekinin üstüne sürüklersin ve bir üst kademeden tek bir parça olur. Damla kabarcığa, kabarcık birikintiye dönüşür ve aile böyle büyür. Her parçanın köşesindeki küçük sayı kademesini söyler, şekilleri ezberlemen gerekmez.",
                "Oyunu bulmaca yapan kural yoldur. Bir parça eşine ancak boş gözlerden geçerek, yukarı, aşağı, sola ya da sağa giderek ulaşabilir. Başka parçalar ya da engeller onu çevrelemişse, ekranda yan yana görünseler bile buluşamazlar. Sürüklerken açık yol parlar. Işık yoksa birleşme de yoktur.",
                "Her bölüm sana sayısı belli bir parça sırası verir. Sıra bitince tahtadakileri birleştirmeye devam edebilirsin ama yeni parça gelmez. Bu yüzden her yerleştirme bir karardır: bir gözü doldurur ve elindeki malzemeden birini harcar."]},
            {"h": "Zincirler: tahtayı kendin için çalıştır", "p": [
                "Bir birleşme sonunda oluşan parçanın yanında aynısı duruyorsa ikisi kendiliğinden birleşir. Sonuç başka bir eşe değiyorsa devam eder. Tek bir sürükleme arka arkaya birkaç birleşme başlatabilir; her halka hedefine sayılır ve çevresindeki engelleri temizleyebilir.",
                "Zincir kurmak için sondan geriye düşün. Üçüncü kademeden bir parça istiyorsan, sıradaki birleşmenin biteceği gözün yanına ikinci kademeden bir parça koy ve sonra o birleşmeyi yap. Yeni oluşan ikinci kademe eskisinin yanında belirir ve hemen birleşirler. Bazı siparişler tam olarak bunu ister: tek hamlede belirli uzunlukta bir zincir."]},
            {"h": "Cep, geri alma ve takıldığında", "p": [
                "Alt köşedeki sepet cebindir. Dokunduğunda sıradaki parça kenara ayrılır, sonra tekrar dokunduğunda yer değiştirir. Zamanlamanın ana aracı budur: şimdi tahtayı kalabalıklaştıracak parçayı sakla ve eşi hazır olduğunda çıkar.",
                "Her bölümde birkaç geri alma hakkın da vardır. Oyun, elindeki parçalarla bölümün hâlâ kazanılıp kazanılamayacağını denetler ve kazanılamayacaksa söyler; kaybedilmiş bir tahtada boşuna oynamazsın. O noktada geri alabilir, baştan başlayabilir ya da isteğe bağlı kısa bir video izleyip tahtadakilere uyan üç parça alabilirsin."]},
            {"h": "Kaya, buz, sis, sarmaşık ve tünel", "ul": [
                "Kaya bir gözü kapatır. Hemen yanında birleşme yaparsan kırılır.",
                "Buz, yanındaki ilk birleşmede çatlar, ikincisinde kırılır.",
                "Sis bir gözü gizler, altında bazen bir parça vardır. Yanındaki birleşme sisi dağıtır.",
                "Sarmaşığa dolanmış parça yerinden oynamaz. Eşini üstüne getirirsen kurtulur.",
                "Tüneller çift olur. Bir ağızdan giren parça ötekinden çıkar; böylece duvarların kapattığı yollar açılır. Tünel ağzına parça konmaz."],
             "p2": ["Engeller yalnız yolunu kesmez, çoğu zaman siparişin kendisidir: bazı dostlar bütün kaya ve buzları temizlemeni, bütün sarmaşıkları çözmeni ya da sisi tamamen dağıtmanı ister."]},
            {"h": "Siparişler, gökkuşağı ve en büyük parçalar", "p": [
                "Üstteki konuşma balonu dostunun ne istediğini gösterir. Tek bir parça, aynı parçadan birkaç tane, aynı bölümde iki farklı parça, temizlenmiş bir tahta ya da uzun bir zincir olabilir. Yanındaki sayaç ne kadar kaldığını söyler.",
                "Her ailenin son kademesi, örneğin meyve sepeti ya da kristal taç, yapılır yapılmaz tahtadan kalkıp dostuna uçar ve göz yeniden boşalır. Kalabalık tahtalarda bu çok işe yarar: bir aileyi tamamlamak yer açar.",
                "Son adada sırada gökkuşağı parçası da çıkabilir. Boş göze konmaz. Bir parçanın üstüne dokunur ya da sürüklersen o parça bir kademe büyür; bu da birleşme sayılır ve zincir başlatabilir."]},
            {"h": "Yardımcılar: Pip ve Puf", "p": [
                "Bazı bölümlerde bir yardımcı sınırlı sayıda iş görür; üzerindeki sayı kaç hakkın kaldığını gösterir. Pip, aralarında açık yol olmasa da iki eşi birleştirir. Puf bir kayayı, buz kalıbını ya da sisi üfleyip yok eder. Önce yardımcıya, sonra hedefe dokunursun.",
                "Yardımcı kullanmak yıldızını düşürmez. Pip ve Puf'u tanıtan iki kısa ders dışında her bölüm yardımsız da çözülebilir. Onları zorunlu bir adım değil, yanlış hesapladığın bir hamlenin sigortası gibi gör."]},
            {"h": "Yıldızlar, adalar ve Fener Gecesi", "p": [
                "Yıldızlar, sipariş tamamlandığında kaç parçayı kullanmamış olduğuna bağlıdır. Bölümü bitirmek en az bir yıldız getirir; sonuç kartı üç yıldız için kaç parça artırman gerektiğini söyler. Bölümleri tekrar oynayıp yıldızını yükseltebilirsin.",
                "120 bölüm altı adaya dağılır: Güneşli Bahçe, Deniz Kıyısı, Şeker Köy, Karlı Dağ, Lunapark ve Gökyüzü Adaları. İlk kez bitirdiğin her bölüm adaya yeni bir süs ekler, bir ada tamamlanınca küçük bir şenlik olur. Koleksiyon sayfası gördüğün parçaları ve tanıştığın dostları tutar; 40 de madalya vardır.",
                "Fener Gecesi, 1.1 sürümüyle gelen günlük bulmacadır. Herkese aynı 5x5 tahta, üç kaya ve otuz parça gelir. Yardımcı ve geri alma yoktur, puan için oynarsın: zincirin parçası olan birleşmeler daha çok puan verir, kaya kırmak ve en büyük parçaları yapmak ek puan getirir. Günün yalnız ilk biten denemesi sayılır, sonrakiler alıştırmadır. Yeni tahta Türkiye saatiyle her sabah 10.00'da gelir."]},
            {"h": "Bir bölüme başlarken neye bakmalı?", "p": [
                "İlk parçayı koymadan önce üç şeye bak: dostunun tam olarak ne istediğine, sırada hangi parçaların olduğuna ve tahtada hangi gözlerin engellerle kapalı olduğuna. İstenen parça yüksek bir kademedeyse, onu yapmak için alt kademelerden kaç eşe ihtiyacın olacağını kabaca say. Her kademe bir öncekinden iki parça ister, bu yüzden hedef yükseldikçe harcayacağın malzeme hızla artar.",
                "Sonra birleşmelerin nerede biteceğini planla. Birleşen parça, sürüklediğin yerin değil bıraktığın eşin gözünde oluşur. Eşlerden hangisini ötekinin üstüne götürdüğün, yeni parçanın nerede duracağını, hangi engelin kırılacağını ve zincirin devam edip etmeyeceğini belirler. Emin değilsen hamleyi yap, sonuca bak ve gerekiyorsa geri al."]},
            {"h": "Takıldığın bölüme nasıl yaklaşmalı?", "p": [
                "Aynı bölümde birkaç kez takıldıysan ilk hamleleri değiştirmek çoğu zaman en çok işe yarayan şeydir. Tahtanın kaderi genellikle başta belirlenir: parçaları kenarlara mı, engellerin yanına mı koyduğun sonraki yolların açık kalıp kalmayacağını belirler. Her denemede tek bir kararı farklı ver ve sonucun nasıl değiştiğine bak.",
                "Yardımcın varsa onu en sona sakla. Yolu kapalı iki eşi birleştirmek ya da son engeli kaldırmak, bölümün başında harcanan bir haktan çok daha değerlidir. Cebindeki parçayı da unutma; bazen çözüm yeni bir parçada değil, sakladığın parçanın doğru anda çıkmasındadır. Bir bölümü tek yıldızla geçtiysen devam edebilirsin, istediğin zaman dönüp daha az parçayla yeniden çözersin."]},
            {"h": "İşe yarayan alışkanlıklar", "ul": [
                "Parçalar birbirine ulaşabilsin diye tahtanın ortasında en az bir açık koridor bırak.",
                "Bir engelin yanında birleşme yapacaksan parçayı oraya koy; aynı birleşme engeli de temizlesin.",
                "Küçük kademeleri erken birleştir. Tek parçalarla dolu tahtada yol kalmaz.",
                "Göz seçmeden önce yalnız ilk parçaya değil bütün sıraya bak.",
                "Cebi başın sıkışmadan kullan; boş cep bir seçenektir, dolu tahta değildir."],
             "p2": ["Lumisprigs Android'de ücretsizdir; az sayıda reklam, ek yardım için isteğe bağlı videolar ve alttaki ile bölüm arası reklamları kaldıran tek seferlik bir satın alma vardır. İnternetsiz oynanır."]},
        ],
        "faq": [
            ["Süre ya da enerji sınırı var mı?", "Hayır. Süre, can ve enerji yoktur; istediğin kadar düşünebilirsin."],
            ["Aynı iki parça neden birleşmiyor?", "Parça eşine boş gözlerden geçerek ulaşmalıdır. Yol aç ya da varsa Pip'i kullan."],
            ["Parçalar bitince ne olur?", "Tahtadakileri birleştirebilir, geri alabilir, baştan başlayabilir ya da isteğe bağlı videoyla üç parça alabilirsin."],
            ["Yıldızlar neye göre veriliyor?", "Sipariş bittiğinde kullanılmadan kalan parça sayısına göre."],
            ["Fener Gecesi günde birden fazla sayılır mı?", "Hayır. Yalnız ilk biten deneme puanındır, diğerleri alıştırmadır."],
        ],
    },
    "es": {
        "slug": "como-jugar-a-lumisprigs-puzle-de-fusion",
        "title": "Cómo jugar a Lumisprigs: fusiones, cadenas y ayudantes",
        "desc": "Aprende a jugar a Lumisprigs: colocar piezas, arrastrar por caminos libres, reacciones en cadena, obstáculos, ayudantes, estrellas y Noche de Faroles.",
        "intro": "Lumisprigs es un puzle de fusión dividido en niveles cortos. Colocas piezas en un tablero pequeño, arrastras una sobre su gemela y la ves crecer, mientras un amigo espera un pedido concreto. No hay tiempo, ni vidas, ni energía, así que puedes pensar cada jugada. Esta guía explica las reglas en el orden en que las presenta el juego y añade los hábitos que facilitan las islas finales.",
        "sections": [
            {"h": "La jugada básica: colocar y fusionar", "p": [
                "La bandeja situada encima del tablero muestra las próximas piezas. Toca una casilla vacía y la primera pieza cae allí. Dos piezas idénticas pueden unirse: arrastra una sobre la otra y se convierten en una sola del siguiente nivel. Una gota pasa a ser una burbuja, la burbuja un charco, y así sube la familia. El número pequeño de la esquina indica el nivel, de modo que no hace falta memorizar las formas.",
                "La regla que lo convierte en un puzle es el camino. Una pieza solo llega a su gemela pasando por casillas vacías, hacia arriba, abajo, izquierda o derecha. Si otras piezas u obstáculos la encierran, no pueden encontrarse aunque estén cerca en la pantalla. Mientras arrastras, la ruta libre se ilumina. Sin luz no hay fusión.",
                "Cada nivel te da una cantidad fija de piezas. Cuando se acaban todavía puedes fusionar lo que hay en el tablero, pero no llega nada nuevo. Por eso colocar es una decisión: ocupa una casilla y gasta parte de tus recursos."]},
            {"h": "Cadenas: que el tablero trabaje por ti", "p": [
                "Cuando una fusión crea una pieza y ya hay otra idéntica tocándola, las dos se unen solas. Si el resultado toca otra gemela, la reacción sigue. Un solo arrastre puede provocar varias fusiones seguidas, y cada eslabón cuenta para el pedido y puede despejar obstáculos cercanos.",
                "Para preparar una cadena piensa desde el final. Si quieres una pieza de nivel tres, deja una de nivel dos junto a la casilla donde terminará tu próxima fusión y luego haz esa fusión. La nueva pieza de nivel dos aparece al lado de la anterior y se unen de inmediato. Algunos pedidos piden justo eso: una cadena de cierta longitud en una sola jugada."]},
            {"h": "El bolsillo, deshacer y los atascos", "p": [
                "La cesta de la esquina inferior es tu bolsillo. Tócala para apartar la siguiente pieza y vuelve a tocarla más tarde para intercambiarla. Es la herramienta principal para controlar el momento: guarda la pieza que ahora estorbaría y sácala cuando su gemela esté lista.",
                "Cada nivel ofrece además algunas jugadas para deshacer. El juego comprueba si el nivel aún se puede ganar con las piezas que quedan y te avisa cuando no, para que no sigas en un tablero perdido. En ese momento puedes deshacer, reiniciar o ver un vídeo corto opcional que te da tres piezas elegidas según lo que ya hay en el tablero."]},
            {"h": "Rocas, hielo, niebla, enredaderas y túneles", "ul": [
                "Las rocas bloquean una casilla. Una fusión justo al lado las rompe.",
                "El hielo se agrieta con la primera fusión vecina y se rompe con la segunda.",
                "La niebla oculta una casilla, a veces con una pieza debajo. Una fusión al lado la despeja.",
                "Una pieza atrapada en enredaderas no se mueve. Lleva a su gemela encima para soltarla.",
                "Los túneles van de dos en dos. Una pieza que entra por una boca sale por la otra, y así se abren rutas que las paredes cerraban. No se puede colocar nada en la boca de un túnel."],
             "p2": ["Los obstáculos no solo estorban. Muchas veces son el propio pedido: algunos amigos quieren que quites todas las rocas y el hielo, que sueltes todas las enredaderas o que despejes toda la niebla."]},
            {"h": "Pedidos, arcoíris y las piezas más grandes", "p": [
                "El globo de arriba muestra lo que quiere tu amigo. Puede ser un objeto concreto, varios iguales, dos distintos en el mismo nivel, un tablero despejado o una cadena larga. El contador indica cuánto falta.",
                "El último nivel de cada familia, como la cesta de frutas o la corona de cristal, vuela hacia tu amigo en cuanto lo creas, y la casilla queda libre. Es muy útil en tableros llenos: completar una familia libera espacio.",
                "En la última isla puede aparecer una pieza arcoíris. No va a una casilla vacía. Tócala o arrástrala sobre una pieza y esa pieza crecerá un nivel; cuenta como fusión y puede iniciar una cadena."]},
            {"h": "Pip y Puf, los dos ayudantes", "p": [
                "Algunos niveles permiten que un ayudante actúe un número limitado de veces; la cifra que lleva indica cuántas. Pip une dos piezas idénticas aunque no haya camino libre entre ellas. Puf se lleva de un soplido una roca, un bloque de hielo o un banco de niebla. Toca primero al ayudante y después el objetivo.",
                "Usar un ayudante no baja tus estrellas. Salvo las dos lecciones cortas que presentan a Pip y Puf, todos los niveles se pueden resolver sin ellos. Considéralos un seguro para una jugada mal calculada, no un paso obligatorio."]},
            {"h": "Estrellas, islas y Noche de Faroles", "p": [
                "Las estrellas dependen de cuántas piezas no has usado cuando completas el pedido. Terminar siempre da al menos una, y la tarjeta final indica cuántas piezas debes guardar para conseguir tres. Puedes repetir niveles para mejorar.",
                "Los 120 niveles se reparten en seis islas: Jardín Soleado, Orilla del Mar, Villa Dulce, Montaña Nevada, Parque de Diversiones e Islas del Cielo. Cada nivel superado por primera vez añade una decoración a la isla, y completar una isla trae una pequeña fiesta. Una página de colección guarda las piezas y los amigos que has conocido, y hay 40 medallas.",
                "Noche de Faroles es el puzle diario que llega con la versión 1.1. Todos reciben el mismo tablero de cinco por cinco con tres rocas y treinta piezas. No hay ayudantes ni deshacer y se juega por puntos: las fusiones valen más dentro de una cadena, y romper rocas o crear las piezas más grandes suma extra. Solo cuenta tu primer intento terminado del día; los demás son práctica. El tablero nuevo llega a las 07:00 UTC."]},
            {"h": "Hábitos que ayudan", "ul": [
                "Deja al menos un pasillo libre por el centro para que las piezas puedan encontrarse.",
                "Si vas a fusionar junto a un obstáculo, coloca allí la pieza para que la misma fusión lo despeje.",
                "Une pronto los niveles bajos. Un tablero lleno de piezas sueltas se queda sin rutas.",
                "Antes de elegir casilla, mira toda la bandeja y no solo la primera pieza.",
                "Usa el bolsillo antes de tener problemas: un bolsillo vacío es una opción, un tablero lleno no."],
             "p2": ["Lumisprigs es gratis en Android, con pocos anuncios, vídeos opcionales para recibir ayuda y una compra única que quita el anuncio inferior y los anuncios entre niveles. Funciona sin conexión."]},
        ],
        "faq": [
            ["¿Hay límite de tiempo o de energía?", "No. No hay tiempo, vidas ni energía; piensa cuanto quieras."],
            ["¿Por qué no se unen dos piezas iguales?", "La pieza debe llegar a su gemela por casillas vacías. Abre un camino o usa a Pip si está disponible."],
            ["¿Qué pasa cuando se acaban las piezas?", "Puedes fusionar lo que queda, deshacer, reiniciar o recibir tres piezas con un vídeo opcional."],
            ["¿Cómo se otorgan las estrellas?", "Según las piezas que queden sin usar al completar el pedido."],
            ["¿La Noche de Faroles cuenta más de una vez al día?", "No. Solo puntúa el primer intento terminado; el resto es práctica."],
        ],
    },
    "pt": {
        "slug": "como-jogar-lumisprigs-quebra-cabeca-de-fusao",
        "title": "Como jogar Lumisprigs: junções, cadeias e ajudantes",
        "desc": "Aprenda a jogar Lumisprigs: colocar peças, arrastar por caminhos livres, reações em cadeia, obstáculos, ajudantes, estrelas e a Noite das Lanternas.",
        "intro": "Lumisprigs é um quebra-cabeça de fusão dividido em fases curtas. Você coloca peças num tabuleiro pequeno, arrasta uma até a gêmea e vê crescer, enquanto um amiguinho espera um pedido específico. Não há tempo, vidas nem energia, então dá para pensar em cada jogada. Este guia explica as regras na ordem em que o jogo as apresenta e traz os hábitos que facilitam as últimas ilhas.",
        "sections": [
            {"h": "A jogada básica: colocar e juntar", "p": [
                "A bandeja acima do tabuleiro mostra as próximas peças. Toque numa casa vazia e a primeira peça cai ali. Duas peças iguais podem se unir: arraste uma sobre a outra e elas viram uma só, do nível seguinte. A gota vira bolha, a bolha vira poça, e assim a família cresce. O número pequeno no canto indica o nível, por isso não é preciso decorar os desenhos.",
                "A regra que transforma isso em quebra-cabeça é o caminho. Uma peça só alcança a gêmea passando por casas vazias, para cima, para baixo, para a esquerda ou para a direita. Se outras peças ou obstáculos a cercam, as duas não se encontram, mesmo que pareçam perto. Enquanto você arrasta, o caminho livre se ilumina. Sem luz, não há junção.",
                "Cada fase entrega uma quantidade fixa de peças. Quando elas acabam, ainda é possível juntar o que está no tabuleiro, mas nada novo chega. Colocar uma peça é, portanto, uma decisão: ela ocupa uma casa e gasta parte do seu estoque."]},
            {"h": "Cadeias: deixe o tabuleiro trabalhar", "p": [
                "Quando uma junção cria uma peça e já existe outra igual encostada nela, as duas se unem sozinhas. Se o resultado tocar mais uma gêmea, a reação continua. Um único arraste pode provocar várias junções seguidas, e cada elo conta para o pedido e pode limpar obstáculos ao redor.",
                "Para montar uma cadeia, pense de trás para a frente. Se você quer uma peça de nível três, deixe uma de nível dois ao lado da casa onde a próxima junção vai terminar e então faça essa junção. A nova peça de nível dois aparece ao lado da antiga e elas se unem na hora. Alguns pedidos querem exatamente isso: uma cadeia de certo tamanho numa só jogada."]},
            {"h": "O bolso, desfazer e quando travar", "p": [
                "A cesta no canto inferior é o seu bolso. Toque nela para guardar a próxima peça e toque de novo mais tarde para trocar. É a principal ferramenta de tempo: guarde a peça que agora só atrapalharia e use quando a gêmea estiver pronta.",
                "Cada fase também permite desfazer algumas jogadas. O jogo verifica se ainda é possível vencer com as peças restantes e avisa quando não é, para você não continuar num tabuleiro perdido. Nesse momento dá para desfazer, recomeçar ou assistir a um vídeo curto opcional que entrega três peças escolhidas de acordo com o que já está no tabuleiro."]},
            {"h": "Pedras, gelo, névoa, cipós e túneis", "ul": [
                "Pedras bloqueiam uma casa. Uma junção bem ao lado quebra a pedra.",
                "O gelo trinca na primeira junção vizinha e quebra na segunda.",
                "A névoa esconde uma casa, às vezes com uma peça embaixo. Uma junção ao lado dissipa a névoa.",
                "Uma peça presa em cipós não se move. Leve a gêmea até ela para soltar.",
                "Os túneis vêm em pares. A peça que entra por uma boca sai pela outra, abrindo caminhos que as paredes fechavam. Nada pode ser colocado na boca de um túnel."],
             "p2": ["Os obstáculos não servem só para atrapalhar. Muitas vezes eles são o próprio pedido: alguns amigos querem que você tire todas as pedras e o gelo, solte todos os cipós ou dissipe toda a névoa."]},
            {"h": "Pedidos, arco-íris e as maiores peças", "p": [
                "O balão no alto mostra o que o amigo quer. Pode ser um item específico, vários iguais, dois diferentes na mesma fase, um tabuleiro limpo ou uma cadeia longa. O contador ao lado diz quanto falta.",
                "O último nível de cada família, como a cesta de frutas ou a coroa de cristal, voa até o amigo assim que é criado, e a casa fica livre outra vez. Isso ajuda muito em tabuleiros cheios: completar uma família abre espaço.",
                "Na última ilha pode surgir uma peça arco-íris. Ela não vai para uma casa vazia. Toque ou arraste sobre uma peça e ela cresce um nível; isso conta como junção e pode iniciar uma cadeia."]},
            {"h": "Pip e Puf, os dois ajudantes", "p": [
                "Em algumas fases um ajudante pode agir um número limitado de vezes; o número nele mostra quantas. Pip junta duas peças iguais mesmo sem caminho livre entre elas. Puf assopra para longe uma pedra, um bloco de gelo ou uma névoa. Toque primeiro no ajudante e depois no alvo.",
                "Usar um ajudante não diminui suas estrelas. Fora as duas lições curtas que apresentam Pip e Puf, todas as fases podem ser resolvidas sem eles. Pense neles como um seguro para uma jogada mal calculada, não como um passo obrigatório."]},
            {"h": "Estrelas, ilhas e a Noite das Lanternas", "p": [
                "As estrelas dependem de quantas peças você não usou quando o pedido fica pronto. Terminar sempre dá pelo menos uma, e o cartão final mostra quantas peças é preciso guardar para ganhar três. Dá para repetir fases e melhorar.",
                "As 120 fases se dividem em seis ilhas: Jardim Ensolarado, Beira-Mar, Vila Doce, Montanha Nevada, Parque de Diversões e Ilhas do Céu. Cada fase concluída pela primeira vez acrescenta um enfeite à ilha, e completar uma ilha rende uma pequena festa. Uma página de coleção guarda as peças e os amigos que você conheceu, e há 40 medalhas.",
                "A Noite das Lanternas é o desafio diário que chega com a versão 1.1. Todos recebem o mesmo tabuleiro de cinco por cinco com três pedras e trinta peças. Não há ajudantes nem desfazer, e o objetivo são os pontos: junções valem mais dentro de uma cadeia, e quebrar pedras ou criar as maiores peças dá bônus. Só vale a primeira tentativa concluída do dia; as outras são treino. O tabuleiro novo chega às 07:00 UTC."]},
            {"h": "Hábitos que ajudam", "ul": [
                "Mantenha pelo menos um corredor livre no meio do tabuleiro para as peças se alcançarem.",
                "Se for juntar ao lado de um obstáculo, coloque a peça ali para a mesma junção limpar o caminho.",
                "Una cedo os níveis baixos. Um tabuleiro cheio de peças soltas fica sem rotas.",
                "Antes de escolher a casa, olhe a bandeja inteira e não só a primeira peça.",
                "Use o bolso antes de se apertar: bolso vazio é uma opção, tabuleiro cheio não é."],
             "p2": ["Lumisprigs é grátis no Android, com poucos anúncios, vídeos opcionais para receber ajuda e uma compra única que remove o anúncio inferior e os anúncios entre fases. Funciona offline."]},
        ],
        "faq": [
            ["Existe limite de tempo ou de energia?", "Não. Não há tempo, vidas nem energia; pense o quanto quiser."],
            ["Por que duas peças iguais não se juntam?", "A peça precisa alcançar a gêmea por casas vazias. Abra um caminho ou use Pip quando disponível."],
            ["O que acontece quando as peças acabam?", "Você pode juntar o que restou, desfazer, recomeçar ou receber três peças com um vídeo opcional."],
            ["Como as estrelas são dadas?", "Pelo número de peças que sobram sem uso quando o pedido é concluído."],
            ["A Noite das Lanternas vale mais de uma vez por dia?", "Não. Só a primeira tentativa concluída conta; as outras são treino."],
        ],
    },
}
