# Yazi: gunluk bulmaca liderlik skoru (yildiz x 1000 + hiz payi) ve oyuncunun skoru hic gormemesi hatasi. Kaynak: Pinlings/shared/.../ui/LaneScreen.kt (dsc, ResultCard), Core.kt (Progress.dailyScore/setDailyScore), LaneGame.kt (puzzleSeconds, paused), app/.../games/PlayGamesHub.kt (submit), Pinlings/PROJE_NOTLARI.md (Liderlik tablolari).
POST = {
    "tags": ["game-design", "algorithms"],
    "id": "daily-puzzle-leaderboard-score-stars-first", "app": "pinlings", "date": "2026-12-13",
    "en": {
        "slug": "how-to-score-a-daily-puzzle-leaderboard-stars-then-speed",
        "title": "How Do You Score a Daily Puzzle Leaderboard? Stars, Then Speed",
        "desc": "How to score a daily puzzle leaderboard: stars first, speed only as a tiebreak, one best score per day, and why the player must always see the number.",
        "intro": "A daily puzzle is the same for everyone, so a leaderboard is the natural next step. But a leaderboard takes one number, and a puzzle result is usually more than one thing. Here is the rule we chose for the daily bowling puzzle in Pinlings, why it works, and the mistake we made first: the player could not see the number at all.",
        "sections": [
            {"h": "The problem: a leaderboard wants one number", "p": [
                "A daily puzzle in Pinlings shows a pattern of standing pins and a limited number of throws. You clear the pins and earn one, two or three stars, depending on how few throws you used. That is a fine result for a player. It is a poor input for a leaderboard.",
                "Play Games leaderboards accept a single integer per player, and a larger number ranks higher. Three stars is the same for every player who solved it perfectly, so the board would be one long tie. We needed a second ingredient to separate people, and we needed to fold both into one integer.",
                "The obvious second ingredient is time. Time is already measured, it is easy to explain, and it creates a reason to play again. The design question is how much weight each part gets."]},
            {"h": "The rule we chose: stars first, speed second", "p": [
                "The score is the number of stars times 1000, plus 999 minus the number of seconds it took to solve the puzzle. The speed part can never go below zero, so a very slow solve simply earns no bonus.",
                "That gives a clean ordering. Three stars always lands between 3000 and 3999, two stars between 2000 and 2999, one star between 1000 and 1999. The speed bonus is at most 999, so it can never be large enough to lift a result into the next group. The slowest three-star solve still beats the fastest two-star solve.",
                "A three-star solve in 11 seconds scores 3988, which is the kind of number you see on the board. A three-star solve in 40 seconds scores 3959. Two stars in 5 seconds scores 2994, still below the slowest perfect clear."]},
            {"h": "Why not rank by time alone, or mix the two", "p": [
                "Time alone rewards the wrong thing. In a puzzle about clearing every pin with as few throws as possible, the quickest way to finish is often to throw carelessly and accept a one-star result. A board that ranks that player first sends a clear message that thinking is for losers.",
                "A blended formula, such as stars multiplied by something divided by time, hides the trade. Players cannot tell whether a better time is worth a worse result, and nobody can explain a number like 3.274 in one sentence.",
                "Packing two values into digit groups keeps the rule readable. The thousands digit is quality. The last three digits are speed. You can read a score off the board and see both parts at a glance. It also needs no extra storage or any server logic: the app computes one integer and sends it."]},
            {"h": "Fair timing: the paused clock", "p": [
                "Timing a puzzle only works if the clock measures play and not life. The time that counts comes from the game's own clock, which advances only while the game is running. When you open the pause menu, the clock stops, so answering a message or reading the help pages does not cost you points.",
                "That is a design choice and also a promise to the player: you will not be punished for being interrupted. A tiebreak that punished interruptions would reward the people who play in the quietest rooms, not the people who play best.",
                "One caveat: it is the game's clock, not the wall clock. We did not build a tamper-proof timer. As with any score that is sent by the app itself, a determined person can send a number the game did not earn, so we see the board as a friendly challenge."]},
            {"h": "Keep the best score of the day, never the last one", "p": [
                "Players retry. A daily puzzle that you can replay needs a rule for what the board remembers, and the only fair answer is the best result. In the game, a new score replaces the stored one only if it is higher, and the stored value belongs to a specific day. A worse attempt never pulls your entry down, and a new day starts fresh.",
                "This also makes sending the score safe to repeat. The app can submit the best score of the day every time it syncs, and sending the same number twice changes nothing. There is no queue of results to reconcile and nothing to go wrong if a submission is lost: the next one carries the same value.",
                "Puzzles from the numbered pack have no score at all. They give stars only, because the pack is a path to walk once and not a race. A separate board holds the longest daily streak, which is a different kind of achievement and deserves its own list. For the same reason the streak is merged in the cloud by taking the larger value."]},
            {"h": "The mistake: the player never saw the number", "p": [
                "Here is the honest part. After the first release, I played the daily puzzle five or six times, reached three stars and opened the leaderboard. It showed 3988. In the game itself the result screen had shown only the stars. I had no idea where the number came from, whether it was good, or what to do to improve it.",
                "A score that decides your rank but is invisible during play is a bad deal. Players cannot learn the rule, cannot tell a better run from a worse one, and cannot trust a board they cannot explain. The rule itself was fine. The interface hid it.",
                "The fix was small. The result card for the daily puzzle now shows the score and the time in seconds, then either a New best line or the best score of today, and a single sentence at the bottom: stars first, then speed. It is written in all four languages of the game. Nothing about the formula changed, but now the number has a meaning on the screen where you earn it."]},
            {"h": "What to take from this", "ul": [
                "Let the primary result decide the group and let speed only break ties. A bonus capped below the group size keeps the order honest.",
                "Pack both values into one integer when the board accepts one number, and keep it readable.",
                "Count play time, not interruption time, and say so.",
                "Store the best result per day and make submissions repeatable.",
                "If a number decides a ranking, show it where the player earns it, and explain the rule in one short line."], "p2": [
                "Pinlings is a bowling game with characters, and the daily puzzle is a small part of it. It is available on Google Play if you want to see the result card for yourself. If you are curious how the same puzzle can be identical on every phone without a server, our earlier article on daily puzzles without a server explains that side."]},
        ],
        "faq": [
            ["How is the daily puzzle score calculated in Pinlings?", "Stars times 1000, plus 999 minus the seconds it took, with the speed part never below zero. Stars always outweigh speed."],
            ["Does pausing the game count against my time?", "No. The time comes from the game's own clock, which stops while the pause menu is open."],
            ["What happens if I play the daily puzzle again with a worse result?", "Nothing. The game keeps the best score of the day, and a worse attempt does not lower it."],
            ["Do the numbered puzzles also have a score?", "No. They give stars only. A separate leaderboard tracks the longest daily streak."],
        ],
    },
    "tr": {
        "slug": "gunluk-bulmaca-liderlik-tablosu-skoru-once-yildiz-sonra-hiz",
        "title": "Günlük Bulmaca Liderlik Skoru: Önce Yıldız, Sonra Hız",
        "desc": "Günlük bulmaca liderlik tablosu için skor tasarımı: önce yıldız, eşitlikte hız, günün en iyi skoru ve oyuncunun sayıyı neden her zaman görmesi gerektiği.",
        "intro": "Günlük bulmaca herkese aynı geldiği için liderlik tablosu doğal bir sonraki adımdır. Ama tablo tek bir sayı ister, bir bulmaca sonucu ise genellikle birden fazla şeydir. Pinlings'teki günlük bowling bulmacası için seçtiğimiz kuralı, neden işlediğini ve ilk yaptığımız hatayı anlatıyoruz: oyuncu sayıyı hiç göremiyordu.",
        "sections": [
            {"h": "Sorun: liderlik tablosu tek sayı ister", "p": [
                "Pinlings'teki günlük bulmaca, ayakta duran lobutların bir dizilişini ve sınırlı sayıda atışı gösterir. Lobutları temizlersin ve kaç atış kullandığına göre bir, iki ya da üç yıldız alırsın. Bu, oyuncu için güzel bir sonuçtur. Liderlik tablosu için ise zayıf bir girdidir.",
                "Play Games liderlik tabloları oyuncu başına tek bir tam sayı kabul eder ve büyük sayı üstte yer alır. Üç yıldız, bulmacayı kusursuz çözen herkes için aynıdır; tablo baştan sona tek bir beraberlik olurdu. İnsanları ayıracak ikinci bir bileşene ve ikisini tek bir tam sayıya sığdırmaya ihtiyacımız vardı.",
                "Akla gelen ikinci bileşen süredir. Süre zaten ölçülüyor, anlatması kolay ve tekrar oynamak için bir sebep veriyor. Asıl tasarım sorusu, her parçaya ne kadar ağırlık verileceği.",
                "Bir de oyuncunun tarafı var. Liderlik tablosuna bakan biri iki şeyi anlamak ister: neden orada olduğunu ve bir sonraki denemede neyi değiştirerek yukarı çıkabileceğini. Kural bunlardan birini bile yanıtlamıyorsa tablo ilgi çekmek yerine canını sıkar."]},
            {"h": "Seçtiğimiz kural: önce yıldız, sonra hız", "p": [
                "Skor, yıldız sayısının 1000 katı artı 999 eksi bulmacayı çözme süresi (saniye) olarak hesaplanır. Hız payı sıfırın altına inemez; yani çok yavaş bir çözüm sadece bonus kazanmaz.",
                "Bu, temiz bir sıralama verir ve tek satırda anlatılabilir: daha çok yıldız her zaman kazanır, yıldızlar eşitse daha hızlı olan kazanır. Üç yıldız her zaman 3000 ile 3999 arasında, iki yıldız 2000 ile 2999 arasında, bir yıldız 1000 ile 1999 arasında kalır. Hız bonusu en fazla 999 olduğu için bir sonucu üst gruba taşıyacak kadar büyük olamaz. En yavaş üç yıldızlı çözüm bile en hızlı iki yıldızlı çözümü geçer.",
                "11 saniyede üç yıldızlı bir çözüm 3988 puan eder; tabloda gördüğün sayı türü budur. 40 saniyede üç yıldız 3959 eder. 5 saniyede iki yıldız 2994 eder, yine de en yavaş kusursuz çözümün altında kalır."]},
            {"h": "Neden yalnız süre ya da karışık bir formül değil", "p": [
                "Yalnız süre yanlış şeyi ödüllendirir. Bütün lobutları olabildiğince az atışla temizlemeyi amaçlayan bir bulmacada en hızlı bitirmenin yolu çoğu zaman özensizce atıp tek yıldızı kabul etmektir. O oyuncuyu birinci yapan bir tablo, düşünmenin kaybedenlere göre olduğu mesajını verir.",
                "Yıldızı bir şeyle çarpıp süreye bölen karışık bir formül takası gizler. Oyuncu daha iyi bir sürenin daha kötü bir sonuca değip değmediğini anlayamaz ve kimse 3,274 gibi bir sayıyı tek cümleyle açıklayamaz.",
                "İki değeri basamak gruplarına paketlemek kuralı okunur tutar. Binler basamağı kalitedir. Son üç basamak hızdır. Tablodaki bir skordan iki parçayı da bir bakışta okuyabilirsin. Üstelik ek bir depolama ya da sunucu mantığı gerekmez: uygulama tek bir tam sayı hesaplar ve gönderir.",
                "Üç basamaklık hız payının bir sınırı da var: 999 saniyeden uzun süren bir çözüm bonus alamaz. Günlük bir bulmaca için bu sınır rahat; kimse bir bowling bulmacasını on altı dakikadan uzun düşünerek çözüp hâlâ hız yarışına girmeyi beklemez. Sınır, sayıyı dört basamakta tutar ve grupların karışmasını kesin olarak engeller."]},
            {"h": "Adil zamanlama: duraklatılan süre sayılmaz", "p": [
                "Süre ölçümü ancak saat oyunu ölçüyorsa, hayatı ölçmüyorsa anlamlıdır. Sayılan süre, yalnız oyun çalışırken ilerleyen oyunun kendi saatinden gelir. Duraklatma menüsünü açtığında saat durur; bir mesajı yanıtlamak ya da yardım sayfalarını okumak sana puan kaybettirmez.",
                "Bu bir tasarım tercihi, aynı zamanda oyuncuya verilmiş bir söz: bölündüğün için cezalandırılmazsın. Kesintileri cezalandıran bir eşitlik bozucu, en iyi oynayanları değil en sessiz odada oynayanları ödüllendirirdi.",
                "Bir not: bu oyunun saatidir, duvar saati değil. Kurcalanamaz bir zamanlayıcı kurmadık. Uygulamanın kendisinin gönderdiği her skorda olduğu gibi, kararlı biri oyunun kazanmadığı bir sayı gönderebilir; bu yüzden tabloyu dostça bir meydan okuma olarak görüyoruz. Aynı fikri günlük bulmacanın kendisi için de söylemiştik: sunucusuz bir oyunda güven, bilerek verilmiş bir takastır."]},
            {"h": "Günün en iyisi tutulur, sonuncusu değil", "p": [
                "Oyuncular yeniden dener. Tekrar oynanabilen bir günlük bulmacada tablonun neyi hatırlayacağına dair bir kural gerekir ve tek adil cevap en iyi sonuçtur. Oyunda yeni bir skor, yalnız daha yüksekse kayıtlı olanın yerini alır ve kayıtlı değer belirli bir güne aittir. Daha kötü bir deneme girdini asla aşağı çekmez; yeni gün de sıfırdan başlar.",
                "Bu, skor göndermeyi tekrarlanabilir ve güvenli kılar. Uygulama her eşitlemede günün en iyi skorunu gönderebilir; aynı sayıyı iki kez göndermek hiçbir şeyi değiştirmez. Uzlaştırılacak bir sonuç kuyruğu yoktur ve bir gönderim kaybolursa yanlış gidecek bir şey de yoktur: sonraki gönderim aynı değeri taşır. Telefon bir süre çevrimdışı kalsa bile günün en iyi skoru cihazda durur ve oyun bir sonraki eşitlemesinde onu gönderir.",
                "Numaralı paketteki bulmacaların hiç skoru yoktur. Yalnız yıldız verirler; çünkü paket yarışılacak bir parkur değil, bir kez yürünecek bir yoldur. Ayrı bir tablo en uzun günlük seriyi tutar; bu farklı türde bir başarıdır ve kendi listesini hak eder. Aynı sebeple seri bulutta büyük olan değer alınarak birleştirilir."]},
            {"h": "Hata: oyuncu sayıyı hiç görmedi", "p": [
                "Dürüst kısım burası. İlk sürümden sonra günlük bulmacayı beş altı kez oynadım, üç yıldıza ulaştım ve liderlik tablosunu açtım. Tabloda 3988 yazıyordu. Oyunun kendisinde sonuç ekranı yalnız yıldızları göstermişti. Sayının nereden geldiğini, iyi olup olmadığını ya da düzeltmek için ne yapmam gerektiğini bilmiyordum.",
                "Sıralamanı belirleyen ama oyun sırasında görünmeyen bir skor kötü bir anlaşmadır. Oyuncular kuralı öğrenemez, daha iyi bir denemeyi daha kötüsünden ayıramaz ve açıklayamadıkları bir tabloya güvenemez. Kuralın kendisi iyiydi. Arayüz onu saklıyordu.",
                "Düzeltme küçüktü. Günlük bulmacanın sonuç kartı artık skoru ve saniye cinsinden süreyi, ardından ya Yeni rekor satırını ya da bugünün en iyi skorunu ve en altta tek bir cümleyi gösteriyor: önce yıldız, sonra hız. Oyunun dört dilinde de yazıldı. Küçük bir ek, tablonun kendisini de daha anlamlı yapıyor. Böylece oyuncu hem kuralı öğreniyor hem de bir sonraki denemede neyi iyileştireceğini görüyor: ya daha az atış ya da daha hızlı bir çözüm. Formülde hiçbir şey değişmedi, ama artık sayının onu kazandığın ekranda bir anlamı var."]},
            {"h": "Buradan çıkarılacaklar", "ul": [
                "Asıl sonuç grubu belirlesin, hız yalnızca beraberliği bozsun. Grup büyüklüğünün altında sınırlanmış bir bonus sıralamayı dürüst tutar.",
                "Tablo tek sayı kabul ediyorsa iki değeri tek tam sayıya paketle ve okunur tut.",
                "Oyun süresini say, kesinti süresini değil; bunu da söyle.",
                "Günlük en iyi sonucu sakla ve gönderimleri tekrarlanabilir yap.",
                "Bir sayı sıralamayı belirliyorsa onu oyuncunun kazandığı yerde göster ve kuralı tek kısa satırla açıkla.",
                "Kuralı yazıya dök ve tabloya bakan birine ezber olmadan anlatabildiğini dene. Anlatamıyorsan oyuncu da anlayamayacaktır; kuralı sadeleştir ya da ekranda daha görünür kıl."], "p2": [
                "Pinlings karakterli bir bowling oyunu ve günlük bulmaca onun küçük bir parçası; kariyer ve numaralı bulmaca paketi de var. Sonuç kartını kendin görmek istersen Google Play'de yayında. Aynı bulmacanın sunucu olmadan her telefonda nasıl aynı olabildiğini merak edersen, sunucusuz günlük bulmaca hakkındaki önceki yazımız o tarafı anlatıyor."]},
        ],
        "faq": [
            ["Pinlings'te günlük bulmaca skoru nasıl hesaplanıyor?", "Yıldız sayısının 1000 katı artı 999 eksi çözme süresi (saniye); hız payı sıfırın altına inmez. Yıldız her zaman hızdan ağır basar."],
            ["Oyunu duraklatmak sürem aleyhine mi sayılır?", "Hayır. Süre oyunun kendi saatinden gelir ve duraklatma menüsü açıkken bu saat durur."],
            ["Günlük bulmacayı daha kötü bir sonuçla yeniden oynarsam ne olur?", "Hiçbir şey. Oyun günün en iyi skorunu tutar ve daha kötü bir deneme onu düşürmez."],
            ["Numaralı bulmacaların da skoru var mı?", "Hayır, yalnız yıldız verirler. Ayrı bir liderlik tablosu en uzun günlük seriyi izler."],
        ],
    },
    "es": {
        "slug": "como-puntuar-la-clasificacion-de-un-puzle-diario-estrellas-y-velocidad",
        "title": "Puntuar la clasificación de un puzle diario: estrellas y tiempo",
        "desc": "Cómo puntuar la clasificación de un puzle diario: primero las estrellas, la velocidad solo para desempatar, una mejor marca por día y ver siempre la cifra.",
        "intro": "Un puzle diario es igual para todos, así que una clasificación es el paso natural. Pero una clasificación admite un solo número y el resultado de un puzle suele ser más de una cosa. Aquí explicamos la regla que elegimos para el puzle diario de bolos de Pinlings, por qué funciona y el error que cometimos primero: el jugador no veía el número.",
        "sections": [
            {"h": "El problema: una clasificación quiere un solo número", "p": [
                "El puzle diario de Pinlings muestra una disposición de bolos en pie y un número limitado de lanzamientos. Derribas los bolos y ganas una, dos o tres estrellas según los lanzamientos que hayas usado. Es un buen resultado para el jugador, pero un dato pobre para una clasificación.",
                "Las clasificaciones de Play Games aceptan un único número entero por jugador, y el número mayor queda más arriba. Tres estrellas son iguales para todos los que resuelven el puzle a la perfección, así que la tabla sería un larguísimo empate. Necesitábamos un segundo ingrediente para separar a la gente y una forma de meter ambos en un solo entero.",
                "El segundo ingrediente evidente es el tiempo. Ya se mide, es fácil de explicar y da una razón para volver a jugar. La pregunta de diseño es cuánto peso tiene cada parte."]},
            {"h": "La regla que elegimos: primero las estrellas, luego la velocidad", "p": [
                "La puntuación es el número de estrellas por 1000, más 999 menos los segundos que se tardó en resolver el puzle. La parte de velocidad nunca baja de cero, de modo que una resolución muy lenta simplemente no recibe bonificación.",
                "Eso da un orden limpio. Tres estrellas quedan siempre entre 3000 y 3999, dos estrellas entre 2000 y 2999 y una estrella entre 1000 y 1999. La bonificación de velocidad es como máximo 999, así que nunca puede ser lo bastante grande para subir un resultado al grupo siguiente. La resolución más lenta con tres estrellas sigue superando a la más rápida con dos.",
                "Una resolución con tres estrellas en 11 segundos da 3988, el tipo de cifra que se ve en la tabla. Con tres estrellas en 40 segundos da 3959. Dos estrellas en 5 segundos dan 2994, todavía por debajo de la resolución perfecta más lenta."]},
            {"h": "Por qué no solo el tiempo ni una fórmula mezclada", "p": [
                "El tiempo solo premia lo que no toca. En un puzle donde se trata de derribar todos los bolos con el menor número de lanzamientos, la forma más rápida de terminar suele ser lanzar sin cuidado y conformarse con una estrella. Una tabla que pone primero a ese jugador transmite el mensaje de que pensar es para perdedores.",
                "Una fórmula mezclada, como las estrellas multiplicadas por algo y divididas por el tiempo, esconde el intercambio. El jugador no puede saber si un mejor tiempo compensa un peor resultado, y nadie puede explicar en una frase un número como 3,274.",
                "Empaquetar dos valores en grupos de dígitos mantiene la regla legible. La cifra de los millares es la calidad. Las tres últimas cifras son la velocidad. Se lee una puntuación de la tabla y se ven las dos partes de un vistazo. Además no hace falta almacenamiento extra ni lógica de servidor: la aplicación calcula un entero y lo envía."]},
            {"h": "Tiempo justo: el reloj en pausa", "p": [
                "Cronometrar un puzle solo tiene sentido si el reloj mide el juego y no la vida. El tiempo que cuenta sale del reloj propio del juego, que avanza solo mientras el juego está en marcha. Al abrir el menú de pausa el reloj se detiene, así que contestar un mensaje o leer las páginas de ayuda no te cuesta puntos.",
                "Es una decisión de diseño y también una promesa al jugador: no te penalizan por una interrupción. Un desempate que penalizara las interrupciones premiaría a quienes juegan en la habitación más tranquila, no a quienes juegan mejor.",
                "Una salvedad: es el reloj del juego, no el reloj de pared. No construimos un cronómetro a prueba de manipulación. Como con cualquier puntuación que envía la propia aplicación, una persona decidida puede enviar una cifra que el juego no ha logrado, por eso vemos la tabla como un reto entre amigos."]},
            {"h": "Se guarda la mejor marca del día, no la última", "p": [
                "Los jugadores reintentan. Un puzle diario que se puede repetir necesita una regla sobre lo que recuerda la tabla, y la única respuesta justa es el mejor resultado. En el juego, una puntuación nueva sustituye a la guardada solo si es mayor, y el valor guardado pertenece a un día concreto. Un intento peor nunca baja tu entrada y un día nuevo empieza de cero.",
                "Esto también hace que enviar la puntuación se pueda repetir sin riesgo. La aplicación puede enviar la mejor puntuación del día en cada sincronización, y enviar dos veces el mismo número no cambia nada. No hay una cola de resultados que conciliar y no puede salir mal nada si se pierde un envío: el siguiente lleva el mismo valor.",
                "Los puzles del paquete numerado no tienen puntuación. Solo dan estrellas, porque el paquete es un camino que se recorre una vez y no una carrera. Otra tabla guarda la racha diaria más larga, que es un logro de otro tipo y merece su propia lista. Por la misma razón, la racha se fusiona en la nube tomando el valor mayor."]},
            {"h": "El error: el jugador nunca veía el número", "p": [
                "Esta es la parte sincera. Tras la primera versión, jugué el puzle diario cinco o seis veces, llegué a tres estrellas y abrí la clasificación. Mostraba 3988. En el propio juego, la pantalla de resultado solo había mostrado las estrellas. No sabía de dónde salía el número, si era bueno ni qué hacer para mejorarlo.",
                "Una puntuación que decide tu posición pero es invisible mientras juegas es un mal trato. Los jugadores no pueden aprender la regla, no distinguen una partida mejor de otra peor y no pueden fiarse de una tabla que no saben explicar. La regla estaba bien. La interfaz la escondía.",
                "El arreglo fue pequeño. La tarjeta de resultado del puzle diario ahora muestra la puntuación y el tiempo en segundos, luego una línea de nuevo récord o la mejor puntuación de hoy, y una frase al final: primero las estrellas, luego la velocidad. Está escrita en los cuatro idiomas del juego. La fórmula no cambió, pero ahora el número tiene sentido en la pantalla donde lo ganas."]},
            {"h": "Qué llevarse de esto", "ul": [
                "Que el resultado principal decida el grupo y que la velocidad solo desempate. Una bonificación limitada por debajo del tamaño del grupo mantiene el orden honesto.",
                "Empaqueta los dos valores en un solo entero cuando la tabla acepta un número, y mantenlo legible.",
                "Cuenta el tiempo de juego, no el de las interrupciones, y dilo.",
                "Guarda el mejor resultado de cada día y haz que los envíos se puedan repetir.",
                "Si un número decide una clasificación, muéstralo donde el jugador lo gana y explica la regla en una línea corta."], "p2": [
                "Pinlings es un juego de bolos con personajes y el puzle diario es una parte pequeña. Está disponible en Google Play si quieres ver la tarjeta de resultado. Si te intriga cómo el mismo puzle puede ser idéntico en todos los móviles sin servidor, nuestro artículo anterior sobre puzles diarios sin servidor explica ese lado."]},
        ],
        "faq": [
            ["¿Cómo se calcula la puntuación del puzle diario en Pinlings?", "Estrellas por 1000, más 999 menos los segundos empleados, y la parte de velocidad nunca baja de cero. Las estrellas pesan siempre más que la velocidad."],
            ["¿Pausar el juego cuenta en mi tiempo?", "No. El tiempo sale del reloj del propio juego, que se detiene mientras el menú de pausa está abierto."],
            ["¿Qué pasa si repito el puzle diario con un resultado peor?", "Nada. El juego guarda la mejor puntuación del día y un intento peor no la baja."],
            ["¿Los puzles numerados también tienen puntuación?", "No, solo dan estrellas. Otra clasificación sigue la racha diaria más larga."],
        ],
    },
    "pt": {
        "slug": "como-pontuar-o-ranking-de-um-quebra-cabeca-diario-estrelas-e-velocidade",
        "title": "Pontuar o ranking de um quebra-cabeça diário: estrelas e tempo",
        "desc": "Como pontuar o ranking de um quebra-cabeça diário: primeiro as estrelas, velocidade só para desempate, a melhor marca do dia e sempre mostrar o número.",
        "intro": "Um quebra-cabeça diário é igual para todos, então um ranking é o passo natural. Mas um ranking aceita um único número e o resultado de um quebra-cabeça costuma ser mais de uma coisa. Aqui explicamos a regra que escolhemos para o quebra-cabeça diário de boliche do Pinlings, por que ela funciona e o erro que cometemos primeiro: o jogador não via o número.",
        "sections": [
            {"h": "O problema: um ranking quer um único número", "p": [
                "O quebra-cabeça diário do Pinlings mostra uma disposição de pinos em pé e um número limitado de arremessos. Você derruba os pinos e ganha uma, duas ou três estrelas, conforme os arremessos que usou. É um bom resultado para o jogador, mas um dado pobre para um ranking.",
                "Os rankings do Play Games aceitam um único número inteiro por jogador, e o número maior fica mais acima. Três estrelas são iguais para todos que resolvem o quebra-cabeça com perfeição, então a tabela seria um longo empate. Precisávamos de um segundo ingrediente para separar as pessoas e de um jeito de colocar os dois em um só inteiro.",
                "O segundo ingrediente óbvio é o tempo. Ele já é medido, é fácil de explicar e dá um motivo para jogar de novo. A pergunta de projeto é quanto peso cada parte recebe."]},
            {"h": "A regra que escolhemos: primeiro as estrelas, depois a velocidade", "p": [
                "A pontuação é o número de estrelas vezes 1000, mais 999 menos os segundos gastos para resolver o quebra-cabeça. A parte da velocidade nunca fica abaixo de zero, então uma resolução muito lenta simplesmente não ganha bônus.",
                "Isso dá uma ordem limpa. Três estrelas ficam sempre entre 3000 e 3999, duas estrelas entre 2000 e 2999 e uma estrela entre 1000 e 1999. O bônus de velocidade é no máximo 999, então nunca é grande o bastante para levar um resultado ao grupo seguinte. A resolução mais lenta com três estrelas ainda supera a mais rápida com duas.",
                "Uma resolução com três estrelas em 11 segundos vale 3988, o tipo de número que aparece na tabela. Três estrelas em 40 segundos valem 3959. Duas estrelas em 5 segundos valem 2994, ainda abaixo da resolução perfeita mais lenta."]},
            {"h": "Por que não só o tempo, nem uma fórmula misturada", "p": [
                "Só o tempo premia a coisa errada. Em um quebra-cabeça em que o objetivo é derrubar todos os pinos com o menor número de arremessos, a forma mais rápida de terminar costuma ser arremessar sem cuidado e aceitar uma estrela. Uma tabela que coloca esse jogador em primeiro passa a mensagem de que pensar é coisa de perdedor.",
                "Uma fórmula misturada, como estrelas multiplicadas por algo e divididas pelo tempo, esconde a troca. O jogador não consegue saber se um tempo melhor compensa um resultado pior, e ninguém explica em uma frase um número como 3,274.",
                "Empacotar dois valores em grupos de dígitos mantém a regra legível. O dígito dos milhares é a qualidade. Os três últimos dígitos são a velocidade. Dá para ler uma pontuação na tabela e ver as duas partes de relance. Também não exige armazenamento extra nem lógica de servidor: o aplicativo calcula um inteiro e o envia."]},
            {"h": "Tempo justo: o relógio pausado", "p": [
                "Cronometrar um quebra-cabeça só faz sentido se o relógio mede o jogo e não a vida. O tempo que conta vem do relógio do próprio jogo, que só avança enquanto o jogo está rodando. Ao abrir o menu de pausa o relógio para, então responder a uma mensagem ou ler as páginas de ajuda não custa pontos.",
                "É uma escolha de projeto e também uma promessa ao jogador: você não é punido por ser interrompido. Um desempate que punisse interrupções premiaria quem joga no cômodo mais silencioso, não quem joga melhor.",
                "Uma ressalva: é o relógio do jogo, não o relógio de parede. Não construímos um cronômetro à prova de adulteração. Como em qualquer pontuação enviada pelo próprio aplicativo, uma pessoa determinada pode enviar um número que o jogo não conquistou, por isso vemos a tabela como um desafio entre amigos."]},
            {"h": "Guarda-se a melhor marca do dia, não a última", "p": [
                "Os jogadores tentam de novo. Um quebra-cabeça diário que pode ser repetido precisa de uma regra sobre o que a tabela lembra, e a única resposta justa é o melhor resultado. No jogo, uma pontuação nova só substitui a guardada se for maior, e o valor guardado pertence a um dia específico. Uma tentativa pior nunca derruba a sua entrada e um novo dia começa do zero.",
                "Isso também torna o envio da pontuação seguro de repetir. O aplicativo pode enviar a melhor pontuação do dia a cada sincronização, e enviar o mesmo número duas vezes não muda nada. Não há fila de resultados para conciliar e nada dá errado se um envio se perde: o próximo leva o mesmo valor.",
                "Os quebra-cabeças do pacote numerado não têm pontuação. Eles dão só estrelas, porque o pacote é um caminho a percorrer uma vez e não uma corrida. Outra tabela guarda a maior sequência diária, que é uma conquista de outro tipo e merece a própria lista. Pelo mesmo motivo, a sequência é mesclada na nuvem ficando com o maior valor."]},
            {"h": "O erro: o jogador nunca via o número", "p": [
                "Aqui vem a parte honesta. Depois da primeira versão, joguei o quebra-cabeça diário cinco ou seis vezes, cheguei a três estrelas e abri o ranking. Ele mostrava 3988. No próprio jogo, a tela de resultado tinha mostrado só as estrelas. Eu não sabia de onde vinha o número, se era bom nem o que fazer para melhorá-lo.",
                "Uma pontuação que decide a sua posição mas fica invisível durante o jogo é um mau negócio. Os jogadores não conseguem aprender a regra, não distinguem uma partida melhor de uma pior e não podem confiar em uma tabela que não sabem explicar. A regra estava boa. A interface a escondia.",
                "A correção foi pequena. O cartão de resultado do quebra-cabeça diário agora mostra a pontuação e o tempo em segundos, depois uma linha de novo recorde ou a melhor pontuação de hoje, e uma frase no fim: primeiro as estrelas, depois a velocidade. Está escrita nos quatro idiomas do jogo. A fórmula não mudou, mas agora o número tem sentido na tela em que você o conquista."]},
            {"h": "O que levar disso", "ul": [
                "Deixe o resultado principal decidir o grupo e a velocidade só desempatar. Um bônus limitado abaixo do tamanho do grupo mantém a ordem honesta.",
                "Empacote os dois valores em um só inteiro quando a tabela aceita um número, e mantenha-o legível.",
                "Conte o tempo de jogo, não o das interrupções, e diga isso.",
                "Guarde o melhor resultado de cada dia e torne os envios repetíveis.",
                "Se um número decide um ranking, mostre-o onde o jogador o conquista e explique a regra em uma linha curta."], "p2": [
                "O Pinlings é um jogo de boliche com personagens, e o quebra-cabeça diário é uma pequena parte dele. Está disponível no Google Play se você quiser ver o cartão de resultado. Se tiver curiosidade sobre como o mesmo quebra-cabeça pode ser idêntico em todos os celulares sem servidor, nosso artigo anterior sobre quebra-cabeças diários sem servidor explica esse lado."]},
        ],
        "faq": [
            ["Como é calculada a pontuação do quebra-cabeça diário no Pinlings?", "Estrelas vezes 1000, mais 999 menos os segundos gastos, e a parte da velocidade nunca fica abaixo de zero. As estrelas sempre pesam mais que a velocidade."],
            ["Pausar o jogo conta no meu tempo?", "Não. O tempo vem do relógio do próprio jogo, que para enquanto o menu de pausa está aberto."],
            ["O que acontece se eu repetir o quebra-cabeça diário com um resultado pior?", "Nada. O jogo guarda a melhor pontuação do dia e uma tentativa pior não a reduz."],
            ["Os quebra-cabeças numerados também têm pontuação?", "Não, só dão estrelas. Outro ranking acompanha a maior sequência diária."],
        ],
    },
}
