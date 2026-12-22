# Yazi: Health Connect'te adimlari gunluk toplam (aggregate) yerine ham kayitlardan, kaynak bazli okumak. Teknik okuma yazisi; Play beyani/magaza metni
# yazisi (health_app_play_declaration.py) ile ortusmez. Dayanak: Pathkins/app/.../HealthConnectStepSource.kt (aggregate yok, readRecords sayfa 5000,
# Mutex, retry, Days.canonical), shared/.../engine/Days.kt + Engine.kt (kaynak secimi, REREAD_DAYS=14, FIRST_READ_DAYS=30), AndroidManifest.xml (3 saglik izni),
# Fikirler/Arsiv/ADIMSAYAR_FIZIBILITE.md (olcumler; kisisel sayilar yazida YOK), Pathkins/PROJE_NOTLARI.md (motor kurallari).
POST = {"tags": ["android", "health", "devlog"],
    "id": "health-connect-source-split", "app": "pathkins", "date": "2026-12-08",
    "en": {
        "slug": "health-connect-steps-by-source-instead-of-the-daily-aggregate",
        "title": "Health Connect Steps: Why the Daily Total Can Miss a Watch",
        "desc": "Reading raw StepsRecord data with source info instead of the aggregate total: per-source daily sums, late sync re-reads and a SQLITE_BUSY retry.",
        "intro": "My walking game needs one number per day: how many steps the player took. Health Connect has a ready-made call for that, the aggregate daily total, and it looked like the obvious choice. In my own measurements it was not enough, because on some days it came out lower than what the wearable alone had recorded. This post describes how I read the raw step records instead, how the daily total is built per source, and what I did about late syncs and a locked database.",
        "sections": [
            {"h": "What I saw in the aggregate total", "p": [
                "Several apps can write steps into Health Connect at the same time: the phone's own counter, a health app, a watch companion app. The aggregate call has to turn all of them into one number, and it does that with its own rules about which source wins. I did not find a way to ask it which source it picked.",
                "In my measurements on my own phone, on some days the aggregate total was clearly below the total I got from the watch's records. On a second phone that only had one meaningful source, the aggregate and the raw records agreed. I cannot tell you what Health Connect does internally. I can only tell you that for a game that rewards walking, a total that silently drops the watch is not acceptable, so I stopped relying on it. In the code, the aggregate is simply never called."]},
            {"h": "Reading raw records with their origin", "p": [
                "Instead I read StepsRecord entries directly. Each record has a start and an end time, a count, a time zone offset and a metadata field that says which app wrote it. That last part is what the aggregate hides: the package name of the data origin.",
                "Records come in pages. I request pages of 5000 records and keep following the page token until it is empty. For a window of a few weeks this is a handful of calls, but a day with a busy source can easily have many small records, so the paging loop is not optional.",
                "The reader returns plain data objects: source name, start, end, count and offset. Everything after that lives in shared Kotlin code with no Health Connect types in it, which means the day-building rules can be unit tested with made-up records."]},
            {"h": "One total per source, never added together", "p": [
                "Records are grouped by local day, using the offset stored in the record itself, not the phone's current time zone. A record that crosses midnight is split by how much of its duration falls on each day. Records that start after the current moment, or whose end is before their start, are ignored.",
                "Then each source gets its own total for the day. The day's number is the total of one source: the one the player chose, or if they did not choose, the source with the highest total. I do not add the sources together, because different apps can record the same walk and adding them would count it twice.",
                "There is one normalisation. The phone's built-in counter has appeared under two different package names depending on the Android version, so both names are mapped to one source. Without that, old days and new days would look like two separate sources. When the app sees two or more sources for the first time, it asks the player once which one should count."]},
            {"h": "Late sync and the 14-day re-read", "p": [
                "A watch does not write to Health Connect the moment you walk. Its companion app syncs from time to time, and the steps arrive afterwards. In my measurements, steps from a late sync were written back to the earlier day they belonged to, so yesterday's total can still grow this morning.",
                "That changes how the game has to behave. On every launch it re-reads the last 14 days, and on the very first read it looks back 30 days to set a starting level. Counted steps only go up: if a re-read brings more steps for an old day, the day grows and new stops can be added; if it brings fewer, nothing is taken away. The same badge for the same period is never given twice, so reading the same data again changes nothing.",
                "The game also shows how fresh the data is, and it can tell the player when their watch app has not written anything for a couple of hours. A reward that arrives later than the walk is normal here, and the interface does not promise instant animations."]},
            {"h": "A gap I could not explain", "p": [
                "Late sync writing backwards was not the whole story. On my phone there were two days where the watch app's own history showed clearly more steps than Health Connect held, even though newer data kept arriving. Those missing steps were never written back.",
                "I do not know why. My only guess is that a write failed while the Health Connect database was locked (the next section) and was not retried, but I did not confirm that, and it does not explain the earlier of the two days. The honest conclusion is that Health Connect is not a perfect mirror of what a watch app shows, so the game never promises that the number will match another app. It counts what Health Connect holds."]},
            {"h": "SQLITE_BUSY: one read at a time, and retry", "p": [
                "One day on a test phone the system's Health Connect database answered with a locked error. Permission screens appeared late and permissions did not stick, until the phone was restarted. Reads that arrive at the same moment can make this more likely, so all reads go through a single Mutex shared by the whole app: only one Health Connect read runs at any time.",
                "Each page read is wrapped in a retry. If the call throws an IOException, it waits and tries again, up to five attempts, with the wait growing by one and a half seconds each time. Other kinds of errors are not hidden. If the database is still locked after the last attempt, the read fails as a whole: no partial total is built, the screen keeps the last good state, and on a first load the game shows a failure screen instead of a wrong number."]},
            {"h": "Three permissions, and the game still runs without two of them", "p": [
                "The manifest asks for exactly three Health Connect read permissions: steps, distance and exercise sessions. Nothing else, no location and no background reading.",
                "Steps are the core. Walking sessions and distance only feed a bonus badge for longer walks. The code checks which permissions are granted: without the exercise permission it does not read sessions, and without the distance permission, or without any walk session, it does not read distance. Distance is matched to a session only when both come from the same source and their times overlap. If the player denies those two, the game keeps working and only the walk badges stay out of reach.",
                "How I declared these permissions in Play Console and how I worded the store page is a separate story, which I wrote down in another post about the health declaration."]},
            {"h": "What I would repeat in another app", "p": [
                "Looking back, the lessons are small and practical, and none of them depends on a particular watch or phone."],
             "ul": [
                "Read raw records and keep the data origin. A total without its source cannot be checked.",
                "Build the day in plain shared code, so the rules can be tested with invented records.",
                "Treat late data as normal: re-read a recent window, only let counted values grow and make rewards safe to repeat.",
                "Never promise that the number matches another app. Say that it is what Health Connect holds.",
                "Read one request at a time, retry only the errors that are temporary and let real failures show.",
                "Ask only for the permissions you use, and make the secondary ones optional."],
             "p2": ["Reading the numbers this way costs more code than a single aggregate call, and it is more work to keep correct. For a game whose whole point is that walking counts, I think the extra effort is worth it."]},
        ],
        "faq": [
            ["Why not just use the aggregate daily total?", "In my own measurements it was sometimes lower than what the watch had recorded, and I could not see which source it chose. Reading raw records lets me choose the source myself."],
            ["Do you add steps from all sources together?", "No. A day uses one source, the one the player picked or otherwise the highest. Different apps can record the same walk, so adding them could count it twice."],
            ["How are late syncs handled?", "Every launch re-reads the last 14 days. Counted steps only increase, and the same reward for the same period is never granted twice."],
            ["What if Health Connect says the database is locked?", "Reads run one at a time, and a failed read is retried up to five times with a growing wait. If it still fails, the read fails as a whole and no partial total is built."],
            ["Which permissions does the game request?", "Three read permissions: steps, distance and exercise sessions. Without the last two the game still runs, only the walk badges are unavailable."],
        ],
    },
    "tr": {
        "slug": "health-connect-adimlari-gunluk-toplam-yerine-kaynak-bazli-okuma",
        "title": "Health Connect Adımları: Günlük Toplam Saati Neden Kaçırır",
        "desc": "Hazır toplam yerine ham StepsRecord kayıtlarını kaynak bilgisiyle okumak: kaynak bazlı günlük toplam, geç senkron ve SQLITE_BUSY için yeniden deneme.",
        "intro": "Yürüyüş oyunumun her gün için tek bir sayıya ihtiyacı var: oyuncu kaç adım attı. Health Connect bunun için hazır bir çağrı sunuyor, günlük toplam (aggregate), ve ilk bakışta en doğru seçim gibi görünüyordu. Kendi ölçümlerimde yetmedi, çünkü bazı günlerde yalnızca saatin kaydettiğinin altında bir sayı verdi. Bu yazıda ham adım kayıtlarını nasıl okuduğumu, günlük toplamı kaynak bazında nasıl kurduğumu ve geç senkron ile kilitli veritabanı için ne yaptığımı anlatıyorum.",
        "sections": [
            {"h": "Günlük toplamda ne gördüm", "p": [
                "Birden fazla uygulama aynı anda Health Connect'e adım yazabilir: telefonun kendi sayacı, bir sağlık uygulaması, bir saat uygulaması. Toplam çağrısı hepsini tek sayıya çevirmek zorunda ve bunu hangi kaynağın öne geçeceğine dair kendi kurallarıyla yapıyor. Hangi kaynağı seçtiğini ona sormanın bir yolunu bulamadım.",
                "Kendi telefonumdaki ölçümlerimde, bazı günlerde bu toplam saatin kayıtlarından elde ettiğim toplamın belirgin biçimde altındaydı. Anlamlı tek kaynağı olan ikinci bir telefonda toplam ile ham kayıtlar uyuşuyordu. Health Connect'in içeride ne yaptığını söyleyemem. Söyleyebileceğim şu: yürümeyi ödüllendiren bir oyun için saati sessizce dışarıda bırakan bir toplam kabul edilebilir değil, bu yüzden ona güvenmeyi bıraktım. Kodda aggregate hiç çağrılmıyor."]},
            {"h": "Ham kayıtları kaynağıyla okumak", "p": [
                "Bunun yerine StepsRecord kayıtlarını doğrudan okuyorum. Her kaydın bir başlangıç ve bitiş zamanı, bir adım sayısı, bir saat dilimi farkı ve kaydı hangi uygulamanın yazdığını söyleyen bir meta veri alanı var. Toplamın gizlediği şey tam olarak bu: veri kaynağının paket adı.",
                "Kayıtlar sayfa sayfa geliyor. 5000 kayıtlık sayfalar istiyorum ve sayfa jetonu boşalana kadar sonrakini çekiyorum. Birkaç haftalık bir aralık için bu birkaç çağrıdır, ama yoğun bir kaynağın bir günde çok sayıda küçük kaydı olabilir; sayfalama döngüsü bu yüzden şart.",
                "Okuyucu düz veri nesneleri döndürüyor: kaynak adı, başlangıç, bitiş, sayı ve fark. Sonrası ortak Kotlin kodunda ve içinde hiçbir Health Connect türü yok; yani gün kurma kuralları uydurma kayıtlarla birim testine girebiliyor.",
                "Üç tür de aynı zaman aralığı süzgeciyle okunuyor: başlangıç ve bitiş anları. Böylece adım, yürüyüş oturumu ve mesafe aynı pencereye bakıyor ve birbirleriyle eşleştirilebiliyor."]},
            {"h": "Kaynak başına bir toplam, asla toplanmaz", "p": [
                "Kayıtlar yerel güne göre gruplanıyor; telefonun şu anki saat dilimi değil, kaydın kendi içindeki fark kullanılıyor. Gece yarısını aşan kayıt, süresinin her güne düşen payına göre bölünüyor. Şu andan sonra başlayan ya da bitişi başlangıcından önce olan kayıtlar yok sayılıyor.",
                "Sonra her kaynak o gün için kendi toplamını alıyor. Günün sayısı tek bir kaynağın toplamı: oyuncunun seçtiği, seçmediyse toplamı en yüksek olan. Kaynakları birbirine eklemiyorum, çünkü farklı uygulamalar aynı yürüyüşü kaydedebilir ve eklemek onu iki kez saymak olur.",
                "Tek bir düzeltme var. Telefonun yerleşik sayacı Android sürümüne göre iki farklı paket adıyla görünmüş; iki ad da tek kaynağa eşleniyor. Bu olmasa eski günler ile yeni günler iki ayrı kaynak gibi görünürdü. Uygulama iki ya da daha fazla kaynağı ilk kez gördüğünde oyuncuya hangisinin sayılacağını bir kez soruyor.",
                "Aynı kaynağın birebir aynı kaydı bir kez sayılıyor; böylece yinelenen bir kayıt günü şişirmiyor. Bir günde hiç adım kaydı yoksa o gün için kaynak da yok, uydurma bir sıfır ya da tahmin yazılmıyor."]},
            {"h": "Geç senkron ve 14 günlük yeniden okuma", "p": [
                "Saat, yürüdüğün anda Health Connect'e yazmaz. Eşlik eden uygulaması arada bir senkronlanır ve adımlar sonradan gelir. Ölçümlerimde geç senkronla gelen adımlar ait oldukları önceki güne geriye yazıldı; yani dünün toplamı bu sabah hâlâ büyüyebiliyor.",
                "Bu, oyunun nasıl davranması gerektiğini de baştan değiştiriyor. Her açılışta son 14 gün yeniden okunuyor; ilk okumada başlangıç seviyesini belirlemek için 30 güne bakılıyor. Sayılan adım yalnızca artıyor: yeniden okuma eski bir güne daha fazla adım getirirse gün büyüyor ve yeni duraklar eklenebiliyor, daha az getirirse hiçbir şey geri alınmıyor. Aynı dönem için aynı rozet iki kez verilmiyor; dolayısıyla aynı veriyi tekrar okumak hiçbir şeyi değiştirmiyor.",
                "Oyun verinin ne kadar taze olduğunu da gösteriyor ve saat uygulaması birkaç saattir bir şey yazmadıysa oyuncuya söyleyebiliyor. Ödülün yürüyüşten sonra gelmesi burada olağan; arayüz anlık animasyon vaat etmiyor. Gösterilen \"son veri\" bilgisi, seçilen kaynağın bugünkü son kaydının bitiş zamanından hesaplanıyor."]},
            {"h": "Açıklayamadığım bir boşluk", "p": [
                "Geç senkronun geriye yazması hikâyenin tamamı değildi. Telefonumda iki gün vardı: saat uygulamasının kendi geçmişi Health Connect'in tuttuğundan belirgin biçimde fazla adım gösteriyordu, oysa daha yeni veriler gelmeye devam ediyordu. O eksik adımlar geriye hiç yazılmadı.",
                "Nedenini bilmiyorum. Tek tahminim, Health Connect veritabanı kilitliyken (sonraki bölüm) bir yazmanın başarısız olup yeniden denenmediği, ama bunu doğrulamadım ve iki günün öncekini açıklamıyor. Dürüst sonuç şu: Health Connect, bir saat uygulamasının gösterdiğinin kusursuz bir aynası değil; bu yüzden oyun sayının başka bir uygulamayla eşleşeceğini asla vaat etmiyor. Health Connect'in tuttuğunu sayıyor."]},
            {"h": "SQLITE_BUSY: tek seferde tek okuma ve yeniden deneme", "p": [
                "Bir gün bir test telefonunda sistemin Health Connect veritabanı kilitli hatası verdi. İzin ekranları geç geldi ve izinler kalıcı olmadı; telefon yeniden başlatılana kadar böyle sürdü. Aynı anda gelen okumalar bunu olası kılabilir; bu yüzden bütün okumalar uygulama genelinde paylaşılan tek bir Mutex'ten geçiyor: aynı anda yalnızca bir Health Connect okuması çalışıyor. Kilit okuyucu sınıfının ortak (companion) alanında durduğu için okuyucunun birden fazla örneği oluşsa bile kilit tektir ve okumalar birbirine girmez.",
                "Her sayfa okuması bir yeniden denemeyle sarılı. Çağrı IOException fırlatırsa bekleyip yeniden deniyor; en çok beş deneme, her seferinde bekleme bir buçuk saniye artarak. Başka türden hatalar gizlenmiyor. Son denemeden sonra veritabanı hâlâ kilitliyse okuma bütünüyle başarısız oluyor: yarım bir toplam kurulmuyor, ekran son iyi durumunu koruyor ve ilk yüklemede oyun yanlış bir sayı yerine bir hata ekranı gösteriyor."]},
            {"h": "Üç izin ve ikisi olmadan da çalışan oyun", "p": [
                "Manifest tam olarak üç Health Connect okuma izni istiyor: adım, mesafe ve egzersiz oturumları. Başka hiçbir şey yok; konum da arka planda okuma da yok.",
                "Adım çekirdek. Yürüyüş oturumları ve mesafe yalnızca daha uzun yürüyüşler için bir bonus rozeti besliyor. Kod hangi izinlerin verildiğine bakıyor: egzersiz izni yoksa oturumları okumuyor; mesafe izni yoksa ya da hiç yürüyüş oturumu yoksa mesafeyi okumuyor. Mesafe, bir oturumla yalnızca ikisi aynı kaynaktan geliyorsa ve zamanları örtüşüyorsa eşleşiyor. Oyuncu bu ikisini reddederse oyun çalışmaya devam ediyor, yalnızca yürüyüş rozetleri erişilemez kalıyor.",
                "Bu izinleri Play Console'da nasıl beyan ettiğim ve mağaza sayfasını nasıl yazdığım ayrı bir konu; onu sağlık beyanı üzerine yazdığım başka bir yazıda anlattım."]},
            {"h": "Başka bir uygulamada yine yapacaklarım", "p": [
                "Geriye bakınca çıkardığım dersler küçük ve pratik; hiçbiri belirli bir saate ya da telefona bağlı değil."],
             "ul": [
                "Ham kayıtları oku ve veri kaynağını koru. Kaynağı olmayan bir toplam doğrulanamaz.",
                "Günü sade ve ortak kodda kur; böylece kurallar uydurma kayıtlarla test edilebilir.",
                "Geç gelen veriyi olağan say: yakın bir pencereyi yeniden oku, sayılan değerlerin yalnızca büyümesine izin ver ve ödülleri tekrarlansa da zarar vermeyecek biçimde kur.",
                "Sayının başka bir uygulamayla eşleşeceğini asla vaat etme. Bunun Health Connect'in tuttuğu sayı olduğunu söyle.",
                "Okumaları tek tek yap, yalnızca geçici hataları yeniden dene, gerçek hataların görünmesine izin ver.",
                "Yalnızca kullandığın izinleri iste ve ikincil olanları isteğe bağlı bırak."],
             "p2": ["Sayıları bu şekilde okumak tek bir toplam çağrısından daha çok kod gerektiriyor ve doğru tutmak daha çok emek istiyor. Bütün amacı yürümenin sayılması olan bir oyun için bu ek emeğe değdiğini düşünüyorum."]},
        ],
        "faq": [
            ["Neden hazır günlük toplamı kullanmıyorsun?", "Kendi ölçümlerimde bazen saatin kaydettiğinin altında kaldı ve hangi kaynağı seçtiğini göremedim. Ham kayıtları okumak kaynağı kendim seçmemi sağlıyor."],
            ["Bütün kaynakların adımlarını topluyor musun?", "Hayır. Bir gün tek bir kaynak kullanır: oyuncunun seçtiği, yoksa en yüksek olan. Farklı uygulamalar aynı yürüyüşü kaydedebilir, toplamak onu iki kez sayabilir."],
            ["Geç senkron nasıl ele alınıyor?", "Her açılışta son 14 gün yeniden okunur. Sayılan adım yalnızca artar ve aynı dönem için aynı ödül iki kez verilmez."],
            ["Health Connect veritabanı kilitli derse ne olur?", "Okumalar tek tek çalışır, başarısız okuma artan beklemeyle en çok beş kez yeniden denenir. Yine olmazsa okuma bütünüyle başarısız olur ve yarım bir toplam kurulmaz."],
            ["Oyun hangi izinleri istiyor?", "Üç okuma izni: adım, mesafe ve egzersiz oturumları. Son ikisi olmadan da oyun çalışır, yalnızca yürüyüş rozetleri kullanılamaz."],
        ],
    },
    "es": {
        "slug": "pasos-de-health-connect-por-fuente-en-lugar-del-total-diario",
        "title": "Pasos en Health Connect: por qué el total diario omite el reloj",
        "desc": "Leer StepsRecord sin procesar con su fuente en vez del total agregado: suma diaria por fuente, relecturas tras sincronizaciones tardías y SQLITE_BUSY.",
        "intro": "Mi juego de caminar necesita un solo número al día: cuántos pasos dio el jugador. Health Connect ofrece una llamada lista para eso, el total diario agregado, y parecía la opción obvia. En mis propias mediciones no bastó, porque algunos días dio un valor menor que el que había registrado solo el reloj. Este artículo describe cómo leo en su lugar los registros de pasos sin procesar, cómo construyo el total diario por fuente y qué hice ante las sincronizaciones tardías y una base de datos bloqueada.",
        "sections": [
            {"h": "Lo que vi en el total agregado", "p": [
                "Varias apps pueden escribir pasos en Health Connect a la vez: el contador del propio teléfono, una app de salud, la app de un reloj. La llamada agregada tiene que convertirlas en un solo número, y lo hace con sus propias reglas sobre qué fuente gana. No encontré cómo preguntarle qué fuente eligió.",
                "En mis mediciones en mi propio teléfono, algunos días el total agregado quedó claramente por debajo del que obtenía con los registros del reloj. En un segundo teléfono que solo tenía una fuente relevante, el agregado y los registros sin procesar coincidían. No puedo decir qué hace Health Connect por dentro. Solo puedo decir que, para un juego que premia caminar, un total que deja fuera al reloj sin avisar no es aceptable, así que dejé de fiarme de él. En el código, el agregado simplemente nunca se llama."]},
            {"h": "Leer los registros con su origen", "p": [
                "En su lugar leo directamente los StepsRecord. Cada registro tiene una hora de inicio y de fin, una cantidad, un desfase de zona horaria y un campo de metadatos que indica qué app lo escribió. Eso último es lo que el agregado esconde: el nombre de paquete del origen de los datos.",
                "Los registros llegan por páginas. Pido páginas de 5000 registros y sigo el token de página hasta que queda vacío. Para una ventana de unas semanas son pocas llamadas, pero un día con una fuente muy activa puede tener muchísimos registros pequeños, así que el bucle de paginación no es opcional.",
                "El lector devuelve objetos de datos simples: nombre de la fuente, inicio, fin, cantidad y desfase. Todo lo posterior vive en código Kotlin compartido sin tipos de Health Connect, de modo que las reglas para construir el día se pueden probar con registros inventados."]},
            {"h": "Un total por fuente, nunca sumadas", "p": [
                "Los registros se agrupan por día local, con el desfase guardado en el propio registro y no con la zona horaria actual del teléfono. Un registro que cruza la medianoche se reparte según la parte de su duración que cae en cada día. Se ignoran los registros que empiezan después del momento actual o cuyo fin es anterior a su inicio.",
                "Después cada fuente obtiene su propio total del día. El número del día es el total de una sola fuente: la que eligió el jugador o, si no eligió, la de total más alto. No sumo las fuentes entre sí, porque apps distintas pueden registrar la misma caminata y sumarlas la contaría dos veces.",
                "Hay una sola normalización. El contador integrado del teléfono ha aparecido con dos nombres de paquete distintos según la versión de Android, así que ambos se asignan a una sola fuente. Sin eso, los días antiguos y los nuevos parecerían dos fuentes separadas. Cuando la app ve dos o más fuentes por primera vez, pregunta una sola vez al jugador cuál debe contar."]},
            {"h": "Sincronización tardía y relectura de 14 días", "p": [
                "Un reloj no escribe en Health Connect en el momento en que caminas. Su app asociada se sincroniza de vez en cuando y los pasos llegan después. En mis mediciones, los pasos de una sincronización tardía se escribieron hacia atrás, en el día anterior al que pertenecían, así que el total de ayer aún puede crecer esta mañana.",
                "Eso cambia cómo debe comportarse el juego. En cada inicio relee los últimos 14 días, y en la primera lectura mira 30 días atrás para fijar un nivel inicial. Los pasos contados solo suben: si una relectura trae más pasos para un día antiguo, el día crece y pueden añadirse paradas nuevas; si trae menos, no se quita nada. La misma insignia del mismo periodo nunca se concede dos veces, de modo que leer otra vez los mismos datos no cambia nada.",
                "El juego también muestra lo recientes que son los datos y puede avisar al jugador cuando la app de su reloj lleva un par de horas sin escribir nada. Aquí es normal que una recompensa llegue más tarde que la caminata, y la interfaz no promete animaciones instantáneas."]},
            {"h": "Un hueco que no pude explicar", "p": [
                "Que la sincronización tardía escriba hacia atrás no era toda la historia. En mi teléfono hubo dos días en los que el historial de la propia app del reloj mostraba claramente más pasos que los que tenía Health Connect, aunque seguían llegando datos más recientes. Esos pasos que faltaban nunca se escribieron hacia atrás.",
                "No sé por qué. Mi única conjetura es que una escritura falló mientras la base de datos de Health Connect estaba bloqueada (la sección siguiente) y no se reintentó, pero no lo confirmé y no explica el primero de los dos días. La conclusión honesta es que Health Connect no es un espejo perfecto de lo que muestra la app de un reloj, así que el juego nunca promete que el número coincida con el de otra app. Cuenta lo que Health Connect guarda."]},
            {"h": "SQLITE_BUSY: una lectura a la vez y reintento", "p": [
                "Un día, en un teléfono de pruebas, la base de datos de Health Connect del sistema respondió con un error de bloqueo. Las pantallas de permisos tardaron en aparecer y los permisos no se guardaban, hasta que se reinició el teléfono. Las lecturas simultáneas pueden hacerlo más probable, así que todas pasan por un único Mutex compartido por toda la app: solo se ejecuta una lectura de Health Connect a la vez.",
                "Cada lectura de página va envuelta en un reintento. Si la llamada lanza una IOException, espera y vuelve a intentarlo, hasta cinco intentos, con una espera que crece un segundo y medio cada vez. Otros tipos de error no se ocultan. Si tras el último intento la base de datos sigue bloqueada, la lectura falla por completo: no se construye un total parcial, la pantalla conserva el último estado válido y, en una primera carga, el juego muestra una pantalla de error en lugar de un número equivocado."]},
            {"h": "Tres permisos, y el juego funciona sin dos de ellos", "p": [
                "El manifiesto pide exactamente tres permisos de lectura de Health Connect: pasos, distancia y sesiones de ejercicio. Nada más, ni ubicación ni lectura en segundo plano.",
                "Los pasos son lo esencial. Las sesiones de caminata y la distancia solo alimentan una insignia extra por caminatas más largas. El código comprueba qué permisos están concedidos: sin el de ejercicio no lee sesiones, y sin el de distancia, o sin ninguna sesión de caminata, no lee la distancia. La distancia solo se asocia a una sesión cuando ambas vienen de la misma fuente y sus horarios se solapan. Si el jugador rechaza esos dos permisos, el juego sigue funcionando y solo quedan fuera las insignias de caminata.",
                "Cómo declaré estos permisos en Play Console y cómo redacté la ficha de la tienda es otra historia, que conté en otro artículo sobre la declaración de salud."]},
            {"h": "Lo que repetiría en otra app", "p": [
                "Mirando atrás, las lecciones son pequeñas y prácticas, y ninguna depende de un reloj o teléfono concreto."],
             "ul": [
                "Lee registros sin procesar y conserva el origen de los datos. Un total sin su fuente no se puede comprobar.",
                "Construye el día en código compartido y sencillo, para poder probar las reglas con registros inventados.",
                "Trata los datos tardíos como algo normal: relee una ventana reciente, deja que los valores contados solo crezcan y haz que las recompensas se puedan repetir sin riesgo.",
                "Nunca prometas que el número coincida con el de otra app. Di que es lo que guarda Health Connect.",
                "Lee una petición a la vez, reintenta solo los errores temporales y deja que los fallos reales se vean.",
                "Pide solo los permisos que usas y haz opcionales los secundarios."],
             "p2": ["Leer los números así cuesta más código que una sola llamada agregada y da más trabajo mantenerlo correcto. Para un juego cuyo sentido es que caminar cuente, creo que el esfuerzo extra merece la pena."]},
        ],
        "faq": [
            ["¿Por qué no usar simplemente el total diario agregado?", "En mis propias mediciones a veces quedó por debajo de lo que había registrado el reloj y no pude ver qué fuente elegía. Leer registros sin procesar me deja elegir la fuente a mí."],
            ["¿Sumas los pasos de todas las fuentes?", "No. Un día usa una sola fuente: la que eligió el jugador o, si no, la más alta. Apps distintas pueden registrar la misma caminata, y sumarlas podría contarla dos veces."],
            ["¿Cómo se manejan las sincronizaciones tardías?", "En cada inicio se releen los últimos 14 días. Los pasos contados solo aumentan y la misma recompensa del mismo periodo nunca se concede dos veces."],
            ["¿Y si Health Connect dice que la base de datos está bloqueada?", "Las lecturas se ejecutan una a una y una lectura fallida se reintenta hasta cinco veces con una espera creciente. Si sigue fallando, la lectura falla por completo y no se construye un total parcial."],
            ["¿Qué permisos pide el juego?", "Tres permisos de lectura: pasos, distancia y sesiones de ejercicio. Sin los dos últimos el juego funciona igual; solo las insignias de caminata dejan de estar disponibles."],
        ],
    },
    "pt": {
        "slug": "passos-do-health-connect-por-fonte-em-vez-do-total-diario",
        "title": "Passos no Health Connect: por que o total diário perde o relógio",
        "desc": "Ler StepsRecord bruto com a fonte em vez do total agregado: soma diária por fonte, releituras após sincronização tardia e tentativas para SQLITE_BUSY.",
        "intro": "Meu jogo de caminhada precisa de um único número por dia: quantos passos o jogador deu. O Health Connect oferece uma chamada pronta para isso, o total diário agregado, e ela parecia a escolha óbvia. Nas minhas próprias medições não foi suficiente, porque em alguns dias deu um valor menor que o registrado só pelo relógio. Este artigo descreve como leio os registros brutos de passos, como monto o total diário por fonte e o que fiz diante de sincronizações tardias e de um banco de dados travado.",
        "sections": [
            {"h": "O que vi no total agregado", "p": [
                "Vários apps podem gravar passos no Health Connect ao mesmo tempo: o contador do próprio telefone, um app de saúde, o app de um relógio. A chamada agregada precisa transformar todos em um só número, e faz isso com suas próprias regras sobre qual fonte vence. Não encontrei como perguntar a ela qual fonte escolheu.",
                "Nas minhas medições no meu próprio telefone, em alguns dias o total agregado ficou claramente abaixo do total que eu obtinha dos registros do relógio. Em um segundo telefone que só tinha uma fonte relevante, o agregado e os registros brutos coincidiam. Não posso dizer o que o Health Connect faz por dentro. Só posso dizer que, para um jogo que premia a caminhada, um total que deixa o relógio de fora sem avisar não é aceitável, então parei de confiar nele. No código, o agregado simplesmente nunca é chamado."]},
            {"h": "Ler os registros brutos com a origem", "p": [
                "Em vez disso, leio os StepsRecord diretamente. Cada registro tem um horário de início e de fim, uma contagem, um deslocamento de fuso horário e um campo de metadados que diz qual app o gravou. É justamente isso que o agregado esconde: o nome do pacote da origem dos dados.",
                "Os registros chegam em páginas. Peço páginas de 5000 registros e sigo o token de página até ele ficar vazio. Para uma janela de algumas semanas são poucas chamadas, mas um dia com uma fonte muito ativa pode ter muitos registros pequenos, então o laço de paginação não é opcional.",
                "O leitor devolve objetos de dados simples: nome da fonte, início, fim, contagem e deslocamento. Tudo o que vem depois vive em código Kotlin compartilhado, sem tipos do Health Connect, o que permite testar as regras de montagem do dia com registros inventados."]},
            {"h": "Um total por fonte, nunca somadas", "p": [
                "Os registros são agrupados por dia local, usando o deslocamento guardado no próprio registro e não o fuso atual do telefone. Um registro que atravessa a meia-noite é dividido conforme a parte da duração que cai em cada dia. Registros que começam depois do momento atual, ou cujo fim é anterior ao início, são ignorados.",
                "Depois cada fonte recebe o seu próprio total do dia. O número do dia é o total de uma única fonte: a que o jogador escolheu ou, se não escolheu, a de maior total. Não somo as fontes entre si, porque apps diferentes podem registrar a mesma caminhada e somá-las a contaria duas vezes.",
                "Há uma única normalização. O contador embutido do telefone já apareceu com dois nomes de pacote diferentes conforme a versão do Android, então os dois nomes são mapeados para uma só fonte. Sem isso, os dias antigos e os novos pareceriam duas fontes separadas. Quando o app vê duas ou mais fontes pela primeira vez, pergunta uma única vez ao jogador qual deve contar."]},
            {"h": "Sincronização tardia e releitura de 14 dias", "p": [
                "Um relógio não grava no Health Connect no instante em que você anda. O app que o acompanha sincroniza de vez em quando e os passos chegam depois. Nas minhas medições, os passos de uma sincronização tardia foram gravados para trás, no dia anterior a que pertenciam, então o total de ontem ainda pode crescer esta manhã.",
                "Isso muda o comportamento que o jogo precisa ter. A cada abertura ele relê os últimos 14 dias, e na primeira leitura olha 30 dias para trás para definir um nível inicial. Os passos contados só sobem: se uma releitura traz mais passos para um dia antigo, o dia cresce e podem ser acrescentadas novas paradas; se traz menos, nada é retirado. A mesma medalha do mesmo período nunca é concedida duas vezes, então ler os mesmos dados de novo não muda nada.",
                "O jogo também mostra o quanto os dados são recentes e pode avisar o jogador quando o app do relógio está há algumas horas sem gravar nada. Aqui é normal a recompensa chegar depois da caminhada, e a interface não promete animações instantâneas."]},
            {"h": "Uma lacuna que não consegui explicar", "p": [
                "A sincronização tardia gravando para trás não era a história toda. No meu telefone houve dois dias em que o histórico do próprio app do relógio mostrava claramente mais passos do que o Health Connect guardava, embora dados mais recentes continuassem chegando. Esses passos que faltavam nunca foram gravados para trás.",
                "Não sei por quê. Meu único palpite é que uma gravação falhou enquanto o banco de dados do Health Connect estava travado (a próxima seção) e não foi repetida, mas não confirmei isso, e isso não explica o primeiro dos dois dias. A conclusão honesta é que o Health Connect não é um espelho perfeito do que o app de um relógio mostra, por isso o jogo nunca promete que o número vai coincidir com o de outro app. Ele conta o que o Health Connect guarda."]},
            {"h": "SQLITE_BUSY: uma leitura por vez e novas tentativas", "p": [
                "Um dia, em um telefone de testes, o banco de dados do Health Connect do sistema respondeu com um erro de bloqueio. As telas de permissão demoraram a aparecer e as permissões não ficavam salvas, até o telefone ser reiniciado. Leituras simultâneas podem tornar isso mais provável, então todas passam por um único Mutex compartilhado pelo app inteiro: só uma leitura do Health Connect roda por vez.",
                "Cada leitura de página é envolvida em uma nova tentativa. Se a chamada lança uma IOException, ela espera e tenta de novo, até cinco tentativas, com a espera aumentando um segundo e meio a cada vez. Outros tipos de erro não são escondidos. Se, depois da última tentativa, o banco continuar travado, a leitura falha por inteiro: nenhum total parcial é montado, a tela mantém o último estado válido e, em um primeiro carregamento, o jogo mostra uma tela de erro em vez de um número errado."]},
            {"h": "Três permissões, e o jogo funciona sem duas delas", "p": [
                "O manifesto pede exatamente três permissões de leitura do Health Connect: passos, distância e sessões de exercício. Nada mais, nem localização nem leitura em segundo plano.",
                "Os passos são o essencial. As sessões de caminhada e a distância só alimentam uma medalha extra para caminhadas mais longas. O código verifica quais permissões foram concedidas: sem a de exercício não lê sessões, e sem a de distância, ou sem nenhuma sessão de caminhada, não lê a distância. A distância só é associada a uma sessão quando ambas vêm da mesma fonte e seus horários se sobrepõem. Se o jogador recusar essas duas, o jogo continua funcionando e apenas as medalhas de caminhada ficam fora de alcance.",
                "Como declarei essas permissões no Play Console e como redigi a página da loja é outra história, que contei em outro artigo sobre a declaração de saúde."]},
            {"h": "O que eu repetiria em outro app", "p": [
                "Olhando para trás, as lições são pequenas e práticas, e nenhuma depende de um relógio ou telefone específico."],
             "ul": [
                "Leia registros brutos e preserve a origem dos dados. Um total sem a sua fonte não pode ser conferido.",
                "Monte o dia em código compartilhado e simples, para poder testar as regras com registros inventados.",
                "Trate dados tardios como algo normal: releia uma janela recente, deixe os valores contados apenas crescerem e faça as recompensas poderem se repetir sem risco.",
                "Nunca prometa que o número vai coincidir com o de outro app. Diga que é o que o Health Connect guarda.",
                "Leia uma requisição por vez, repita só os erros temporários e deixe as falhas reais aparecerem.",
                "Peça só as permissões que você usa e deixe as secundárias opcionais."],
             "p2": ["Ler os números assim custa mais código do que uma única chamada agregada e dá mais trabalho manter correto. Para um jogo cujo sentido é que caminhar conte, acho que o esforço extra vale a pena."]},
        ],
        "faq": [
            ["Por que não usar simplesmente o total diário agregado?", "Nas minhas próprias medições ele às vezes ficou abaixo do que o relógio registrou e eu não consegui ver qual fonte escolhia. Ler registros brutos me deixa escolher a fonte."],
            ["Você soma os passos de todas as fontes?", "Não. Um dia usa uma única fonte: a que o jogador escolheu ou, senão, a mais alta. Apps diferentes podem registrar a mesma caminhada, e somá-las poderia contá-la duas vezes."],
            ["Como as sincronizações tardias são tratadas?", "A cada abertura os últimos 14 dias são relidos. Os passos contados só aumentam e a mesma recompensa do mesmo período nunca é concedida duas vezes."],
            ["E se o Health Connect disser que o banco de dados está travado?", "As leituras rodam uma por vez e uma leitura que falha é repetida até cinco vezes com espera crescente. Se continuar falhando, a leitura falha por inteiro e nenhum total parcial é montado."],
            ["Quais permissões o jogo pede?", "Três permissões de leitura: passos, distância e sessões de exercício. Sem as duas últimas o jogo funciona do mesmo jeito; só as medalhas de caminhada ficam indisponíveis."],
        ],
    },
}

