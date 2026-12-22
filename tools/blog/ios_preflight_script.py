# Yazi: Codemagic'e gondermeden once Windows'ta on kontrol. Kaynak: Araclar/ios_onkontrol.py, Referans/IOS_PORT_TUZAKLARI.md.
POST = {"tags": ["ios", "devlog"],
    "id": "ios-preflight-script", "app": None, "date": "2026-11-30",
    "en": {
        "slug": "preflight-script-for-ios-builds-save-cloud-mac-minutes",
        "title": "A Preflight Script for iOS Builds: Save Cloud Mac Minutes",
        "desc": "I build iPhone apps from Windows on a cloud Mac. A short Python script checks the project first, so known mistakes cost no build minutes.",
        "intro": "I develop on Windows and build my iPhone apps on a rented cloud Mac with a limited monthly allowance. Every failed build that fails for a known reason is a waste. So I wrote a small Python script that reads the project files and refuses the mistakes I have already made once.",
        "sections": [
            {"h": "Why check before building", "p": [
                "My free plan on the cloud build service gives 250 macOS minutes a month, and one build takes roughly eight to ten minutes. A single missing line in a settings file can therefore cost a noticeable share of the month, especially when the error only appears at upload time, after the whole build has finished.",
                "The script does not try to replace the build. It cannot link a framework or compile Swift on Windows. It only reads text files and answers one question: is there anything here that I already know will fail or will be rejected?"]},
            {"h": "Check one: the wrapper must be executable", "p": [
                "A Gradle wrapper added on Windows is stored in git without the executable bit. The Mac then stops with a permission denied message before doing anything useful. The script asks git for the file mode and expects the executable one. If it is wrong, the message includes the exact git command that fixes it, because I do not want to search for it again."]},
            {"h": "Check two: the project description", "p": [
                "My iOS projects are generated from a YAML file, so no Xcode project lives in the repository. The script parses that file and looks for the values that have bitten me:"],
                "ul": [
                    "The marketing version must come from the build setting. Otherwise the store can refuse a second upload because the version train is closed.",
                    "The build number line must be present in the form the build script rewrites.",
                    "Apps with ads must carry real ad identifiers, not the public test ones, and a list of ad network identifiers.",
                    "A script phase that uploads crash symbols must exist, and the analytics package must be the current one.",
                    "The Firebase settings file must exist, belong to this bundle identifier and have analytics switched on."],
                "p2": ["The last item surprised me. The settings file downloaded from the console can arrive with analytics set to off, and nothing fails. The data is simply missing later."]},
            {"h": "Check three: the build recipe", "p": [
                "The second YAML file describes the cloud workflows. The script requires two of them, one that only builds for the simulator and one that publishes a test build. In the publishing workflow it looks for the signing steps by name, the step that writes the build number into the property list and the publish command.",
                "It also forbids one thing. Archiving without signing and signing later left the embedded frameworks unsigned, and the store rejected the upload with an invalid signature error. If that flag appears again, the script stops me."]},
            {"h": "Check four: Swift argument labels", "p": [
                "Kotlin interfaces become Swift protocols. When two interfaces that Swift implements have a method with the same name but a different signature, the generated labels change and the Swift file no longer compiles. This shows up only on a Mac.",
                "The script compares method names and signatures between the two interface files. At first it complained about any shared name. Then one app with identical signatures compiled without trouble, so I narrowed the rule to names that differ in signature. A check that raises false alarms soon gets ignored."]},
            {"h": "Check five and six: shared code and store text", "p": [
                "Shared Kotlin code compiles for iOS only if it stays away from Java. The script searches the common source set for a few patterns that have slipped in: the Java system clock, any java import, the IO dispatcher and an Android only back handler. Each message names the file and the replacement.",
                "The last check reads my store listing file. The store rejects emoji in several text fields with a vague message about invalid characters, so the script looks for characters outside the basic range in those blocks."]},
            {"h": 'Checks that know about exceptions', "p": [
                'Not every app is the same, and a check that ignores that becomes noise. Two of my apps carry no ads at all. The script first looks for the ad library in the project file and skips the ad related checks when it is absent. It only asks for a banner or full screen ad identifier when the project actually declares one.',
                'The same goes for identifiers. A real identifier from my own publisher account is accepted, the public test identifiers are not. A test identifier compiles and runs perfectly, which is exactly why it is dangerous: nothing tells you that the release will earn nothing and may break the ad network rules.']},
            {"h": 'Where the knowledge lives', "p": [
                'Next to the script sits a plain document with numbered pitfalls. Each entry says what happened, what the symptom looked like and what fixed it. The script automates the entries that can be detected by reading files, and the document keeps the rest, such as a store form that gets stuck or a name that is already taken.',
                'A new check is added only after a real failure. I do not try to guess what might go wrong someday, because guessed checks tend to be wrong in ways that are hard to see. When a failure happens, I first write the entry, then ask whether a few lines of code could have caught it.',
                'That order also keeps the messages useful. Since I wrote each one right after being bitten, it tells me what to type or what to change, not only that something is wrong.']},
            {"h": "Running it and what comes after", "p": [
                "I pass one or more app folders on the command line. Each gets a line saying clean or problem, followed by the list, and the exit code is non zero if anything failed. When I ran it recently on two older ports, both showed five open items, all of them known work that had never been finished. Better to read that on my laptop than in a build log.",
                "After a clean result the order is: compile the iOS targets locally, which does work on Windows for the Kotlin side, then run the simulator workflow, and only then the test build. The script is not clever. Its value is that every line in it once cost me time, and it remembers so that I do not have to."]},
        ],
        "faq": [
            ["Can I build an iOS app on Windows?", "You can write and compile much of the Kotlin code, but linking, signing and publishing need macOS, for example through a cloud build service."],
            ["What belongs in a preflight script?", "Only checks that read files quickly and that match mistakes which really happened. Keep the messages actionable."],
            ["Does a clean preflight guarantee a successful build?", "No. Swift and Xcode errors can still appear on the Mac. It only removes the known failures."],
            ["Should the script run automatically?", "It can, for example before a push. I run it by hand right before starting a cloud build, which is when it matters."],
        ],
    },
    "tr": {
        "slug": "ios-derlemesi-oncesi-on-kontrol-betigi-bulut-mac-dakikasi",
        "title": "iOS Derlemesi Öncesi Ön Kontrol: Bulut Mac Dakikasını Koru",
        "desc": "iPhone uygulamalarımı Windows'tan bulut Mac'te derliyorum. Kısa bir Python betiği projeyi önce denetliyor, bilinen hatalar dakika harcamıyor.",
        "intro": "Windows'ta geliştiriyorum ve iPhone uygulamalarımı aylık kotası sınırlı, kiralık bir bulut Mac'te derliyorum. Bilinen bir nedenden başarısız olan her derleme boşa gidiyor. Bu yüzden proje dosyalarını okuyup daha önce bir kez yaptığım hataları geri çeviren küçük bir Python betiği yazdım.",
        "sections": [
            {"h": "Derlemeden önce neden denetlemeli", "p": [
                "Bulut derleme hizmetindeki ücretsiz planım ayda 250 macOS dakikası veriyor ve bir derleme kabaca sekiz on dakika sürüyor. Ayar dosyasında eksik tek bir satır bu yüzden ayın kayda değer bir bölümüne mal olabiliyor; özellikle hata ancak yükleme aşamasında, bütün derleme bittikten sonra ortaya çıkıyorsa.",
                "Betik derlemenin yerini almaya çalışmıyor. Windows'ta bir framework bağlayamaz, Swift derleyemez. Yalnızca metin dosyalarını okuyup tek bir soruyu yanıtlıyor: burada başarısız olacağını ya da reddedileceğini zaten bildiğim bir şey var mı?"]},
            {"h": "Birinci denetim: sarmalayıcı çalıştırılabilir olmalı", "p": [
                "Windows'ta eklenen Gradle sarmalayıcısı git'e çalıştırılabilir izni olmadan kaydedilir. Mac de işe yarar hiçbir şey yapmadan izin reddedildi diyerek durur. Betik git'e dosya kipini soruyor ve çalıştırılabilir olanı bekliyor. Yanlışsa mesajın içinde onu düzelten git komutu da yazıyor, çünkü onu bir daha aramak istemiyorum."]},
            {"h": "İkinci denetim: proje tarifi", "p": [
                "iOS projelerim bir YAML dosyasından üretiliyor, depoda Xcode projesi durmuyor. Betik bu dosyayı çözümleyip canımı yakmış değerlere bakıyor:"],
                "ul": [
                    "Pazarlama sürümü derleme ayarından gelmeli. Yoksa mağaza ikinci yüklemeyi sürüm dizisi kapandı diye reddedebiliyor.",
                    "Derleme numarası satırı, derleme betiğinin yeniden yazdığı biçimde bulunmalı.",
                    "Reklamlı uygulamalar herkese açık deneme kimliklerini değil gerçek reklam kimliklerini ve reklam ağı kimlik listesini taşımalı.",
                    "Çökme sembollerini yükleyen betik adımı bulunmalı ve ölçüm paketi güncel olan olmalı.",
                    "Firebase ayar dosyası var olmalı, bu paket kimliğine ait olmalı ve ölçüm açık olmalı."],
                "p2": ["Son madde beni şaşırtmıştı. Konsoldan indirilen ayar dosyası ölçüm kapalı gelebiliyor ve hiçbir şey hata vermiyor. Veri sonradan yok oluyor, hepsi bu."]},
            {"h": "Üçüncü denetim: derleme akışı", "p": [
                "İkinci YAML dosyası bulut iş akışlarını tarif ediyor. Betik iki akış arıyor: yalnız simülatör için derleyen ve deneme sürümü yayımlayan. Yayımlama akışında imzalama adımlarını adlarıyla, derleme numarasını özellik listesine yazan adımı ve yayımlama komutunu arıyor.",
                "Bir şeyi de yasaklıyor. İmzasız arşiv alıp sonradan imzalamak, gömülü framework'leri imzasız bırakmış ve mağaza yüklemeyi geçersiz imza hatasıyla reddetmişti. O bayrak yeniden görünürse betik beni durduruyor."]},
            {"h": "Dördüncü denetim: Swift argüman etiketleri", "p": [
                "Kotlin arayüzleri Swift protokollerine dönüşür. Swift'in uyguladığı iki arayüzde aynı adlı ama farklı imzalı bir yöntem varsa üretilen etiketler değişir ve Swift dosyası artık derlenmez. Bu ancak Mac'te görünür.",
                "Betik iki arayüz dosyasındaki yöntem adlarını ve imzalarını karşılaştırıyor. İlk halinde ortak olan her addan şikâyet ediyordu. Sonra imzaları aynı olan bir uygulama sorunsuz derlendi; kuralı yalnız imzası farklı olan adlara daralttım. Boş yere uyaran bir denetim kısa sürede görmezden gelinir."]},
            {"h": "Beşinci ve altıncı: ortak kod ve mağaza metni", "p": [
                "Ortak Kotlin kodu iOS için ancak Java'dan uzak durursa derlenir. Betik ortak kaynak kümesinde sızmış birkaç kalıbı arıyor: Java sistem saati, herhangi bir java içe aktarması, IO dağıtıcısı ve yalnız Android'e ait geri tuşu işleyicisi. Her mesaj dosyayı ve yerine ne konacağını söylüyor.",
                "Son denetim mağaza metni dosyamı okuyor. Mağaza bazı metin alanlarında emojiyi geçersiz karakter diyen muğlak bir mesajla reddediyor; betik de bu bloklarda temel aralığın dışındaki karakterleri arıyor."]},
            {"h": 'İstisnaları bilen denetimler', "p": [
                'Her uygulama aynı değil ve bunu görmezden gelen bir denetim gürültüye dönüşür. Uygulamalarımdan ikisinde hiç reklam yok. Betik önce proje dosyasında reklam kütüphanesini arıyor, yoksa reklamla ilgili denetimleri atlıyor. Afiş ya da tam ekran reklam kimliğini de yalnız proje bunları gerçekten tanımlıyorsa istiyor.',
                'Kimliklerde de aynı mantık var. Kendi yayıncı hesabımdan gelen gerçek kimlik kabul ediliyor, herkese açık deneme kimlikleri edilmiyor. Deneme kimliği kusursuz derlenip çalışır; tehlikesi de bu: sürümün hiç gelir getirmeyeceğini ve reklam ağı kurallarını çiğneyebileceğini kimse söylemez.']},
            {"h": 'Bilgi nerede duruyor', "p": [
                'Betiğin yanında numaralı tuzakların yazılı olduğu düz bir belge var. Her madde ne olduğunu, belirtisinin nasıl göründüğünü ve neyin düzelttiğini söylüyor. Betik dosya okuyarak yakalanabilen maddeleri otomatikleştiriyor; takılıp kalan bir mağaza formu ya da alınmış bir ad gibi geri kalanlar belgede duruyor.',
                'Yeni bir denetim ancak gerçek bir hatadan sonra ekleniyor. Bir gün neyin ters gidebileceğini tahmin etmeye çalışmıyorum, çünkü tahminle yazılan denetimler fark edilmesi zor biçimlerde yanlış oluyor. Hata yaşanınca önce maddeyi yazıyor, sonra birkaç satır kodun bunu yakalayıp yakalayamayacağını soruyorum.',
                'Bu sıra mesajları da işe yarar tutuyor. Her birini canım yandıktan hemen sonra yazdığım için yalnız bir şeyin yanlış olduğunu değil, ne yazmam ya da neyi değiştirmem gerektiğini söylüyor.']},
            {"h": "Çalıştırmak ve sonrası", "p": [
                "Komut satırında bir ya da birkaç uygulama klasörü veriyorum. Her biri için temiz ya da sorunlu diyen bir satır ve ardından liste yazılıyor; bir şey tutmadıysa çıkış kodu sıfır olmuyor. Yakın zamanda iki eski port üzerinde çalıştırdığımda ikisinde de beşer açık madde çıktı; hepsi hiç tamamlanmamış, bilinen işlerdi. Bunu derleme günlüğünde okumaktansa kendi bilgisayarımda okumak daha iyi.",
                "Temiz sonuçtan sonraki sıra şöyle: önce iOS hedeflerini yerelde derlemek (Kotlin tarafı Windows'ta da derleniyor), sonra simülatör akışı, en son deneme sürümü. Betik akıllı değil. Değeri, içindeki her satırın bana bir kez zamana mal olmuş olması ve benim yerime hatırlaması."]},
        ],
        "faq": [
            ["Windows'ta iOS uygulaması derlenebilir mi?", "Kotlin kodunun büyük bölümünü yazıp derleyebilirsiniz ama bağlama, imzalama ve yayımlama için macOS gerekir; örneğin bir bulut derleme hizmetiyle."],
            ["Ön kontrol betiğine neler konmalı?", "Yalnız dosya okuyarak hızlıca yapılan ve gerçekten yaşanmış hatalara karşılık gelen denetimler. Mesajlar ne yapılacağını söylemeli."],
            ["Temiz sonuç derlemenin başaracağını garanti eder mi?", "Hayır. Swift ve Xcode hataları Mac'te yine çıkabilir. Betik yalnız bilinen hataları ayıklar."],
            ["Betik otomatik çalışmalı mı?", "Çalışabilir, örneğin göndermeden önce. Ben bulut derlemesini başlatmadan hemen önce elle çalıştırıyorum; önemli olan an o."],
        ],
    },
    "es": {
        "slug": "script-previo-para-compilaciones-ios-ahorrar-minutos-de-mac",
        "title": "Un script previo para iOS: ahorrar minutos de Mac en la nube",
        "desc": "Compilo apps de iPhone desde Windows en un Mac en la nube. Un script de Python revisa antes el proyecto y los errores conocidos no gastan minutos.",
        "intro": "Desarrollo en Windows y compilo mis aplicaciones de iPhone en un Mac alquilado en la nube con un cupo mensual limitado. Cada compilación que falla por un motivo conocido es un desperdicio. Por eso escribí un pequeño script en Python que lee los archivos del proyecto y rechaza los errores que ya cometí una vez.",
        "sections": [
            {"h": "Por qué revisar antes de compilar", "p": [
                "Mi plan gratuito del servicio de compilación ofrece 250 minutos de macOS al mes y una compilación tarda entre ocho y diez minutos. Una sola línea que falte en un archivo de ajustes puede costar una parte apreciable del mes, sobre todo si el error solo aparece al subir, cuando toda la compilación ya ha terminado.",
                "El script no intenta sustituir la compilación. En Windows no puede enlazar un framework ni compilar Swift. Solo lee archivos de texto y responde a una pregunta: ¿hay aquí algo que ya sé que fallará o que será rechazado?"]},
            {"h": "Primera comprobación: el wrapper debe ser ejecutable", "p": [
                "Un wrapper de Gradle añadido desde Windows queda guardado en git sin el permiso de ejecución. El Mac se detiene entonces con un mensaje de permiso denegado antes de hacer nada útil. El script pregunta a git por el modo del archivo y espera el ejecutable. Si está mal, el mensaje incluye la orden de git que lo arregla, porque no quiero volver a buscarla."]},
            {"h": "Segunda comprobación: la descripción del proyecto", "p": [
                "Mis proyectos de iOS se generan a partir de un archivo YAML, así que en el repositorio no hay proyecto de Xcode. El script lo analiza y busca los valores que me han dado problemas:"],
                "ul": [
                    "La versión comercial debe salir del ajuste de compilación. Si no, la tienda puede rechazar una segunda subida porque la serie de versiones está cerrada.",
                    "La línea del número de compilación debe estar en la forma que el script de compilación reescribe.",
                    "Las apps con anuncios deben llevar identificadores reales, no los públicos de prueba, y una lista de identificadores de redes publicitarias.",
                    "Debe existir el paso que sube los símbolos de fallos y el paquete de analítica debe ser el actual.",
                    "El archivo de ajustes de Firebase debe existir, corresponder a este identificador de paquete y tener la analítica activada."],
                "p2": ["El último punto me sorprendió. El archivo descargado de la consola puede llegar con la analítica desactivada y nada falla. Sencillamente, los datos faltan después."]},
            {"h": "Tercera comprobación: la receta de compilación", "p": [
                "El segundo archivo YAML describe los flujos en la nube. El script exige dos: uno que solo compila para el simulador y otro que publica una versión de prueba. En el flujo de publicación busca por su nombre los pasos de firma, el paso que escribe el número de compilación en la lista de propiedades y la orden de publicación.",
                "También prohíbe una cosa. Archivar sin firmar y firmar después dejó sin firma los frameworks incluidos, y la tienda rechazó la subida con un error de firma no válida. Si esa opción vuelve a aparecer, el script me detiene."]},
            {"h": "Cuarta comprobación: etiquetas de argumentos en Swift", "p": [
                "Las interfaces de Kotlin se convierten en protocolos de Swift. Cuando dos interfaces que Swift implementa tienen un método con el mismo nombre pero distinta firma, las etiquetas generadas cambian y el archivo de Swift deja de compilar. Esto solo se ve en un Mac.",
                "El script compara nombres y firmas entre los dos archivos de interfaces. Al principio se quejaba de cualquier nombre compartido. Luego una app con firmas idénticas compiló sin problemas, así que reduje la regla a los nombres cuya firma difiere. Una comprobación que da falsas alarmas acaba ignorándose."]},
            {"h": "Quinta y sexta: código común y texto de la tienda", "p": [
                "El código compartido de Kotlin solo compila para iOS si se mantiene alejado de Java. El script busca en el conjunto común algunos patrones que se han colado: el reloj del sistema de Java, cualquier importación java, el dispatcher de IO y un manejador del botón atrás exclusivo de Android. Cada mensaje indica el archivo y el reemplazo.",
                "La última comprobación lee mi archivo con la ficha de la tienda. La tienda rechaza los emojis en varios campos con un mensaje vago sobre caracteres no válidos, así que el script busca en esos bloques caracteres fuera del rango básico."]},
            {"h": 'Comprobaciones que conocen las excepciones', "p": [
                'No todas las aplicaciones son iguales, y una comprobación que lo ignore se convierte en ruido. Dos de mis apps no llevan ningún anuncio. El script busca primero la biblioteca de anuncios en el archivo del proyecto y, si no está, omite las comprobaciones relacionadas. Solo pide un identificador de banner o de anuncio a pantalla completa cuando el proyecto realmente lo declara.',
                'Con los identificadores ocurre lo mismo. Se acepta uno real de mi propia cuenta de editor y no los públicos de prueba. Un identificador de prueba compila y funciona perfectamente, y justo por eso es peligroso: nada te avisa de que la versión no ingresará nada y puede incumplir las normas de la red publicitaria.']},
            {"h": 'Dónde vive el conocimiento', "p": [
                'Junto al script hay un documento sencillo con tropiezos numerados. Cada entrada dice qué pasó, cómo se veía el síntoma y qué lo arregló. El script automatiza las entradas que pueden detectarse leyendo archivos, y el documento conserva el resto, como un formulario de la tienda que se queda atascado o un nombre ya ocupado.',
                'Una comprobación nueva se añade solo después de un fallo real. No intento adivinar qué podría salir mal algún día, porque las comprobaciones imaginadas suelen estar mal de formas difíciles de ver. Cuando ocurre un fallo, primero escribo la entrada y después me pregunto si unas líneas de código lo habrían detectado.',
                'Ese orden además mantiene útiles los mensajes. Como escribí cada uno justo después de sufrirlo, me dice qué teclear o qué cambiar, no solo que algo va mal.']},
            {"h": "Ejecutarlo y lo que viene después", "p": [
                "Le paso una o varias carpetas de apps por la línea de órdenes. Cada una recibe una línea que dice limpio o con problemas, seguida de la lista, y el código de salida no es cero si algo falla. Cuando lo ejecuté hace poco sobre dos adaptaciones antiguas, ambas mostraron cinco puntos abiertos, todos trabajo conocido que nunca se terminó. Mejor leerlo en mi portátil que en un registro de compilación.",
                "Tras un resultado limpio, el orden es: compilar en local los objetivos de iOS, que en Windows sí funciona para la parte de Kotlin, luego el flujo del simulador y solo al final la versión de prueba. El script no es ingenioso. Su valor está en que cada línea me costó tiempo una vez, y lo recuerda por mí."]},
        ],
        "faq": [
            ["¿Se puede compilar una app de iOS en Windows?", "Puedes escribir y compilar buena parte del código Kotlin, pero enlazar, firmar y publicar requieren macOS, por ejemplo mediante un servicio en la nube."],
            ["¿Qué debe incluir un script previo?", "Solo comprobaciones rápidas que lean archivos y que respondan a errores que ocurrieron de verdad. Los mensajes deben decir qué hacer."],
            ["¿Un resultado limpio garantiza que compile?", "No. Aún pueden aparecer errores de Swift o de Xcode en el Mac. Solo elimina los fallos conocidos."],
            ["¿Debe ejecutarse automáticamente?", "Puede, por ejemplo antes de subir cambios. Yo lo lanzo a mano justo antes de iniciar una compilación en la nube, que es cuando importa."],
        ],
    },
    "pt": {
        "slug": "script-de-pre-verificacao-para-builds-ios-poupar-minutos-de-mac",
        "title": "Pré-verificação para iOS: poupar minutos de Mac na nuvem",
        "desc": "Compilo apps de iPhone a partir do Windows num Mac na nuvem. Um script em Python revisa o projeto antes, e erros conhecidos não gastam minutos.",
        "intro": "Desenvolvo no Windows e compilo meus aplicativos de iPhone num Mac alugado na nuvem, com uma cota mensal limitada. Cada build que falha por um motivo conhecido é desperdício. Por isso escrevi um pequeno script em Python que lê os arquivos do projeto e barra os erros que já cometi uma vez.",
        "sections": [
            {"h": "Por que verificar antes de compilar", "p": [
                "Meu plano gratuito no serviço de build oferece 250 minutos de macOS por mês, e um build leva de oito a dez minutos. Uma única linha faltando num arquivo de configuração pode custar uma parte considerável do mês, principalmente quando o erro só aparece no envio, depois que o build inteiro terminou.",
                "O script não tenta substituir o build. No Windows ele não consegue ligar um framework nem compilar Swift. Ele só lê arquivos de texto e responde a uma pergunta: há aqui algo que eu já sei que vai falhar ou ser recusado?"]},
            {"h": "Primeira verificação: o wrapper precisa ser executável", "p": [
                "Um wrapper do Gradle adicionado pelo Windows fica no git sem a permissão de execução. O Mac então para com uma mensagem de permissão negada antes de fazer qualquer coisa útil. O script pergunta ao git o modo do arquivo e espera o executável. Se estiver errado, a mensagem inclui o comando do git que corrige, porque não quero procurá-lo de novo."]},
            {"h": "Segunda verificação: a descrição do projeto", "p": [
                "Meus projetos de iOS são gerados a partir de um arquivo YAML, então não há projeto do Xcode no repositório. O script lê esse arquivo e procura os valores que já me atrapalharam:"],
                "ul": [
                    "A versão comercial deve vir da configuração de build. Senão a loja pode recusar um segundo envio porque a série da versão está fechada.",
                    "A linha do número do build precisa estar no formato que o script de build reescreve.",
                    "Apps com anúncios devem ter identificadores reais, não os públicos de teste, e uma lista de identificadores de redes de anúncios.",
                    "Deve existir a etapa que envia os símbolos de falhas, e o pacote de análise deve ser o atual.",
                    "O arquivo de configuração do Firebase deve existir, pertencer a este identificador de pacote e ter a análise ligada."],
                "p2": ["O último item me surpreendeu. O arquivo baixado do console pode vir com a análise desligada e nada falha. Os dados simplesmente faltam depois."]},
            {"h": "Terceira verificação: a receita de build", "p": [
                "O segundo arquivo YAML descreve os fluxos na nuvem. O script exige dois: um que só compila para o simulador e outro que publica uma versão de teste. No fluxo de publicação ele procura pelo nome as etapas de assinatura, a etapa que grava o número do build na lista de propriedades e o comando de publicação.",
                "Ele também proíbe uma coisa. Arquivar sem assinar e assinar depois deixou os frameworks embutidos sem assinatura, e a loja recusou o envio com erro de assinatura inválida. Se essa opção reaparecer, o script me impede."]},
            {"h": "Quarta verificação: rótulos de argumentos no Swift", "p": [
                "Interfaces do Kotlin viram protocolos do Swift. Quando duas interfaces implementadas pelo Swift têm um método com o mesmo nome e assinatura diferente, os rótulos gerados mudam e o arquivo Swift deixa de compilar. Isso só aparece num Mac.",
                "O script compara nomes e assinaturas entre os dois arquivos de interface. No começo reclamava de qualquer nome em comum. Depois um app com assinaturas idênticas compilou sem problema, então restringi a regra aos nomes com assinatura diferente. Uma verificação que dá alarme falso logo passa a ser ignorada."]},
            {"h": "Quinta e sexta: código comum e texto da loja", "p": [
                "O código compartilhado do Kotlin só compila para iOS se ficar longe do Java. O script procura no conjunto comum alguns padrões que já escaparam: o relógio do sistema do Java, qualquer importação java, o dispatcher de IO e um tratador do botão voltar exclusivo do Android. Cada mensagem aponta o arquivo e a substituição.",
                "A última verificação lê meu arquivo com a ficha da loja. A loja recusa emojis em vários campos com uma mensagem vaga sobre caracteres inválidos, por isso o script procura nesses blocos caracteres fora da faixa básica."]},
            {"h": 'Verificações que conhecem as exceções', "p": [
                'Nem todo app é igual, e uma verificação que ignora isso vira ruído. Dois dos meus apps não têm anúncio nenhum. O script procura primeiro a biblioteca de anúncios no arquivo do projeto e, se não existir, pula as verificações relacionadas. Ele só exige um identificador de banner ou de anúncio em tela cheia quando o projeto realmente o declara.',
                'O mesmo vale para os identificadores. Um identificador real da minha própria conta de editor é aceito, os públicos de teste não. Um identificador de teste compila e funciona perfeitamente, e é justamente por isso que é perigoso: nada avisa que a versão não vai gerar receita e pode violar as regras da rede de anúncios.']},
            {"h": 'Onde o conhecimento fica', "p": [
                'Ao lado do script há um documento simples com armadilhas numeradas. Cada entrada diz o que aconteceu, como era o sintoma e o que resolveu. O script automatiza as entradas que podem ser detectadas lendo arquivos, e o documento guarda o resto, como um formulário da loja que trava ou um nome já ocupado.',
                'Uma verificação nova só entra depois de uma falha real. Não tento adivinhar o que pode dar errado algum dia, porque verificações imaginadas costumam estar erradas de jeitos difíceis de perceber. Quando a falha acontece, primeiro escrevo a entrada e depois pergunto se algumas linhas de código a teriam pegado.',
                'Essa ordem também mantém as mensagens úteis. Como escrevi cada uma logo depois de sofrer com o problema, ela diz o que digitar ou o que mudar, e não apenas que algo está errado.']},
            {"h": "Como rodar e o que vem depois", "p": [
                "Passo uma ou mais pastas de apps na linha de comando. Cada uma recebe uma linha dizendo limpo ou com problema, seguida da lista, e o código de saída é diferente de zero se algo falhar. Quando rodei há pouco em duas adaptações antigas, ambas mostraram cinco itens abertos, todos trabalho conhecido que nunca foi concluído. Melhor ler isso no meu notebook do que num log de build.",
                "Depois de um resultado limpo, a ordem é: compilar localmente os alvos de iOS, o que funciona no Windows para a parte em Kotlin, depois o fluxo do simulador e só então a versão de teste. O script não é esperto. O valor dele está em que cada linha já me custou tempo uma vez, e ele lembra por mim."]},
        ],
        "faq": [
            ["Dá para compilar um app iOS no Windows?", "Você pode escrever e compilar boa parte do código Kotlin, mas ligar, assinar e publicar exigem macOS, por exemplo com um serviço de build na nuvem."],
            ["O que entra num script de pré-verificação?", "Apenas verificações rápidas que leem arquivos e correspondem a erros que realmente aconteceram. As mensagens devem dizer o que fazer."],
            ["Um resultado limpo garante que o build passa?", "Não. Erros de Swift ou do Xcode ainda podem aparecer no Mac. Ele só elimina as falhas conhecidas."],
            ["O script deve rodar automaticamente?", "Pode, por exemplo antes de um push. Eu rodo à mão logo antes de iniciar um build na nuvem, que é quando importa."],
        ],
    },
}

POST["updated"] = "2026-12-22"
