# Yazi: Play Games Saved Games: kucuk metin kaydi, "geriye gitmeyen" birlestirme ve ilk giriste yakalanan tuzaklar.
# Dayanak: Araclar/saved_games_sablon/PrefsSync.kt + PrefsSyncTest.kt, Bellvault/app/.../games/CloudSave.kt, Bellvault ui/Game.kt (applyCloud),
# Bellvault PROJE_NOTLARI.md (2.12.2026 DEVELOPER_ERROR / imza SHA-1 dersi).
POST = {"tags": ["android", "devlog"],
    "id": "saved-games-merge-never-backwards", "app": None, "date": "2026-12-03",
    "en": {
        "slug": "play-games-saved-games-merge-that-never-moves-progress-backwards",
        "title": "Play Games Saved Games: A Merge That Never Goes Backwards",
        "desc": "How I sync small games with Play Games Saved Games: a text snapshot, merge rules for counters, flags and sets, and the sign-in traps found on first run.",
        "intro": "Saved Games looks simple: open a snapshot, read it, write it. The hard part is what happens when two phones have played different amounts. I keep game progress as a small piece of text and merge it with rules that can only move forward. This post explains the format, the merge rules, when the sync runs, and the setup mistakes that made cloud saving silently do nothing on a fresh install.",
        "sections": [
            {"h": "One small text snapshot", "p": [
                "Play Games Saved Games stores a named snapshot, which is just bytes with a description. For my small games the whole progress fits in one snapshot called progress. I do not store a database or a screenshot, only a few lines of text. Each line is a key, a type letter and a value, such as a counter, a flag or a set of ids, and settings or half-finished rounds are left out on purpose.",
                "Keeping it this small has two benefits. It is cheap to read and write on every sync, and it is easy to reason about. If a value is not in the text, the sync cannot break it.",
                "When I open the snapshot I ask for the policy that keeps the most recently modified copy if the cloud ever finds two versions. That only decides which bytes win at the storage level. The real decision about what the player keeps happens in my own code, one step later."]},
            {"h": "The sync is read, merge, write", "p": [
                "A sync opens the snapshot, reads the remote text, hands it to a merge function and writes back whatever that function returns. If the function returns nothing, the snapshot is discarded and nothing is written. The merge runs on the main thread, so it may update the screen state directly, and the file work itself runs on a background dispatcher.",
                "The merge function never trusts either side. It takes the local values and the remote values and produces a third set that is at least as good as both. Because the result goes back to the cloud, the next phone to sync starts from a state that already contains everything this phone knew.",
                "If the player is not signed in to Play Games, the sync simply returns. There is no error message and no dialog, which is what you want in a game, and also what makes problems hard to see. More on that below."]},
            {"h": "Four rules that cannot lose progress", "ul": [
                "MAX for counters and records: games played, best scores and similar numbers keep the larger value.",
                "MIN for best times: the smaller positive value wins, and a zero means no time yet and never beats a real one.",
                "OR for flags: a tutorial seen or a level completed on either phone stays true.",
                "UNION for sets: items collected on either phone are all kept, so two phones that found different things end up with both."],
             "p2": ["Streaks need more care. A streak is a pair of values, the last day played and the length. Merging them separately could produce a last day from one phone and a length from the other. So I treat them as a pair: the side with the later last day supplies both numbers, and if the days are equal, the larger length wins. A test named streakPairComesFromNewestDay covers exactly this, and another one, neverGoesBackwards, checks that every other rule keeps the larger or combined result."]},
            {"h": "Applying the result without surprising the player", "p": [
                "On the phone, the merged result is written to local storage only if it differs from what is already there. If nothing changed, nothing is rewritten and the screen is not disturbed. When something did change, a callback tells the interface to read its state again.",
                "In one game I apply the cloud copy only when it is clearly ahead, meaning it records more plays or a later gift day than the phone, and only while the player is in the lobby and not in the middle of a spin. A state change during play would be a worse experience than waiting a few seconds.",
                "Because the merge can only increase things, a reinstall or a second device can never turn a good save into a worse one. The worst case is that an old device catches up the next time it syncs."]},
            {"h": "When the sync runs", "p": [
                "I sync when the game comes to the foreground and when the player returns to a quiet moment, such as the lobby, after progress has changed. A sync that happened less than twenty seconds ago is skipped, unless the action is a forced one such as a reset, so that a player who flicks between screens does not cause a burst of requests.",
                "In debug builds the cloud save is switched off entirely. The Play Games credentials are tied to the store package name and its signing key, so a debug build with a different package name cannot sign in anyway, and an attempt would only add noise to the logs."]},
            {"h": "Traps on the first real test", "p": [
                "On the first reinstall test of a new game, the balance came back as a fresh start. The cloud save did nothing. Nothing appeared in the logs from my own code, because a failed sign-in returns silently. The system log, however, had a clear line: DEVELOPER_ERROR, with the certificate fingerprint of the installed app printed under it.",
                "The fingerprint was not the one I had registered. The Play Console shows more than one app signing key, and I had copied the one listed first, not the one the installed app actually used. Registering a second OAuth client with the fingerprint from the log fixed it. The lesson: take the fingerprint from the device log, not from memory of which key you think is in use.",
                "Another trap is the game settings status. While the Play Games project is still a draft, only listed testers can sign in. Publishing the game settings in the Play Console takes effect immediately and does not wait for the app to go to production.",
                "When it finally worked, the order looked odd at first: the game opened with the starting balance, gave the daily gift, and a few seconds later the saved balance arrived. That is normal, because reading the cloud is asynchronous and the merge keeps the larger values, so the gift is not added twice."]},
            {"h": "A short checklist", "ul": [
                "Keep the snapshot to a few lines of text and exclude settings and half-finished rounds.",
                "Choose a merge rule per key: MAX, MIN, OR, UNION, and treat paired values together.",
                "Write unit tests for the merge, including a streak pair and a case where each side leads in a different field.",
                "Log the sign-in result somewhere you can see it, or a silent failure will look like a working feature.",
                "On the first device test, read the fingerprint printed by DEVELOPER_ERROR and compare it with the one in the OAuth client."]},
        ],
        "faq": [
            ["What is a Saved Games snapshot?", "A named blob of bytes with a description that Play Games stores for the signed-in player, readable on any of their devices."],
            ["Why merge instead of letting the newest save win?", "The newest copy can be the one with less progress, for example after a reinstall. A merge keeps the larger values from both."],
            ["Why does a failed sign-in show no error?", "The sync simply returns when the player is not authenticated, so you must log the result yourself to see it."],
            ["Does publishing the game settings wait for the app release?", "No. Publishing the Play Games settings applies immediately and is separate from the app's production release."],
            ["Why did the restored balance arrive a few seconds late?", "Reading the cloud is asynchronous, so the game shows local state first and applies the merged result when it arrives."],
        ],
    },
    "tr": {
        "slug": "play-games-saved-games-ilerlemeyi-geriye-goturmeyen-birlestirme",
        "title": "Play Games Saved Games: İlerlemeyi Geri Götürmeyen Birleştirme",
        "desc": "Küçük oyunlarda Play Games Saved Games eşitlemesi: metin kaydı, sayaç, bayrak ve küme birleştirme kuralları ve ilk denemede yakalanan giriş tuzakları.",
        "intro": "Saved Games basit görünür: kaydı aç, oku, yaz. Zor olan, iki telefonun farklı miktarda oynamış olmasıdır. Ben oyun ilerlemesini küçük bir metin olarak tutuyorum ve yalnızca ileri gidebilen kurallarla birleştiriyorum. Bu yazıda biçimi, birleştirme kurallarını, eşitlemenin ne zaman çalıştığını ve yeni kurulumda bulut kaydını sessizce işlemez bırakan kurulum hatalarını anlatıyorum.",
        "sections": [
            {"h": "Tek bir küçük metin kaydı", "p": [
                "Play Games Saved Games adı olan bir kayıt (snapshot) tutar; bu, açıklaması olan bir bayt dizisinden ibarettir. Küçük oyunlarımda bütün ilerleme \"progress\" adlı tek bir kayda sığıyor. Veritabanı ya da ekran görüntüsü saklamıyorum, yalnızca birkaç satır metin. Her satır bir anahtar, bir tür harfi ve bir değerdir: sayaç, bayrak ya da kimlik kümesi. Ayarlar ve yarım kalmış turlar bilerek dışarıda bırakılır.",
                "Bu kadar küçük tutmanın iki yararı var. Her eşitlemede okumak ve yazmak ucuz, ve kafada tutması kolay. Bir değer metinde yoksa eşitleme onu bozamaz.",
                "Kaydı açarken bulut iki sürüm bulursa en son değiştirileni tutan ilkeyi istiyorum. Bu yalnızca depolama düzeyinde hangi baytların kazanacağını belirler. Oyuncunun neyi koruyacağına dair asıl karar bir adım sonra, kendi kodumda verilir.",
                "Metin biçimi bilerek düz tutuldu: satır başına bir anahtar, sıralı yazılmış. Böylece iki sürümü gözle karşılaştırmak, bir hatayı günlükte okumak ve ileride bir anahtarı eklemek ya da çıkarmak kolay. Okuyucu tanımadığı bir anahtarı ya da türü atlar, yani eski bir sürümle yazılmış bir kayıt yeni bir sürümü çökertmez."]},
            {"h": "Eşitleme: oku, birleştir, yaz", "p": [
                "Eşitleme kaydı açar, uzaktaki metni okur, birleştirme işlevine verir ve işlevin döndürdüğünü geri yazar. İşlev hiçbir şey döndürmezse kayıt atılır ve bir şey yazılmaz. Birleştirme ana iş parçacığında çalışır; bu yüzden ekran durumuna doğrudan dokunabilir. Dosya işleri ise arka plandaki bir dağıtıcıda yürür.",
                "Birleştirme işlevi iki tarafa da güvenmez. Yerel ve uzak değerleri alır, ikisi kadar iyi üçüncü bir küme üretir. Sonuç buluta geri gittiği için eşitleyen bir sonraki telefon, bu telefonun bildiği her şeyi zaten içeren bir durumdan başlar.",
                "Oyuncu Play Games'e giriş yapmamışsa eşitleme sessizce geri döner. Hata mesajı da pencere de yoktur; bir oyunda istenen budur, ama sorunların görülmesini zorlaştıran da budur. Aşağıda buna döneceğim."]},
            {"h": "İlerlemeyi kaybettirmeyen dört kural", "ul": [
                "Sayaçlar ve rekorlar için MAX: oynanan oyun sayısı, en iyi skor gibi değerlerde büyük olan kalır.",
                "En iyi süreler için MIN: küçük pozitif değer kazanır; sıfır \"henüz süre yok\" demektir ve gerçek bir süreyi asla geçmez.",
                "Bayraklar için OR: iki telefondan birinde görülmüş bir öğretici ya da tamamlanmış bir bölüm doğru kalır.",
                "Kümeler için UNION: iki telefonda toplananların hepsi korunur; farklı şeyler bulmuş iki telefon ikisini de alır."],
             "p2": ["Seriler daha dikkatli ister. Seri iki değerden oluşur: son oynanan gün ve uzunluk. Bunları ayrı ayrı birleştirmek bir telefondan son günü, ötekinden uzunluğu verebilir. Bu yüzden onları çift olarak ele alıyorum: son günü daha yeni olan taraf iki sayıyı birden verir, günler eşitse büyük uzunluk kazanır. streakPairComesFromNewestDay adlı bir test tam bunu denetler; neverGoesBackwards adlı bir başkası da diğer kuralların büyük ya da birleşik sonucu koruduğunu doğrular."]},
            {"h": "Sonucu oyuncuyu şaşırtmadan uygulamak", "p": [
                "Telefonda birleşik sonuç, zaten orada olandan farklıysa yerel depoya yazılır. Hiçbir şey değişmediyse yeniden yazılmaz ve ekran rahatsız edilmez. Bir şey değiştiyse bir geri çağırma arayüze durumunu yeniden okumasını söyler.",
                "Bir oyunda bulut kopyasını yalnızca açıkça ilerideyse uyguluyorum: telefondakinden daha çok oyun ya da daha yeni bir hediye günü kaydediyorsa, ve yalnızca oyuncu lobideyken, bir dönüşün ortasında değilken. Oyun sırasında durumun değişmesi, birkaç saniye beklemekten daha kötü bir deneyim olurdu.",
                "Birleştirme yalnız artırabildiği için yeniden kurulum ya da ikinci bir cihaz iyi bir kaydı asla daha kötüsüne çeviremez. En kötü durumda eski bir cihaz bir sonraki eşitlemede yetişir."]},
            {"h": "Eşitleme ne zaman çalışır?", "p": [
                "Oyun öne geldiğinde ve ilerleme değiştikten sonra oyuncu lobi gibi sakin bir ana döndüğünde eşitliyorum. Yirmi saniyeden az önce eşitleme yapıldıysa yenisi atlanır; sıfırlama gibi zorlamalı eylemler hariç. Ekranlar arasında hızla gezen bir oyuncu istek yağmuru yaratmasın diye. Bu küçük sınır, hem pili hem de bulut kotasını korur ve oyuncuya hiçbir şey kaybettirmez; çünkü ilerleme zaten her önemli olayda kendiliğinden eşitlenir.",
                "Hata ayıklama (debug) sürümlerinde bulut kaydı tamamen kapalıdır. Play Games kimlik bilgileri mağaza paket adına ve imzalama anahtarına bağlıdır; farklı paket adlı bir debug sürümü zaten giriş yapamaz ve deneme yalnızca günlüğe gürültü katardı."]},
            {"h": "İlk gerçek denemede yakalanan tuzaklar", "p": [
                "Yeni bir oyunun ilk yeniden kurulum denemesinde bakiye sıfırdan başlamış göründü. Bulut kaydı hiçbir şey yapmamıştı. Kendi kodumdan günlükte bir şey çıkmadı, çünkü başarısız giriş sessizce döner. Oysa sistem günlüğünde net bir satır vardı: DEVELOPER_ERROR ve altında kurulu uygulamanın sertifika parmak izi.",
                "Parmak izi benim kaydettiğim değildi. Play Console birden fazla uygulama imzalama anahtarı gösteriyor ve ben uygulamanın gerçekte kullandığını değil, en üstte listeleneni kopyalamıştım. Günlükteki parmak iziyle ikinci bir OAuth istemcisi kaydetmek sorunu çözdü. Ders: parmak izini hangi anahtarın kullanıldığına dair hafızadan değil, cihaz günlüğünden al.",
                "Bir başka tuzak oyun ayarlarının durumu. Play Games projesi taslakken yalnızca listedeki test kullanıcıları giriş yapabilir. Play Console'da oyun ayarlarını yayınlamak hemen geçerli olur, uygulamanın üretime çıkmasını beklemez.",
                "Sonunda çalıştığında sıra ilk bakışta tuhaf göründü: oyun başlangıç bakiyesiyle açıldı, günlük hediyeyi verdi ve birkaç saniye sonra kayıtlı bakiye geldi. Bu normaldir; bulutu okumak eşzamansızdır ve birleştirme büyük değerleri koruduğu için hediye iki kez eklenmez."]},
            {"h": "Kısa bir kontrol listesi", "ul": [
                "Kaydı birkaç satır metinle sınırla; ayarları ve yarım turları dışarıda bırak.",
                "Her anahtar için bir birleştirme kuralı seç: MAX, MIN, OR, UNION; çiftleri birlikte ele al.",
                "Birleştirme için birim testleri yaz; bir seri çifti ve her tarafın farklı bir alanda önde olduğu bir durum dahil.",
                "Giriş sonucunu görebileceğin bir yere yaz; yoksa sessiz bir hata çalışan bir özellik gibi görünür.",
                "İlk cihaz denemesinde DEVELOPER_ERROR'ın yazdığı parmak izini oku ve OAuth istemcisindekiyle karşılaştır.",
                "Silip yeniden kurarak denemeyi unutma: bulut kaydının işe yaradığını gösteren tek gerçek sınav budur."]},
        ],
        "faq": [
            ["Saved Games kaydı (snapshot) nedir?", "Play Games'in giriş yapmış oyuncu için sakladığı, açıklaması olan ve oyuncunun her cihazında okunabilen adlandırılmış bir bayt dizisidir."],
            ["Neden en yeni kayıt kazansın demek yerine birleştiriyorsun?", "En yeni kopya daha az ilerlemeli olan olabilir, örneğin yeniden kurulumdan sonra. Birleştirme iki taraftan da büyük değerleri korur."],
            ["Başarısız giriş neden hata göstermiyor?", "Oyuncu doğrulanmamışsa eşitleme sessizce geri döner; sonucu görmek için kendin günlüğe yazmalısın."],
            ["Oyun ayarlarını yayınlamak uygulamanın çıkışını bekler mi?", "Hayır. Play Games ayarlarını yayınlamak hemen geçerli olur ve uygulamanın üretim sürümünden ayrıdır."],
            ["Geri yüklenen bakiye neden birkaç saniye geç geldi?", "Bulutu okumak eşzamansızdır; oyun önce yerel durumu gösterir, birleşik sonuç gelince uygular."],
        ],
    },
    "es": {
        "slug": "play-games-saved-games-una-fusion-que-nunca-retrocede-el-progreso",
        "title": "Play Games Saved Games: una fusión que nunca retrocede",
        "desc": "Cómo sincronizo juegos con Play Games Saved Games: una instantánea de texto, reglas de fusión para contadores y conjuntos, y las trampas del primer inicio.",
        "intro": "Saved Games parece simple: abrir una instantánea, leerla, escribirla. Lo difícil es lo que pasa cuando dos teléfonos han jugado cantidades distintas. Guardo el progreso como un texto pequeño y lo fusiono con reglas que solo pueden avanzar. Este artículo explica el formato, las reglas de fusión, cuándo se sincroniza y los errores de configuración que dejaron el guardado en la nube sin hacer nada, en silencio, en una instalación nueva.",
        "sections": [
            {"h": "Una instantánea pequeña de texto", "p": [
                "Play Games Saved Games guarda una instantánea con nombre, que no es más que bytes con una descripción. En mis juegos pequeños todo el progreso cabe en una sola instantánea llamada progress. No guardo una base de datos ni una captura, solo unas líneas de texto. Cada línea es una clave, una letra de tipo y un valor: un contador, una bandera o un conjunto de identificadores. Los ajustes y las partidas a medias se dejan fuera a propósito.",
                "Mantenerlo tan pequeño tiene dos ventajas. Leer y escribir en cada sincronización es barato y es fácil razonar sobre ello. Si un valor no está en el texto, la sincronización no puede romperlo.",
                "Al abrir la instantánea pido la política que conserva la copia modificada más recientemente si la nube encuentra dos versiones. Eso solo decide qué bytes ganan a nivel de almacenamiento. La decisión real sobre lo que conserva el jugador se toma en mi propio código, un paso más tarde."]},
            {"h": "Sincronizar es leer, fusionar y escribir", "p": [
                "Una sincronización abre la instantánea, lee el texto remoto, se lo pasa a una función de fusión y escribe lo que esa función devuelva. Si no devuelve nada, la instantánea se descarta y no se escribe nada. La fusión se ejecuta en el hilo principal, así que puede actualizar directamente el estado de la pantalla, y el trabajo de archivo corre en un despachador en segundo plano.",
                "La función de fusión no se fía de ninguno de los dos lados. Toma los valores locales y los remotos y produce un tercer conjunto que es al menos tan bueno como ambos. Como el resultado vuelve a la nube, el siguiente teléfono que sincronice parte de un estado que ya contiene todo lo que sabía este.",
                "Si el jugador no ha iniciado sesión en Play Games, la sincronización simplemente termina. No hay mensaje de error ni diálogo, que es lo que quieres en un juego, y también lo que hace difíciles de ver los problemas. Más abajo vuelvo sobre esto."]},
            {"h": "Cuatro reglas que no pueden perder progreso", "ul": [
                "MAX para contadores y récords: partidas jugadas, mejores puntuaciones y similares conservan el valor mayor.",
                "MIN para mejores tiempos: gana el menor valor positivo, y un cero significa que aún no hay tiempo y nunca supera a uno real.",
                "OR para banderas: un tutorial visto o un nivel completado en cualquiera de los teléfonos sigue siendo verdadero.",
                "UNION para conjuntos: se conserva todo lo recogido en cualquiera de los teléfonos, de modo que dos teléfonos que encontraron cosas distintas acaban con ambas."],
             "p2": ["Las rachas piden más cuidado. Una racha es un par de valores: el último día jugado y la longitud. Fusionarlos por separado podría dar el último día de un teléfono y la longitud del otro. Por eso los trato como un par: el lado con el último día más reciente aporta ambos números, y si los días son iguales gana la longitud mayor. Una prueba llamada streakPairComesFromNewestDay cubre exactamente esto, y otra, neverGoesBackwards, comprueba que las demás reglas conservan el resultado mayor o combinado."]},
            {"h": "Aplicar el resultado sin sorprender al jugador", "p": [
                "En el teléfono, el resultado fusionado se escribe en el almacenamiento local solo si difiere de lo que ya hay. Si nada cambió, no se reescribe nada y no se molesta a la pantalla. Cuando algo cambió, una función de retorno le dice a la interfaz que vuelva a leer su estado.",
                "En un juego aplico la copia de la nube solo cuando va claramente por delante, es decir, cuando registra más partidas o un día de regalo más reciente que el teléfono, y solo mientras el jugador está en el vestíbulo y no en medio de una tirada. Un cambio de estado durante el juego sería peor experiencia que esperar unos segundos.",
                "Como la fusión solo puede aumentar valores, una reinstalación o un segundo dispositivo nunca pueden convertir una buena partida guardada en una peor. En el peor caso, un dispositivo antiguo se pone al día en su próxima sincronización."]},
            {"h": "Cuándo se sincroniza", "p": [
                "Sincronizo cuando el juego pasa a primer plano y cuando el jugador vuelve a un momento tranquilo, como el vestíbulo, después de que el progreso haya cambiado. Si hubo una sincronización hace menos de veinte segundos se omite la nueva, salvo en acciones forzadas como un reinicio, para que quien salta entre pantallas no provoque una ráfaga de peticiones.",
                "En las compilaciones de depuración el guardado en la nube está desactivado por completo. Las credenciales de Play Games están ligadas al nombre del paquete de la tienda y a su clave de firma, así que una compilación de depuración con otro nombre de paquete no puede iniciar sesión de todos modos, y intentarlo solo añadiría ruido a los registros."]},
            {"h": "Trampas de la primera prueba real", "p": [
                "En la primera prueba de reinstalación de un juego nuevo, el saldo volvió como un inicio desde cero. El guardado en la nube no hizo nada. No apareció nada de mi propio código en los registros, porque un inicio de sesión fallido termina en silencio. Sin embargo, el registro del sistema tenía una línea clara: DEVELOPER_ERROR, con la huella del certificado de la app instalada debajo.",
                "La huella no era la que yo había registrado. Play Console muestra más de una clave de firma de la app, y yo había copiado la que aparece primero, no la que la app instalada usaba de verdad. Registrar un segundo cliente OAuth con la huella del registro lo arregló. La lección: toma la huella del registro del dispositivo, no de la memoria de qué clave crees que se usa.",
                "Otra trampa es el estado de los ajustes del juego. Mientras el proyecto de Play Games es un borrador, solo los probadores de la lista pueden iniciar sesión. Publicar los ajustes del juego en Play Console surte efecto de inmediato y no espera a que la app llegue a producción.",
                "Cuando por fin funcionó, el orden parecía raro al principio: el juego se abrió con el saldo inicial, dio el regalo diario y unos segundos después llegó el saldo guardado. Es normal, porque leer la nube es asíncrono y la fusión conserva los valores mayores, así que el regalo no se suma dos veces."]},
            {"h": "Una lista breve", "ul": [
                "Reduce la instantánea a unas líneas de texto y deja fuera los ajustes y las partidas a medias.",
                "Elige una regla de fusión por clave: MAX, MIN, OR, UNION, y trata juntos los valores en pareja.",
                "Escribe pruebas unitarias de la fusión, incluida una pareja de racha y un caso en que cada lado va por delante en un campo distinto.",
                "Registra el resultado del inicio de sesión donde puedas verlo, o un fallo silencioso parecerá una función que funciona.",
                "En la primera prueba en un dispositivo, lee la huella que muestra DEVELOPER_ERROR y compárala con la del cliente OAuth."]},
        ],
        "faq": [
            ["¿Qué es una instantánea de Saved Games?", "Un bloque de bytes con nombre y descripción que Play Games guarda para el jugador con sesión iniciada y que se puede leer en cualquiera de sus dispositivos."],
            ["¿Por qué fusionar en lugar de dejar ganar la copia más reciente?", "La copia más reciente puede ser la de menos progreso, por ejemplo tras una reinstalación. La fusión conserva los valores mayores de ambas."],
            ["¿Por qué un inicio de sesión fallido no muestra error?", "La sincronización termina sin más cuando el jugador no está autenticado, así que debes registrar el resultado tú mismo para verlo."],
            ["¿Publicar los ajustes del juego espera al lanzamiento de la app?", "No. Publicar los ajustes de Play Games surte efecto de inmediato y es independiente del lanzamiento a producción."],
            ["¿Por qué el saldo restaurado llegó unos segundos tarde?", "Leer la nube es asíncrono, así que el juego muestra primero el estado local y aplica el resultado fusionado cuando llega."],
        ],
    },
    "pt": {
        "slug": "play-games-saved-games-uma-mesclagem-que-nunca-volta-atras",
        "title": "Play Games Saved Games: uma mesclagem que nunca volta atrás",
        "desc": "Como sincronizo jogos com o Play Games Saved Games: instantâneo de texto, regras de mesclagem para contadores e conjuntos e armadilhas do primeiro teste.",
        "intro": "O Saved Games parece simples: abrir um instantâneo, ler, gravar. O difícil é o que acontece quando dois telefones jogaram quantidades diferentes. Guardo o progresso como um texto pequeno e o mesclo com regras que só podem avançar. Este artigo explica o formato, as regras de mesclagem, quando a sincronização acontece e os erros de configuração que deixaram o salvamento na nuvem sem fazer nada, em silêncio, numa instalação nova.",
        "sections": [
            {"h": "Um instantâneo pequeno de texto", "p": [
                "O Play Games Saved Games guarda um instantâneo com nome, que é só uma sequência de bytes com uma descrição. Nos meus jogos pequenos, todo o progresso cabe em um único instantâneo chamado progress. Não guardo banco de dados nem captura de tela, apenas algumas linhas de texto. Cada linha tem uma chave, uma letra de tipo e um valor: um contador, um sinalizador ou um conjunto de identificadores. Configurações e partidas pela metade ficam de fora de propósito.",
                "Manter tão pequeno traz duas vantagens. Ler e gravar a cada sincronização é barato e é fácil raciocinar sobre isso. Se um valor não está no texto, a sincronização não pode quebrá-lo.",
                "Ao abrir o instantâneo, peço a política que mantém a cópia modificada mais recentemente se a nuvem encontrar duas versões. Isso só decide quais bytes vencem no nível do armazenamento. A decisão real sobre o que o jogador conserva é tomada no meu próprio código, um passo depois."]},
            {"h": "Sincronizar é ler, mesclar e gravar", "p": [
                "Uma sincronização abre o instantâneo, lê o texto remoto, entrega a uma função de mesclagem e grava o que essa função devolver. Se ela não devolver nada, o instantâneo é descartado e nada é gravado. A mesclagem roda na thread principal, então pode atualizar diretamente o estado da tela, e o trabalho com arquivos corre num despachante em segundo plano.",
                "A função de mesclagem não confia em nenhum dos lados. Ela pega os valores locais e os remotos e produz um terceiro conjunto que é pelo menos tão bom quanto os dois. Como o resultado volta para a nuvem, o próximo telefone a sincronizar parte de um estado que já contém tudo o que este sabia.",
                "Se o jogador não está conectado ao Play Games, a sincronização simplesmente retorna. Não há mensagem de erro nem diálogo, que é o que se quer num jogo, e também o que torna os problemas difíceis de ver. Volto a isso mais adiante."]},
            {"h": "Quatro regras que não podem perder progresso", "ul": [
                "MAX para contadores e recordes: partidas jogadas, melhores pontuações e similares ficam com o valor maior.",
                "MIN para melhores tempos: vence o menor valor positivo, e zero significa que ainda não há tempo e nunca supera um tempo real.",
                "OR para sinalizadores: um tutorial visto ou um nível concluído em qualquer dos telefones continua verdadeiro.",
                "UNION para conjuntos: tudo o que foi coletado em qualquer telefone é mantido, de modo que dois telefones que encontraram coisas diferentes ficam com as duas."],
             "p2": ["Sequências pedem mais cuidado. Uma sequência é um par de valores: o último dia jogado e o tamanho. Mesclá-los separadamente poderia dar o último dia de um telefone e o tamanho do outro. Por isso os trato como par: o lado com o último dia mais recente fornece os dois números e, se os dias forem iguais, vence o tamanho maior. Um teste chamado streakPairComesFromNewestDay cobre exatamente isso, e outro, neverGoesBackwards, verifica que as demais regras mantêm o resultado maior ou combinado."]},
            {"h": "Aplicar o resultado sem surpreender o jogador", "p": [
                "No telefone, o resultado mesclado só é gravado no armazenamento local se for diferente do que já existe. Se nada mudou, nada é regravado e a tela não é incomodada. Quando algo mudou, um retorno de chamada avisa a interface para reler o seu estado.",
                "Em um jogo aplico a cópia da nuvem somente quando ela está claramente à frente, ou seja, quando registra mais partidas ou um dia de presente mais recente que o telefone, e apenas enquanto o jogador está no saguão e não no meio de um giro. Mudar o estado durante o jogo seria pior do que esperar alguns segundos.",
                "Como a mesclagem só pode aumentar valores, uma reinstalação ou um segundo aparelho nunca transformam um bom salvamento em um pior. No pior caso, um aparelho antigo se atualiza na próxima sincronização."]},
            {"h": "Quando a sincronização acontece", "p": [
                "Sincronizo quando o jogo vai para o primeiro plano e quando o jogador volta a um momento tranquilo, como o saguão, depois que o progresso mudou. Se houve uma sincronização há menos de vinte segundos, a nova é ignorada, exceto em ações forçadas como uma redefinição, para que quem pula entre telas não cause uma rajada de pedidos.",
                "Nas compilações de depuração, o salvamento na nuvem fica totalmente desligado. As credenciais do Play Games estão ligadas ao nome do pacote da loja e à sua chave de assinatura, então uma compilação de depuração com outro nome de pacote não consegue entrar de qualquer forma, e tentar só acrescentaria ruído aos registros."]},
            {"h": "Armadilhas do primeiro teste real", "p": [
                "No primeiro teste de reinstalação de um jogo novo, o saldo voltou como um começo do zero. O salvamento na nuvem não fez nada. Nada do meu código apareceu nos registros, porque um login que falha termina em silêncio. Já o registro do sistema tinha uma linha clara: DEVELOPER_ERROR, com a impressão digital do certificado do app instalado logo abaixo.",
                "A impressão digital não era a que eu tinha registrado. O Play Console mostra mais de uma chave de assinatura do app, e eu havia copiado a listada primeiro, não a que o app instalado realmente usava. Registrar um segundo cliente OAuth com a impressão digital do registro resolveu. A lição: pegue a impressão digital do registro do aparelho, não da memória de qual chave você acha que está em uso.",
                "Outra armadilha é o status das configurações do jogo. Enquanto o projeto do Play Games é um rascunho, só os testadores da lista conseguem entrar. Publicar as configurações do jogo no Play Console vale imediatamente e não espera o app ir para a produção.",
                "Quando finalmente funcionou, a ordem parecia estranha de início: o jogo abriu com o saldo inicial, deu o presente diário e, alguns segundos depois, chegou o saldo salvo. Isso é normal, porque ler a nuvem é assíncrono e a mesclagem mantém os valores maiores, então o presente não é somado duas vezes."]},
            {"h": "Uma lista curta", "ul": [
                "Reduza o instantâneo a poucas linhas de texto e deixe de fora configurações e partidas pela metade.",
                "Escolha uma regra de mesclagem por chave: MAX, MIN, OR, UNION, e trate juntos os valores em par.",
                "Escreva testes unitários da mesclagem, incluindo um par de sequência e um caso em que cada lado está à frente em um campo diferente.",
                "Registre o resultado do login num lugar onde você possa vê-lo, ou uma falha silenciosa vai parecer um recurso funcionando.",
                "No primeiro teste em aparelho, leia a impressão digital mostrada pelo DEVELOPER_ERROR e compare com a do cliente OAuth."]},
        ],
        "faq": [
            ["O que é um instantâneo do Saved Games?", "Um bloco de bytes com nome e descrição que o Play Games guarda para o jogador conectado e que pode ser lido em qualquer um dos seus aparelhos."],
            ["Por que mesclar em vez de deixar a cópia mais recente vencer?", "A cópia mais recente pode ser a de menos progresso, por exemplo após uma reinstalação. A mesclagem mantém os valores maiores de ambas."],
            ["Por que um login que falha não mostra erro?", "A sincronização simplesmente retorna quando o jogador não está autenticado, então você precisa registrar o resultado você mesmo para vê-lo."],
            ["Publicar as configurações do jogo espera o lançamento do app?", "Não. Publicar as configurações do Play Games vale imediatamente e é independente do lançamento em produção."],
            ["Por que o saldo restaurado chegou alguns segundos depois?", "Ler a nuvem é assíncrono, então o jogo mostra primeiro o estado local e aplica o resultado mesclado quando ele chega."],
        ],
    },
}