# --- Derinlestirme (22.12.2026, K82): ozet, tek kaynak semasi (uydurma ornek), yeniden deneme cizelgesi, izin tablosu, +1 SSS. Degerler koddan.
_D = {
    "en": dict(
        tldr="The aggregate step total in Health Connect came out lower than the watch's own records on some days in my tests. So the game reads raw StepsRecord entries, builds one total per source, uses one source per day, re-reads 14 days for late syncs and retries a locked database.",
        src=("Bars for an invented day: watch app 8,400 steps, phone counter 6,100, health app 5,400; the day uses 8,400 instead of adding them", "Why sources are never added: the numbers are an invented example."),
        retry=("Timeline of five read attempts with waits of 1.5, 3, 4.5 and 6 seconds, then failing as a whole", "The retry ladder for a locked database."),
        head=["Permission", "Used for", "If the player says no"], rows=[["READ_STEPS", "The daily total, the core of the game", "No steps to count"], ["READ_EXERCISE", "Finding walking sessions for a bonus badge", "Walk badges stay out of reach"], ["READ_DISTANCE", "Matching a distance to a walk from the same source", "Walk badges stay out of reach"]],
        cap="The three Health Connect read permissions in the manifest.",
        faq=[["How long can one read wait on a locked database?", "Up to four waits of 1.5, 3, 4.5 and 6 seconds, 15 seconds in total, before the fifth and last attempt."]]),
    "tr": dict(
        tldr="Ölçümlerimde Health Connect'in toplu adım sayısı bazı günler saatin kendi kayıtlarından düşük çıktı. Bu yüzden oyun ham StepsRecord kayıtlarını okur, kaynak başına bir toplam kurar, gün için tek kaynak kullanır, geç eşitleme için 14 günü yeniden okur ve kilitli veritabanında yeniden dener.",
        src=("Uydurma bir günün sütunları: saat uygulaması 8.400 adım, telefon sayacı 6.100, sağlık uygulaması 5.400; gün toplanmadan 8.400 sayılır", "Kaynaklar neden toplanmaz: sayılar uydurma bir örnektir."),
        retry=("1,5, 3, 4,5 ve 6 saniyelik beklemelerle beş okuma denemesinin çizelgesi, sonra tümden başarısızlık", "Kilitli veritabanı için yeniden deneme basamakları."),
        head=["İzin", "Ne için", "Oyuncu reddederse"], rows=[["READ_STEPS", "Günlük toplam, oyunun çekirdeği", "Sayılacak adım olmaz"], ["READ_EXERCISE", "Bonus rozet için yürüyüş oturumlarını bulmak", "Yürüyüş rozetleri açılmaz"], ["READ_DISTANCE", "Aynı kaynaktan gelen yürüyüşe mesafe eşlemek", "Yürüyüş rozetleri açılmaz"]],
        cap="Manifestteki üç Health Connect okuma izni.",
        faq=[["Kilitli veritabanında bir okuma ne kadar bekleyebilir?", "Beşinci ve son denemeden önce 1,5, 3, 4,5 ve 6 saniyelik dört bekleme, toplam 15 saniye."]]),
    "es": dict(
        tldr="En mis pruebas, el total agregado de pasos de Health Connect salió algunos días más bajo que los registros del reloj. Por eso el juego lee los StepsRecord en bruto, calcula un total por fuente, usa una sola fuente por día, relee 14 días por las sincronizaciones tardías y reintenta si la base está bloqueada.",
        src=("Barras de un día inventado: app del reloj 8.400 pasos, contador del móvil 6.100, app de salud 5.400; el día usa 8.400 en vez de sumarlos", "Por qué no se suman las fuentes: las cifras son un ejemplo inventado."),
        retry=("Cronograma de cinco intentos de lectura con esperas de 1,5, 3, 4,5 y 6 segundos y luego fallo completo", "La escalera de reintentos con la base bloqueada."),
        head=["Permiso", "Para qué", "Si el jugador dice que no"], rows=[["READ_STEPS", "El total diario, el centro del juego", "No hay pasos que contar"], ["READ_EXERCISE", "Encontrar sesiones de caminata para una insignia extra", "Las insignias de caminata no se consiguen"], ["READ_DISTANCE", "Asignar distancia a una caminata de la misma fuente", "Las insignias de caminata no se consiguen"]],
        cap="Los tres permisos de lectura de Health Connect del manifiesto.",
        faq=[["¿Cuánto puede esperar una lectura con la base bloqueada?", "Hasta cuatro esperas de 1,5, 3, 4,5 y 6 segundos, 15 en total, antes del quinto y último intento."]]),
    "pt": dict(
        tldr="Nos meus testes, o total agregado de passos do Health Connect ficou em alguns dias abaixo dos registros do próprio relógio. Por isso o jogo lê os StepsRecord brutos, monta um total por fonte, usa uma fonte por dia, relê 14 dias por causa das sincronizações atrasadas e tenta de novo se o banco estiver bloqueado.",
        src=("Barras de um dia inventado: app do relógio 8.400 passos, contador do celular 6.100, app de saúde 5.400; o dia usa 8.400 em vez de somar", "Por que as fontes não são somadas: os números são um exemplo inventado."),
        retry=("Linha do tempo de cinco tentativas de leitura com esperas de 1,5, 3, 4,5 e 6 segundos e depois falha completa", "A escada de novas tentativas com o banco bloqueado."),
        head=["Permissão", "Para quê", "Se o jogador recusar"], rows=[["READ_STEPS", "O total diário, o centro do jogo", "Não há passos para contar"], ["READ_EXERCISE", "Achar sessões de caminhada para um distintivo extra", "Os distintivos de caminhada ficam fora de alcance"], ["READ_DISTANCE", "Ligar uma distância a uma caminhada da mesma fonte", "Os distintivos de caminhada ficam fora de alcance"]],
        cap="As três permissões de leitura do Health Connect no manifesto.",
        faq=[["Quanto tempo uma leitura pode esperar com o banco bloqueado?", "Até quatro esperas de 1,5, 3, 4,5 e 6 segundos, 15 no total, antes da quinta e última tentativa."]]),
}
for _l, _d in _D.items():
    _c = POST[_l]; _s = _c["sections"]
    assert len(_s) == 8, len(_s)
    _c["tldr"] = _d["tldr"]
    _s[2]["fig"] = {"img": "sources.{lang}.webp", "alt": _d["src"][0], "cap": _d["src"][1]}
    _s[5]["fig"] = {"img": "retry.{lang}.webp", "alt": _d["retry"][0], "cap": _d["retry"][1]}
    _s[6]["table"] = dict(head=_d["head"], rows=_d["rows"], cap=_d["cap"], rowhead=True)
    _c["faq"] += _d["faq"]
POST["updated"] = "2026-12-22"
