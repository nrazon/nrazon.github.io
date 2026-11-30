# Yazi: java.time / org.json / Locale kullanan Android kodunu ortak Kotlin'e tasimak. Kaynak: Astrolings/shared/.../sky/Dates.kt, content/Banka.kt, androidHostTest/GoldenTest.kt, Astrolings/PROJE_NOTLARI.md.
POST = {"tags": ["ios", "android", "devlog"],
    "id": "kmp-dates-without-java-time", "app": "astrolings", "date": "2026-11-30",
    "en": {
        "slug": "java-time-to-kotlin-multiplatform-what-i-wrote-by-hand",
        "title": "java.time to Kotlin Multiplatform: What I Wrote by Hand",
        "desc": "Moving Android date code to shared Kotlin: kotlinx-datetime, Turkish month names, the ISO week key, a small year-month type and golden tests.",
        "intro": "My horoscope and moon app was written for Android with java.time, org.json and a Turkish Locale. Shared Kotlin code has none of those. This is what replaced each piece, which parts I wrote myself and how I checked that users see exactly the same text as before.",
        "sections": [
            {"h": "Three Android habits that do not travel", "p": [
                "Code in the common source set of a Kotlin Multiplatform project cannot import java packages. The compiler says so quickly, but the list of places is longer than expected. Dates are the obvious one. Less obvious are the Turkish month and day names that came from Locale, the String.format calls that padded numbers, and the JSON files that were read with org.json, a class set that ships with Android and not with iOS.",
                "I replaced java.time with kotlinx-datetime for dates and kotlin.time.Instant for moments, and org.json with kotlinx-serialization. For everything else I wrote a small file of date helpers. That file is under a hundred lines and it is the only place where the app knows how Turkish dates look."]},
            {"h": "Names of months and days: just write them down", "p": [
                "The old code asked the system for the Turkish name of a month. Common code has no such formatter that I wanted to depend on, so the twelve month names and seven day names are now two constant lists. Extension properties on LocalDate give the name for a date: one for the month, one for the weekday.",
                "Writing nineteen words by hand sounds like a step backwards. It has two advantages. The output can no longer change because a phone has different locale data, and the iPhone and Android versions cannot disagree. The app is Turkish only, so there is nothing to translate. If it had several languages I would put these lists next to the other translated strings."],
                "p2": ["The same thinking applies to upper casing. In Turkish the upper case of i is İ and the upper case of the dotless ı is I. A tiny function handles those two letters and leaves every other character to the standard rule."]},
            {"h": "The ISO week key", "p": [
                "The app downloads a themed content pack for each week and names it by a key such as 2026-W46. The old code used the week based year and week of year fields from java.time. I rebuilt it from the rule behind the ISO 8601 definition: a week belongs to the year that contains its Thursday.",
                "So the function first finds the Thursday of the week by adding four minus the weekday number, where Monday is one. The year of that Thursday is the year of the key. The week number is the day of year of the Thursday, minus one, divided by seven, plus one. That is the whole algorithm, three lines of arithmetic.",
                "The trap this avoids is the turn of the year. The first of January 2027 is a Friday. Its Thursday is the last day of 2026, so the key is 2026-W53, not 2027-W01. Code that takes the calendar year of the date itself gets this wrong once every few years, which is exactly the kind of bug that nobody tests in November."]},
            {"h": "A small year and month type", "p": [
                "The sky screen shows a month calendar of moon phases and lets you step to the next or previous month. The old code used YearMonth. In the shared module I wrote a data class with a year, a month and three things the screen actually needs: the length of the month, the date of a given day and a way to add months.",
                "Adding months converts the pair into one running month number, adds the offset and splits it again, with floor division so that negative steps behave. Month length is a short when expression plus the usual leap year rule. A birthday picker needs February to allow the twenty ninth even without a year, so there is a second function for the maximum day of a month."],
                "p2": ["None of this is a claim about what the libraries can or cannot do. I wanted a type with exactly these operations and a text form of year, dash, month, because that string is also used as a key."]},
            {"h": "From org.json to a handful of extensions", "p": [
                "The text bank behind the daily readings is a set of JSON files. The old code walked them with getJSONObject, getJSONArray and optString. Rewriting every call site to a new style would have meant touching a lot of lines that had no bugs.",
                "Instead I added a few extension functions on JsonObject with short names: obj, arr and str for required values, and optObj, optArr and optStr for optional ones. The required ones throw when a key is missing, as before. The optional string returns an empty string when the key is absent or explicitly null. The call sites then read almost like the old ones, which made the change easy to review."]},
            {"h": "Rounding and number padding", "p": [
                "Two more small things were hiding in the old code. One was String.format with two digits, now a function called pad2. The other was rounding. The old code rounded halves away from zero when it turned a value into a whole number, so I wrote that rule explicitly instead of picking whichever rounding function looked right.",
                "Differences like these never crash. They change a number by one on a few days of the year, and a returning user notices before you do."]},
            {"h": "Proving that nothing changed", "p": [
                "Before touching the code I made the old Android version write down what it produced. For every day from November 2026 to the end of 2027 and for all twelve signs, it recorded a short hash of every field of the daily reading. It also saved a few complete texts, and the times of moon sign changes, new and full moons and planetary retrograde changes.",
                "Those files now sit next to the tests. The shared code must produce the same lines, and when it does not, the failure names the file and the line number. The test fixes the time zone to Istanbul, so it gives the same result on any machine. When I change the text bank on purpose, an environment variable rewrites the expected files, after I have looked at the difference.",
                "This is the part I would repeat in any rewrite. Reading the new code carefully is useful. Comparing its output with the old code on more than four hundred days is evidence."]},
        ],
        "faq": [
            ["Can common Kotlin code use java.time?", "No. Code in the common source set cannot import java packages. Use kotlinx-datetime and kotlin.time, or write the few helpers you need."],
            ["How do I compute an ISO week number by hand?", "Take the Thursday of the week. Its year is the week year, and the week number is (day of year of that Thursday minus 1) divided by 7, plus 1."],
            ["What is a golden test?", "A test that compares current output with output saved earlier from a version you trust. It is very useful during a rewrite."],
            ["Do I have to replace org.json?", "Only in shared code. org.json can stay in Android only modules, but common code needs a multiplatform parser such as kotlinx-serialization."],
        ],
    },
    "tr": {
        "slug": "java-time-dan-kotlin-multiplatform-a-elle-yazdiklarim",
        "title": "java.time'dan Kotlin Multiplatform'a: Elle Yazdıklarım",
        "desc": "Android tarih kodunu ortak Kotlin'e taşımak: kotlinx-datetime, Türkçe ay adları, ISO hafta anahtarı, küçük bir yıl-ay türü ve altın testler.",
        "intro": "Burç ve ay uygulamam Android için java.time, org.json ve Türkçe Locale ile yazılmıştı. Ortak Kotlin kodunda bunların hiçbiri yok. Her parçanın yerine ne koyduğumu, hangilerini kendim yazdığımı ve kullanıcının eskisiyle birebir aynı metni gördüğünü nasıl doğruladığımı anlatıyorum.",
        "sections": [
            {"h": "Taşınamayan üç Android alışkanlığı", "p": [
                "Kotlin Multiplatform projesinde ortak kaynak kümesindeki kod java paketlerini içe aktaramaz. Derleyici bunu hemen söyler ama düzeltilecek yerlerin listesi beklenenden uzundur. Tarihler bunların en belirgini. Daha az göze çarpanlar ise Locale'den gelen Türkçe ay ve gün adları, sayıları sıfırla dolduran String.format çağrıları ve org.json ile okunan JSON dosyaları. org.json Android ile birlikte gelir, iOS'ta yoktur.",
                "Tarihler için java.time yerine kotlinx-datetime, anlar için kotlin.time.Instant, org.json yerine de kotlinx-serialization kullandım. Geri kalan her şey için küçük bir tarih yardımcıları dosyası yazdım. Dosya yüz satırın altında ve uygulamanın Türkçe tarihin nasıl göründüğünü bildiği tek yer orası."]},
            {"h": "Ay ve gün adları: doğrudan yazmak", "p": [
                "Eski kod bir ayın Türkçe adını sisteme soruyordu. Ortak kodda bunun için bağımlı olmak istediğim bir biçimlendirici yoktu, bu yüzden on iki ay adı ve yedi gün adı artık iki sabit liste. LocalDate üzerindeki uzantı özellikleri bir tarih için ay ve gün adını veriyor.",
                "On dokuz kelimeyi elle yazmak geriye gidiş gibi görünebilir. Oysa iki yararı var. Bir telefonun yerel ayar verisi farklı diye çıktı artık değişemiyor ve iPhone ile Android sürümleri birbirinden ayrılamıyor. Uygulama yalnız Türkçe olduğu için çevrilecek bir şey de yok. Birkaç dili olsaydı bu listeleri diğer çeviri metinlerinin yanına koyardım."],
                "p2": ["Büyük harfe çevirmede de aynı düşünce geçerli. Türkçede i harfinin büyüğü İ, noktasız ı harfinin büyüğü I. Küçücük bir fonksiyon bu iki harfi ele alıyor, diğer bütün karakterleri standart kurala bırakıyor."]},
            {"h": "ISO hafta anahtarı", "p": [
                "Uygulama her hafta için temalı bir içerik paketi indiriyor ve paketi 2026-W46 gibi bir anahtarla adlandırıyor. Eski kod java.time'ın hafta tabanlı yıl ve yılın haftası alanlarını kullanıyordu. Ben bunu ISO 8601 tanımının arkasındaki kuraldan yeniden kurdum: bir hafta, Perşembesinin bulunduğu yıla aittir.",
                "Fonksiyon önce haftanın Perşembesini buluyor: Pazartesi bir sayılmak üzere, dörtten gün numarasını çıkarıp tarihe ekliyor. Anahtardaki yıl o Perşembenin yılı. Hafta numarası ise Perşembenin yıl içindeki gününden bir çıkarılıp yediye bölünmesi ve bir eklenmesi. Algoritmanın tamamı bu, üç satırlık aritmetik.",
                "Bu yöntemin kaçındığı tuzak yıl dönümü. 1 Ocak 2027 bir Cuma. O haftanın Perşembesi 2026'nın son günü olduğu için anahtar 2027-W01 değil 2026-W53. Tarihin kendi takvim yılını alan kod birkaç yılda bir yanlış sonuç verir; Kasım ayında kimsenin denemediği türden bir hata."]},
            {"h": "Küçük bir yıl ve ay türü", "p": [
                "Gökyüzü ekranında ay evrelerinin aylık takvimi var, sonraki ya da önceki aya geçilebiliyor. Eski kod YearMonth kullanıyordu. Ortak modülde yılı, ayı ve ekranın gerçekten ihtiyaç duyduğu üç şeyi taşıyan bir veri sınıfı yazdım: ayın uzunluğu, belirli bir günün tarihi ve ay ekleme.",
                "Ay eklerken yıl ve ay tek bir sıralı ay numarasına çevriliyor, fark ekleniyor ve geri ayrılıyor; geriye doğru adımlar da doğru çalışsın diye aşağı yuvarlayan bölme kullanılıyor. Ayın uzunluğu kısa bir when ifadesi ve bildik artık yıl kuralı. Doğum günü seçicisinde yıl belli değilken Şubat 29 da seçilebilmeli; bunun için ayın en çok gün sayısını veren ikinci bir fonksiyon var."],
                "p2": ["Bunların hiçbiri kütüphanelerin neyi yapıp yapamadığına dair bir iddia değil. Tam olarak bu işlemleri yapan ve yıl, tire, ay biçiminde yazılan bir tür istedim, çünkü o metin aynı zamanda anahtar olarak kullanılıyor."]},
            {"h": "org.json'dan birkaç uzantıya", "p": [
                "Günlük yorumların arkasındaki metin bankası bir dizi JSON dosyası. Eski kod bunları getJSONObject, getJSONArray ve optString ile geziyordu. Her çağrı yerini yeni bir üsluba çevirmek, hatası olmayan pek çok satıra dokunmak demekti.",
                "Bunun yerine JsonObject üzerine kısa adlı birkaç uzantı ekledim: zorunlu değerler için obj, arr ve str; isteğe bağlı olanlar için optObj, optArr ve optStr. Zorunlu olanlar anahtar yoksa eskisi gibi hata veriyor. İsteğe bağlı metin, anahtar yoksa ya da açıkça null ise boş metin döndürüyor. Çağrı yerleri neredeyse eskisi gibi okunuyor ve değişikliği gözden geçirmek kolaylaşıyor."]},
            {"h": "Yuvarlama ve sayı doldurma", "p": [
                "Eski kodda saklanan iki küçük şey daha vardı. Biri iki haneli String.format; artık pad2 adlı bir fonksiyon. Diğeri yuvarlama. Eski kod bir değeri tam sayıya çevirirken yarımları sıfırdan uzağa yuvarlıyordu. Doğru görünen herhangi bir yuvarlama fonksiyonunu seçmek yerine bu kuralı açıkça yazdım.",
                "Bu tür farklar uygulamayı hiç çökertmez. Yılın birkaç gününde bir sayıyı bir değiştirir ve bunu sizden önce uygulamayı her gün açan kullanıcı fark eder."]},
            {"h": "Hiçbir şeyin değişmediğini kanıtlamak", "p": [
                "Koda dokunmadan önce eski Android sürümüne ürettiklerini yazdırdım. Kasım 2026'dan 2027 sonuna kadar her gün ve on iki burcun hepsi için günlük yorumun bütün alanlarının kısa bir özet değerini kaydetti. Ayrıca birkaç tam metin ile ayın burç değiştirme anlarını, yeniay ve dolunayları ve gezegenlerin geri hareket değişimlerini sakladı.",
                "Bu dosyalar artık testlerin yanında duruyor. Ortak kod aynı satırları üretmek zorunda; üretmezse hata dosya adını ve satır numarasını söylüyor. Test saat dilimini İstanbul'a sabitlediği için hangi bilgisayarda çalışırsa çalışsın aynı sonucu veriyor. Metin bankasını bilerek değiştirdiğimde bir ortam değişkeni beklenen dosyaları yeniden yazıyor; tabii farka baktıktan sonra.",
                "Her yeniden yazımda tekrarlayacağım kısım bu. Yeni kodu dikkatle okumak yararlıdır. Çıktısını dört yüzden fazla gün boyunca eski kodla karşılaştırmak ise kanıttır."]},
        ],
        "faq": [
            ["Ortak Kotlin kodunda java.time kullanılabilir mi?", "Hayır. Ortak kaynak kümesindeki kod java paketlerini içe aktaramaz. kotlinx-datetime ve kotlin.time kullanın ya da gereken birkaç yardımcıyı yazın."],
            ["ISO hafta numarası elle nasıl hesaplanır?", "Haftanın Perşembesini alın. Onun yılı hafta yılıdır; hafta numarası da Perşembenin yıl içindeki gününden 1 çıkarıp 7'ye böldükten sonra 1 eklemektir."],
            ["Altın test nedir?", "Güncel çıktıyı, güvendiğiniz bir sürümden daha önce kaydedilmiş çıktıyla karşılaştıran test. Yeniden yazım sırasında çok işe yarar."],
            ["org.json'u değiştirmek zorunda mıyım?", "Yalnız ortak kodda. Android'e özel modüllerde kalabilir ama ortak kodun kotlinx-serialization gibi çok platformlu bir ayrıştırıcıya ihtiyacı var."],
        ],
    },
    "es": {
        "slug": "de-java-time-a-kotlin-multiplatform-lo-que-escribi-a-mano",
        "title": "De java.time a Kotlin Multiplatform: lo que escribí a mano",
        "desc": "Pasar código de fechas de Android a Kotlin compartido: kotlinx-datetime, nombres de meses en turco, la semana ISO, un tipo año-mes y pruebas doradas.",
        "intro": "Mi aplicación de horóscopo y luna estaba escrita para Android con java.time, org.json y un Locale turco. El código compartido de Kotlin no tiene nada de eso. Cuento qué sustituyó a cada pieza, qué partes escribí yo y cómo comprobé que el usuario ve exactamente el mismo texto que antes.",
        "sections": [
            {"h": "Tres costumbres de Android que no viajan", "p": [
                "El código del conjunto de fuentes común de un proyecto Kotlin Multiplatform no puede importar paquetes java. El compilador avisa enseguida, pero la lista de lugares es más larga de lo esperado. Las fechas son lo evidente. Menos evidentes son los nombres turcos de meses y días que venían de Locale, las llamadas a String.format que rellenaban números con ceros y los archivos JSON leídos con org.json, unas clases que vienen con Android y no con iOS.",
                "Sustituí java.time por kotlinx-datetime para las fechas y kotlin.time.Instant para los instantes, y org.json por kotlinx-serialization. Para todo lo demás escribí un pequeño archivo de funciones de fecha. Tiene menos de cien líneas y es el único lugar donde la aplicación sabe cómo se ve una fecha en turco."]},
            {"h": "Nombres de meses y días: escribirlos sin más", "p": [
                "El código antiguo preguntaba al sistema el nombre turco de un mes. En el código común no había un formateador del que quisiera depender, así que los doce nombres de mes y los siete de día son ahora dos listas constantes. Unas propiedades de extensión sobre LocalDate dan el nombre del mes y del día de una fecha.",
                "Escribir diecinueve palabras a mano parece un paso atrás. Tiene dos ventajas. El resultado ya no puede cambiar porque un teléfono tenga otros datos regionales, y las versiones de iPhone y Android no pueden discrepar. La aplicación solo está en turco, así que no hay nada que traducir. Si tuviera varios idiomas, pondría estas listas junto al resto de textos traducidos."],
                "p2": ["Con las mayúsculas pasa lo mismo. En turco, la mayúscula de i es İ y la de la ı sin punto es I. Una función diminuta se ocupa de esas dos letras y deja los demás caracteres a la regla estándar."]},
            {"h": "La clave de semana ISO", "p": [
                "La aplicación descarga cada semana un paquete de contenido temático y lo nombra con una clave como 2026-W46. El código antiguo usaba los campos de año por semanas y semana del año de java.time. Lo reconstruí a partir de la regla de la definición ISO 8601: una semana pertenece al año que contiene su jueves.",
                "La función busca primero el jueves de la semana sumando cuatro menos el número del día, donde el lunes es uno. El año de ese jueves es el año de la clave. El número de semana es el día del año del jueves, menos uno, dividido entre siete, más uno. Ese es todo el algoritmo, tres líneas de aritmética.",
                "La trampa que se evita es el cambio de año. El 1 de enero de 2027 es viernes. Su jueves es el último día de 2026, así que la clave es 2026-W53 y no 2027-W01. El código que toma el año natural de la propia fecha falla una vez cada varios años, justo el tipo de error que nadie prueba en noviembre."]},
            {"h": "Un pequeño tipo de año y mes", "p": [
                "La pantalla del cielo muestra un calendario mensual de fases lunares y permite pasar al mes siguiente o anterior. El código antiguo usaba YearMonth. En el módulo compartido escribí una clase de datos con un año, un mes y las tres cosas que la pantalla necesita de verdad: la duración del mes, la fecha de un día concreto y la suma de meses.",
                "Para sumar meses, el par se convierte en un único número de mes correlativo, se añade el desplazamiento y se vuelve a separar, con división que redondea hacia abajo para que los pasos negativos funcionen. La duración del mes es una expresión when corta más la regla habitual del año bisiesto. Un selector de cumpleaños necesita que febrero admita el día veintinueve aunque no haya año, así que hay una segunda función para el máximo de días de un mes."],
                "p2": ["Nada de esto afirma qué pueden o no pueden hacer las bibliotecas. Quería un tipo con exactamente estas operaciones y con la forma de texto año, guion, mes, porque esa cadena también se usa como clave."]},
            {"h": "De org.json a unas pocas extensiones", "p": [
                "El banco de textos de las lecturas diarias es un conjunto de archivos JSON. El código antiguo los recorría con getJSONObject, getJSONArray y optString. Reescribir cada llamada con otro estilo habría significado tocar muchas líneas que no tenían errores.",
                "En su lugar añadí algunas funciones de extensión sobre JsonObject con nombres cortos: obj, arr y str para valores obligatorios, y optObj, optArr y optStr para los opcionales. Las obligatorias lanzan un error si falta la clave, como antes. La cadena opcional devuelve un texto vacío cuando la clave no existe o es null de forma explícita. Las llamadas se leen casi como las antiguas y el cambio es fácil de revisar."]},
            {"h": "Redondeo y relleno de números", "p": [
                "El código antiguo escondía dos detalles más. Uno era String.format con dos cifras, ahora una función llamada pad2. El otro era el redondeo. El código antiguo redondeaba las mitades alejándose de cero al convertir un valor en entero, así que escribí esa regla de forma explícita en vez de elegir la función que pareciera correcta.",
                "Diferencias así nunca provocan un fallo visible. Cambian un número en una unidad algunos días del año, y quien abre la aplicación a diario lo nota antes que tú."]},
            {"h": "Demostrar que nada cambió", "p": [
                "Antes de tocar el código hice que la versión antigua de Android anotara lo que producía. Para cada día desde noviembre de 2026 hasta finales de 2027 y para los doce signos, guardó un resumen corto de todos los campos de la lectura diaria. También guardó algunos textos completos y los momentos de los cambios de signo de la luna, las lunas nuevas y llenas y los cambios de movimiento retrógrado de los planetas.",
                "Esos archivos están ahora junto a las pruebas. El código compartido tiene que producir las mismas líneas y, si no lo hace, el fallo indica el archivo y el número de línea. La prueba fija la zona horaria en Estambul, así que da el mismo resultado en cualquier ordenador. Cuando cambio el banco de textos a propósito, una variable de entorno reescribe los archivos esperados, después de haber mirado la diferencia.",
                "Esta es la parte que repetiría en cualquier reescritura. Leer con atención el código nuevo ayuda. Comparar su salida con la del código antiguo en más de cuatrocientos días es una prueba."]},
        ],
        "faq": [
            ["¿Puede el código común de Kotlin usar java.time?", "No. El conjunto de fuentes común no puede importar paquetes java. Usa kotlinx-datetime y kotlin.time, o escribe las pocas funciones que necesites."],
            ["¿Cómo se calcula a mano el número de semana ISO?", "Toma el jueves de la semana. Su año es el año de la semana y el número es (día del año de ese jueves menos 1) dividido entre 7, más 1."],
            ["¿Qué es una prueba dorada?", "Una prueba que compara el resultado actual con uno guardado antes desde una versión de confianza. Es muy útil en una reescritura."],
            ["¿Tengo que sustituir org.json?", "Solo en el código compartido. Puede seguir en los módulos exclusivos de Android, pero el código común necesita un analizador multiplataforma como kotlinx-serialization."],
        ],
    },
    "pt": {
        "slug": "de-java-time-para-kotlin-multiplatform-o-que-escrevi-a-mao",
        "title": "De java.time ao Kotlin Multiplatform: o que escrevi à mão",
        "desc": "Levar código de datas do Android para Kotlin compartilhado: kotlinx-datetime, nomes de meses em turco, semana ISO, um tipo ano-mês e testes de referência.",
        "intro": "Meu aplicativo de horóscopo e lua foi escrito para Android com java.time, org.json e um Locale turco. O código compartilhado do Kotlin não tem nada disso. Conto o que substituiu cada peça, o que eu mesmo escrevi e como conferi que o usuário vê exatamente o mesmo texto de antes.",
        "sections": [
            {"h": "Três hábitos do Android que não viajam", "p": [
                "O código do conjunto de fontes comum de um projeto Kotlin Multiplatform não pode importar pacotes java. O compilador avisa logo, mas a lista de lugares é maior do que se espera. As datas são o óbvio. Menos óbvios são os nomes turcos de meses e dias que vinham do Locale, as chamadas a String.format que completavam números com zeros e os arquivos JSON lidos com org.json, um conjunto de classes que vem com o Android e não com o iOS.",
                "Troquei java.time por kotlinx-datetime para datas e kotlin.time.Instant para instantes, e org.json por kotlinx-serialization. Para todo o resto escrevi um pequeno arquivo de funções de data. Ele tem menos de cem linhas e é o único lugar em que o aplicativo sabe como é uma data em turco."]},
            {"h": "Nomes de meses e dias: simplesmente escrever", "p": [
                "O código antigo perguntava ao sistema o nome turco de um mês. No código comum não havia um formatador do qual eu quisesse depender, então os doze nomes de mês e os sete de dia agora são duas listas constantes. Propriedades de extensão em LocalDate devolvem o nome do mês e o do dia de uma data.",
                "Escrever dezenove palavras à mão parece um retrocesso. Há duas vantagens. O resultado não pode mais mudar porque um telefone tem outros dados regionais, e as versões de iPhone e Android não podem discordar. O aplicativo é só em turco, portanto não há o que traduzir. Se tivesse vários idiomas, eu colocaria essas listas junto dos outros textos traduzidos."],
                "p2": ["Vale o mesmo para as maiúsculas. Em turco, a maiúscula de i é İ e a do ı sem ponto é I. Uma função minúscula cuida dessas duas letras e deixa os outros caracteres com a regra padrão."]},
            {"h": "A chave da semana ISO", "p": [
                "O aplicativo baixa a cada semana um pacote de conteúdo temático e o nomeia com uma chave como 2026-W46. O código antigo usava os campos de ano baseado em semanas e semana do ano do java.time. Reconstruí isso a partir da regra por trás da definição ISO 8601: uma semana pertence ao ano que contém a sua quinta-feira.",
                "A função primeiro encontra a quinta-feira da semana somando quatro menos o número do dia, com a segunda-feira valendo um. O ano dessa quinta é o ano da chave. O número da semana é o dia do ano da quinta, menos um, dividido por sete, mais um. Esse é o algoritmo inteiro, três linhas de aritmética.",
                "A armadilha evitada é a virada do ano. O dia 1 de janeiro de 2027 é uma sexta-feira. A quinta dessa semana é o último dia de 2026, então a chave é 2026-W53 e não 2027-W01. Um código que usa o ano civil da própria data erra uma vez a cada alguns anos, exatamente o tipo de defeito que ninguém testa em novembro."]},
            {"h": "Um pequeno tipo de ano e mês", "p": [
                "A tela do céu mostra um calendário mensal das fases da lua e permite avançar ou voltar um mês. O código antigo usava YearMonth. No módulo compartilhado escrevi uma classe de dados com ano, mês e as três coisas que a tela realmente precisa: o tamanho do mês, a data de um dia específico e a soma de meses.",
                "Para somar meses, o par vira um único número de mês corrido, recebe o deslocamento e é separado de novo, com divisão que arredonda para baixo para que passos negativos funcionem. O tamanho do mês é uma expressão when curta mais a regra comum do ano bissexto. Um seletor de aniversário precisa que fevereiro aceite o dia vinte e nove mesmo sem ano, por isso existe uma segunda função para o máximo de dias de um mês."],
                "p2": ["Nada disso é uma afirmação sobre o que as bibliotecas fazem ou deixam de fazer. Eu queria um tipo com exatamente essas operações e com o formato de texto ano, hífen, mês, porque essa string também serve como chave."]},
            {"h": "De org.json a algumas extensões", "p": [
                "O banco de textos por trás das leituras diárias é um conjunto de arquivos JSON. O código antigo percorria esses arquivos com getJSONObject, getJSONArray e optString. Reescrever cada chamada em outro estilo significaria mexer em muitas linhas que não tinham defeito.",
                "Em vez disso, acrescentei algumas funções de extensão em JsonObject com nomes curtos: obj, arr e str para valores obrigatórios, e optObj, optArr e optStr para os opcionais. As obrigatórias lançam erro quando a chave falta, como antes. A string opcional devolve um texto vazio quando a chave não existe ou é null de forma explícita. As chamadas continuam quase iguais às antigas, o que facilitou a revisão."]},
            {"h": "Arredondamento e preenchimento de números", "p": [
                "Havia ainda duas coisas pequenas escondidas no código antigo. Uma era o String.format com dois dígitos, agora uma função chamada pad2. A outra era o arredondamento. O código antigo arredondava as metades para longe do zero ao transformar um valor em inteiro, então escrevi essa regra explicitamente em vez de escolher a função de arredondamento que parecesse certa.",
                "Diferenças assim nunca derrubam o aplicativo. Elas mudam um número em uma unidade em alguns dias do ano, e quem abre o aplicativo todo dia percebe antes de você."]},
            {"h": "Provar que nada mudou", "p": [
                "Antes de tocar no código, fiz a versão antiga do Android anotar o que produzia. Para cada dia de novembro de 2026 até o fim de 2027 e para os doze signos, ela registrou um resumo curto de todos os campos da leitura diária. Guardou também alguns textos completos e os horários das mudanças de signo da lua, das luas novas e cheias e das mudanças de movimento retrógrado dos planetas.",
                "Esses arquivos agora ficam ao lado dos testes. O código compartilhado precisa produzir as mesmas linhas e, quando não produz, a falha informa o arquivo e o número da linha. O teste fixa o fuso horário em Istambul, então dá o mesmo resultado em qualquer computador. Quando mudo o banco de textos de propósito, uma variável de ambiente reescreve os arquivos esperados, depois que olhei a diferença.",
                "Essa é a parte que eu repetiria em qualquer reescrita. Ler o código novo com atenção ajuda. Comparar a saída dele com a do código antigo em mais de quatrocentos dias é evidência."]},
        ],
        "faq": [
            ["O código comum do Kotlin pode usar java.time?", "Não. O conjunto de fontes comum não pode importar pacotes java. Use kotlinx-datetime e kotlin.time, ou escreva as poucas funções necessárias."],
            ["Como calcular à mão o número da semana ISO?", "Pegue a quinta-feira da semana. O ano dela é o ano da semana, e o número é (dia do ano dessa quinta menos 1) dividido por 7, mais 1."],
            ["O que é um teste de referência?", "Um teste que compara a saída atual com uma saída salva antes a partir de uma versão confiável. É muito útil numa reescrita."],
            ["Preciso substituir o org.json?", "Só no código compartilhado. Ele pode ficar nos módulos exclusivos do Android, mas o código comum precisa de um parser multiplataforma como o kotlinx-serialization."],
        ],
    },
}
