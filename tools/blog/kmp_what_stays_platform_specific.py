# Yazi: KMP uygulamada neyin platforma ozel kaldigi (Astrolings + Calisan Asistani). Dayanak: Astrolings/PROJE_NOTLARI.md (yapi, platform/Platform.kt arayuzleri,
# iOS ilk surumde YOK listesi), CalisanAsistani/PROJE_NOTLARI.md (UpdateChecker :app'te, widget RemoteViews, ertelenenler kullaniciya acikca soylenir). Rakam/marka yok.
POST = {"tags": ["android", "ios"],
    "id": "kmp-what-stays-platform-specific", "app": None, "date": "2026-12-07",
    "en": {
        "slug": "what-stays-platform-specific-in-a-kotlin-multiplatform-app",
        "title": "What Stays Platform-Specific in a Kotlin Multiplatform App",
        "desc": "After moving two small apps to Kotlin Multiplatform: what lives in shared code, what stays in each platform shell, and what I left out of iOS 1.0.",
        "intro": "When I moved two small apps to Kotlin Multiplatform, most of the code went to the shared module and a short list did not. The list is useful: it shows where the platforms really differ, and it decided what shipped in the first iOS version. This post walks through the structure, the pieces that stayed native and the reasons for leaving three features out of iOS at first.",
        "sections": [
            {"h": "The structure: a shared module and two thin shells", "p": [
                "Each app became three parts. A shared module holds the Kotlin code for both platforms. An Android shell holds what only Android can do. An iOS shell, a small Swift project generated from a project file, holds what only iOS can do and hosts the shared screens.",
                "In the shared module I put the domain logic, the content and all the screens. In one app that means the astronomy and date calculations, the text bank with its assembler and a small pure Kotlin hashing routine, and every screen. The text files moved into the shared resources, so both platforms read the same data."]},
            {"h": "The one interface that carries the difference", "p": [
                "Instead of scattering platform checks through the code, the shared module declares a small set of interfaces: the platform itself, preferences, notifications, the remove-ads purchase and analytics events. Each shell implements them with its own tools and hands the implementation to the shared app when it starts.",
                "This keeps the shared screens honest. A screen calls notifications or events without knowing how they work, and a missing feature can be provided as a no-op. The interface list is also my inventory of every place where the two platforms differ."]},
            {"h": "What stayed in the Android shell", "ul": [
                "Home screen widgets, built with Android's own widget classes and, in one app, a midnight alarm to refresh a countdown.",
                "The in-app update prompt, which relies on Google Play and has no iOS counterpart.",
                "Billing for the remove-ads purchase on Android, behind the shared purchase interface.",
                "The image share card, which uses Android's own share sheet."]},
            {"h": "What stayed in the iOS shell", "ul": [
                "The banner ads and the consent form, wired up in Swift.",
                "The bridge that sends analytics events from the shared code to the iOS analytics library.",
                "App Store specifics: bundle identifiers, the crash reporter's symbol upload step and the store listing itself."]},
            {"h": "Three features I left out of the first iOS release", "p": [
                "Three things were available on Android and not in the first iOS version: the remove-ads purchase, the home screen widgets and the image share card. Each needed new native work: a store product with Swift purchase code, a widget extension, and image sharing through the iOS share sheet. iOS shares plain text instead of the picture for now.",
                "The decision was deliberate and I made it with the owner, who also happens to be me. A first release that works and is reviewed is worth more than a complete one that waits. The rule I follow is that anything postponed is said out loud and approved, not silently dropped, and the hidden button in the iOS profile screen is part of that."]},
            {"h": "Tests and what moves with the code", "p": [
                "Tests that check the core results, such as the date and sign calculations or a payroll style calculator against official examples, moved to the shared module and must pass unchanged. Those are the tests that tell me the Kotlin code behaves the same wherever it runs.",
                "Tests that exercise Android classes, such as the widget or the update checker, stay with the Android shell. It is worth deciding early which tests describe the product and which describe a platform, because the first group becomes your safety net for the port."]},
            {"h": "A short rule for the next app", "ul": [
                "Start by writing the list of platform interfaces; if a feature does not fit one, it belongs in a shell.",
                "Move content and calculations first, screens second, platform integrations last.",
                "Decide before the port which features iOS will not have yet, and write that down.",
                "Keep platform-only tests with their shell and shared tests with the shared module."]},
        ],
        "faq": [
            ["What goes in the shared module of a Kotlin Multiplatform app?", "The domain logic, content, calculations and, with Compose Multiplatform, the screens. Anything that does not need a platform API."],
            ["How do you handle platform differences?", "A small set of interfaces in shared code, implemented by each platform shell and passed to the shared app at startup."],
            ["Can widgets be shared between Android and iOS?", "Not directly. Android widgets and iOS widget extensions use different APIs, so each stays in its own shell."],
            ["Why leave features out of the first iOS release?", "Each needed new native work. Shipping a working first version and adding them later was the safer plan."],
            ["Which tests move to the shared module?", "The ones that describe the product, such as calculation results, because they must pass the same on both platforms."],
        ],
    },
    "tr": {
        "slug": "kotlin-multiplatform-uygulamada-neler-platforma-ozel-kalir",
        "title": "Kotlin Multiplatform Uygulamada Neler Platforma Özel Kalır",
        "desc": "İki küçük uygulamayı Kotlin Multiplatform'a taşıdıktan sonra: ortak kodda, platform kabuklarında neler kaldı ve ilk iOS sürümünde nelerden vazgeçtim.",
        "intro": "İki küçük uygulamayı Kotlin Multiplatform'a taşıdığımda kodun çoğu ortak modüle gitti, kısa bir liste gitmedi. Bu liste yararlı: platformların gerçekten nerede ayrıldığını gösteriyor ve ilk iOS sürümüne ne gireceğine karar verdi. Bu yazı yapıyı, yerli kalan parçaları ve üç özelliği önce iOS'tan çıkarma nedenlerimi anlatıyor.",
        "sections": [
            {"h": "Yapı: bir ortak modül ve iki ince kabuk", "p": [
                "Her uygulama üç parçaya ayrıldı. Ortak modül iki platform için Kotlin kodunu tutar. Android kabuğu yalnızca Android'in yapabildiklerini tutar. iOS kabuğu, bir proje dosyasından üretilen küçük bir Swift projesidir; yalnızca iOS'un yapabildiklerini tutar ve ortak ekranları barındırır.",
                "Ortak modüle alan mantığını, içeriği ve bütün ekranları koydum. Bir uygulamada bu, gökbilimi ve tarih hesaplarını, birleştiricisiyle birlikte metin bankasını, küçük bir saf Kotlin özet işlevini ve her ekranı demek. Metin dosyaları ortak kaynaklara taşındı; böylece iki platform aynı veriyi okuyor."]},
            {"h": "Farkı taşıyan tek arayüz", "p": [
                "Platform denetimlerini kodun içine dağıtmak yerine ortak modül küçük bir arayüz kümesi bildiriyor: platformun kendisi, tercihler, bildirimler, reklamları kaldırma satın alması ve analitik olaylar. Her kabuk bunları kendi araçlarıyla gerçekleştiriyor ve başlangıçta ortak uygulamaya veriyor.",
                "Bu, ortak ekranları dürüst tutar. Bir ekran, nasıl çalıştıklarını bilmeden bildirimleri ya da olayları çağırır; eksik bir özellik işlevsiz bir gerçekleştirmeyle sağlanabilir. Arayüz listesi, iki platformun ayrıldığı her yerin envanteridir de."]},
            {"h": "Android kabuğunda kalanlar", "ul": [
                "Android'in kendi widget sınıflarıyla yapılan ana ekran widget'ları ve bir uygulamada geri sayımı yenilemek için gece yarısı alarmı.",
                "Google Play'e dayanan, iOS karşılığı olmayan uygulama içi güncelleme istemi.",
                "Android'de reklamları kaldırma satın alması için faturalama; ortak satın alma arayüzünün arkasında.",
                "Android'in kendi paylaşım penceresini kullanan görsel paylaşım kartı."]},
            {"h": "iOS kabuğunda kalanlar", "ul": [
                "Swift ile bağlanan banner reklamlar ve onay formu.",
                "Analitik olaylarını ortak koddan iOS analitik kitaplığına gönderen köprü.",
                "App Store'a özgü şeyler: paket kimlikleri, çökme raporlayıcının sembol yükleme adımı ve mağaza kaydının kendisi."]},
            {"h": "İlk iOS sürümünde bıraktığım üç özellik", "p": [
                "Üç şey Android'de vardı ama ilk iOS sürümünde yoktu: reklamları kaldırma satın alması, ana ekran widget'ları ve görsel paylaşım kartı. Her biri yeni yerel iş gerektiriyordu: Swift satın alma koduyla bir mağaza ürünü, bir widget uzantısı ve iOS paylaşım penceresinden görsel paylaşımı. iOS şimdilik görsel yerine düz metin paylaşıyor.",
                "Karar bilerek verildi ve sahibiyle, yani kendimle verdim. Çalışan ve incelenmiş bir ilk sürüm, beklemekte olan tam bir sürümden daha değerlidir. İzlediğim kural: ertelenen her şey açıkça söylenir ve onaylanır, sessizce bırakılmaz; iOS profil ekranındaki gizli düğme de bunun parçası."]},
            {"h": "Testler ve kodla birlikte taşınanlar", "p": [
                "Çekirdek sonuçları denetleyen testler, örneğin tarih ve burç hesapları ya da resmî örneklere karşı bir bordro tarzı hesaplayıcı, ortak modüle taşındı ve aynen geçmek zorunda. Kotlin kodunun nerede çalışırsa çalışsın aynı davrandığını söyleyen testler bunlar.",
                "Widget ya da güncelleme denetleyicisi gibi Android sınıflarını çalıştıran testler Android kabuğunda kalır. Hangi testlerin ürünü, hangilerinin bir platformu anlattığına erken karar vermeye değer; çünkü ilk grup taşımada güvenlik ağın olur."]},
            {"h": "Sıradaki uygulama için kısa kural", "ul": [
                "Platform arayüzlerinin listesini yazarak başla; bir özellik hiçbirine uymuyorsa kabuğa aittir.",
                "Önce içeriği ve hesapları, sonra ekranları, en son platform entegrasyonlarını taşı.",
                "Taşımadan önce iOS'un henüz neye sahip olmayacağına karar ver ve yaz.",
                "Yalnız platforma ait testleri kabuğunda, ortak testleri ortak modülde tut."]},
        ],
        "faq": [
            ["Kotlin Multiplatform uygulamanın ortak modülüne ne konur?", "Alan mantığı, içerik, hesaplar ve Compose Multiplatform ile ekranlar. Platform API'sine ihtiyaç duymayan her şey."],
            ["Platform farklarını nasıl yönetiyorsun?", "Ortak kodda küçük bir arayüz kümesi; her platform kabuğu gerçekleştirir ve başlangıçta ortak uygulamaya verir."],
            ["Widget'lar Android ve iOS arasında paylaşılabilir mi?", "Doğrudan hayır. Android widget'ları ve iOS widget uzantıları farklı API'ler kullanır; her biri kendi kabuğunda kalır."],
            ["İlk iOS sürümünden neden özellik çıkarılır?", "Her biri yeni yerel iş gerektiriyordu. Çalışan bir ilk sürümü çıkarıp sonra eklemek daha güvenli plandı."],
            ["Hangi testler ortak modüle taşınır?", "Ürünü anlatanlar, örneğin hesap sonuçları; çünkü iki platformda da aynen geçmeleri gerekir."],
        ],
    },
    "es": {
        "slug": "que-queda-especifico-de-cada-plataforma-en-una-app-de-kotlin-multiplatform",
        "title": "Qué queda específico de cada plataforma en una app KMP",
        "desc": "Tras pasar dos apps a Kotlin Multiplatform: qué vive en el código compartido, qué queda en cada capa de plataforma y qué dejé fuera del primer iOS.",
        "intro": "Cuando pasé dos apps pequeñas a Kotlin Multiplatform, la mayor parte del código fue al módulo compartido y una lista corta no. Esa lista es útil: muestra dónde las plataformas realmente se diferencian y decidió qué salió en la primera versión de iOS. Este artículo recorre la estructura, las piezas que siguieron siendo nativas y las razones para dejar tres funciones fuera de iOS al principio.",
        "sections": [
            {"h": "La estructura: un módulo compartido y dos capas finas", "p": [
                "Cada app pasó a tener tres partes. Un módulo compartido contiene el código Kotlin para ambas plataformas. Una capa de Android contiene lo que solo Android puede hacer. Una capa de iOS, un pequeño proyecto Swift generado a partir de un archivo de proyecto, contiene lo que solo iOS puede hacer y aloja las pantallas compartidas.",
                "En el módulo compartido puse la lógica de dominio, el contenido y todas las pantallas. En una app eso significa los cálculos astronómicos y de fechas, el banco de textos con su ensamblador y una pequeña rutina de resumen en Kotlin puro, y todas las pantallas. Los archivos de texto pasaron a los recursos compartidos, de modo que ambas plataformas leen los mismos datos."]},
            {"h": "La interfaz que lleva la diferencia", "p": [
                "En lugar de dispersar comprobaciones de plataforma por el código, el módulo compartido declara un pequeño conjunto de interfaces: la plataforma en sí, las preferencias, las notificaciones, la compra de quitar anuncios y los eventos de analítica. Cada capa las implementa con sus propias herramientas y entrega la implementación a la app compartida al iniciar.",
                "Esto mantiene honestas las pantallas compartidas. Una pantalla llama a las notificaciones o a los eventos sin saber cómo funcionan, y una función ausente puede resolverse con una implementación vacía. La lista de interfaces es también mi inventario de cada lugar en que las dos plataformas difieren."]},
            {"h": "Lo que quedó en la capa de Android", "ul": [
                "Widgets de pantalla de inicio, hechos con las clases de widget propias de Android y, en una app, una alarma de medianoche para refrescar una cuenta atrás.",
                "El aviso de actualización dentro de la app, que depende de Google Play y no tiene equivalente en iOS.",
                "La facturación de la compra de quitar anuncios en Android, detrás de la interfaz de compra compartida.",
                "La tarjeta de imagen para compartir, que usa el menú de compartir propio de Android."]},
            {"h": "Lo que quedó en la capa de iOS", "ul": [
                "Los anuncios de banner y el formulario de consentimiento, conectados en Swift.",
                "El puente que envía eventos de analítica del código compartido a la biblioteca de analítica de iOS.",
                "Lo específico de App Store: identificadores de paquete, el paso de subida de símbolos del informador de fallos y la ficha de la tienda."]},
            {"h": "Tres funciones que dejé fuera de la primera versión de iOS", "p": [
                "Tres cosas existían en Android y no en la primera versión de iOS: la compra de quitar anuncios, los widgets de pantalla de inicio y la tarjeta de imagen para compartir. Cada una requería trabajo nativo nuevo: un producto de la tienda con código de compra en Swift, una extensión de widget y el uso compartido de imágenes con el menú de compartir de iOS. Por ahora iOS comparte texto plano en lugar de la imagen.",
                "La decisión fue deliberada y la tomé con el dueño, que además soy yo. Una primera versión que funciona y está revisada vale más que una completa que espera. La regla que sigo es que todo lo aplazado se dice en voz alta y se aprueba, no se descarta en silencio, y el botón oculto de la pantalla de perfil de iOS forma parte de eso."]},
            {"h": "Pruebas y lo que viaja con el código", "p": [
                "Las pruebas que comprueban los resultados centrales, como los cálculos de fechas y signos o una calculadora de nómina frente a ejemplos oficiales, pasaron al módulo compartido y deben pasar sin cambios. Son las pruebas que me dicen que el código Kotlin se comporta igual allí donde se ejecute.",
                "Las pruebas que ejercitan clases de Android, como el widget o el comprobador de actualizaciones, se quedan en la capa de Android. Conviene decidir pronto qué pruebas describen el producto y cuáles describen una plataforma, porque el primer grupo se convierte en tu red de seguridad para el traslado."]},
            {"h": "Una regla breve para la próxima app", "ul": [
                "Empieza escribiendo la lista de interfaces de plataforma; si una función no encaja en ninguna, pertenece a una capa.",
                "Mueve primero el contenido y los cálculos, luego las pantallas y por último las integraciones de plataforma.",
                "Decide antes del traslado qué funciones aún no tendrá iOS y déjalo por escrito.",
                "Mantén las pruebas exclusivas de una plataforma en su capa y las compartidas en el módulo compartido."]},
        ],
        "faq": [
            ["¿Qué va en el módulo compartido de una app Kotlin Multiplatform?", "La lógica de dominio, el contenido, los cálculos y, con Compose Multiplatform, las pantallas. Todo lo que no necesite una API de plataforma."],
            ["¿Cómo se manejan las diferencias entre plataformas?", "Con un pequeño conjunto de interfaces en el código compartido, implementadas por cada capa y entregadas a la app compartida al iniciar."],
            ["¿Se pueden compartir widgets entre Android e iOS?", "No directamente. Los widgets de Android y las extensiones de widget de iOS usan API distintas, así que cada uno queda en su capa."],
            ["¿Por qué dejar funciones fuera de la primera versión de iOS?", "Cada una requería trabajo nativo nuevo. Publicar una primera versión que funcione y añadirlas después era el plan más seguro."],
            ["¿Qué pruebas pasan al módulo compartido?", "Las que describen el producto, como los resultados de los cálculos, porque deben pasar igual en ambas plataformas."],
        ],
    },
    "pt": {
        "slug": "o-que-fica-especifico-de-cada-plataforma-em-um-app-kotlin-multiplatform",
        "title": "O que fica específico de cada plataforma em um app KMP",
        "desc": "Depois de levar dois apps para Kotlin Multiplatform: o que fica no código compartilhado, o que fica em cada camada e o que deixei fora do primeiro iOS.",
        "intro": "Quando levei dois apps pequenos para Kotlin Multiplatform, a maior parte do código foi para o módulo compartilhado e uma lista curta não. Essa lista é útil: mostra onde as plataformas realmente diferem e decidiu o que saiu na primeira versão do iOS. Este artigo percorre a estrutura, as peças que continuaram nativas e as razões para deixar três recursos fora do iOS no início.",
        "sections": [
            {"h": "A estrutura: um módulo compartilhado e duas camadas finas", "p": [
                "Cada app passou a ter três partes. Um módulo compartilhado guarda o código Kotlin para as duas plataformas. Uma camada Android guarda o que só o Android pode fazer. Uma camada iOS, um pequeno projeto Swift gerado a partir de um arquivo de projeto, guarda o que só o iOS pode fazer e hospeda as telas compartilhadas.",
                "No módulo compartilhado coloquei a lógica de domínio, o conteúdo e todas as telas. Em um app isso significa os cálculos astronômicos e de datas, o banco de textos com seu montador e uma pequena rotina de resumo em Kotlin puro, e todas as telas. Os arquivos de texto foram para os recursos compartilhados, então as duas plataformas leem os mesmos dados."]},
            {"h": "A interface que carrega a diferença", "p": [
                "Em vez de espalhar verificações de plataforma pelo código, o módulo compartilhado declara um pequeno conjunto de interfaces: a própria plataforma, as preferências, as notificações, a compra de remover anúncios e os eventos de análise. Cada camada as implementa com suas próprias ferramentas e entrega a implementação ao app compartilhado ao iniciar.",
                "Isso mantém as telas compartilhadas honestas. Uma tela chama notificações ou eventos sem saber como funcionam, e um recurso ausente pode ser fornecido com uma implementação vazia. A lista de interfaces também é o meu inventário de cada lugar em que as duas plataformas diferem."]},
            {"h": "O que ficou na camada Android", "ul": [
                "Widgets de tela inicial, feitos com as classes de widget do próprio Android e, em um app, um alarme à meia-noite para atualizar uma contagem regressiva.",
                "O aviso de atualização dentro do app, que depende do Google Play e não tem equivalente no iOS.",
                "O faturamento da compra de remover anúncios no Android, atrás da interface de compra compartilhada.",
                "O cartão de imagem para compartilhar, que usa a folha de compartilhamento própria do Android."]},
            {"h": "O que ficou na camada iOS", "ul": [
                "Os anúncios de banner e o formulário de consentimento, ligados em Swift.",
                "A ponte que envia eventos de análise do código compartilhado para a biblioteca de análise do iOS.",
                "O que é específico da App Store: identificadores de pacote, a etapa de envio de símbolos do relator de falhas e a própria página da loja."]},
            {"h": "Três recursos que deixei fora do primeiro iOS", "p": [
                "Três coisas existiam no Android e não na primeira versão do iOS: a compra de remover anúncios, os widgets de tela inicial e o cartão de imagem para compartilhar. Cada uma exigia trabalho nativo novo: um produto da loja com código de compra em Swift, uma extensão de widget e o compartilhamento de imagens pela folha de compartilhamento do iOS. Por enquanto o iOS compartilha texto simples em vez da imagem.",
                "A decisão foi deliberada e a tomei com o dono, que por acaso sou eu. Uma primeira versão que funciona e foi revisada vale mais do que uma completa que fica esperando. A regra que sigo é que tudo o que é adiado é dito em voz alta e aprovado, não descartado em silêncio, e o botão oculto na tela de perfil do iOS faz parte disso."]},
            {"h": "Testes e o que viaja com o código", "p": [
                "Os testes que verificam os resultados centrais, como os cálculos de datas e signos ou uma calculadora de folha de pagamento contra exemplos oficiais, foram para o módulo compartilhado e precisam passar sem alterações. São os testes que me dizem que o código Kotlin se comporta igual onde quer que rode.",
                "Os testes que exercitam classes do Android, como o widget ou o verificador de atualizações, ficam na camada Android. Vale decidir cedo quais testes descrevem o produto e quais descrevem uma plataforma, porque o primeiro grupo vira sua rede de segurança para a migração."]},
            {"h": "Uma regra curta para o próximo app", "ul": [
                "Comece escrevendo a lista de interfaces de plataforma; se um recurso não couber em nenhuma, ele pertence a uma camada.",
                "Mova primeiro o conteúdo e os cálculos, depois as telas e por último as integrações de plataforma.",
                "Decida antes da migração quais recursos o iOS ainda não terá e deixe por escrito.",
                "Mantenha os testes exclusivos de uma plataforma na sua camada e os compartilhados no módulo compartilhado."]},
        ],
        "faq": [
            ["O que vai no módulo compartilhado de um app Kotlin Multiplatform?", "A lógica de domínio, o conteúdo, os cálculos e, com o Compose Multiplatform, as telas. Tudo o que não precisa de uma API de plataforma."],
            ["Como lidar com as diferenças entre plataformas?", "Com um pequeno conjunto de interfaces no código compartilhado, implementadas por cada camada e entregues ao app compartilhado ao iniciar."],
            ["Dá para compartilhar widgets entre Android e iOS?", "Não diretamente. Widgets do Android e extensões de widget do iOS usam APIs diferentes, então cada um fica na sua camada."],
            ["Por que deixar recursos fora da primeira versão do iOS?", "Cada um exigia trabalho nativo novo. Lançar uma primeira versão que funciona e adicioná-los depois era o plano mais seguro."],
            ["Quais testes vão para o módulo compartilhado?", "Os que descrevem o produto, como os resultados dos cálculos, porque devem passar igual nas duas plataformas."],
        ],
    },
}

# --- Derinlestirme (22.12.2026, K80): ozet, katman semasi, "nerede duruyor" tablosu. Yalniz yazidaki bilgi.
_D = {
    "en": dict(tldr="Logic, content and screens go to the shared module; widgets, updates, billing, ads and store details stay in the platform shells; where shared screens need them, they go through a small set of interfaces.",
        fig=("Three boxes: Android shell, shared module and iOS shell with what each holds", "Where each part lives."),
        head=["Feature", "Android", "iOS in the first release"], rows=[["Home screen widgets", "Native widget classes", "Left out"], ["Remove ads purchase", "Google Play billing", "Left out"], ["Share as a picture", "Android share sheet", "Plain text only"], ["In-app update prompt", "Google Play", "No counterpart"], ["Banner ads and consent", "Android shell", "Wired up in Swift"]], cap="What differed between the two platforms."),
    "tr": dict(tldr="Mantık, içerik ve ekranlar ortak modüle gider; widget, güncelleme, satın alma, reklam ve mağaza ayrıntıları platform kabuklarında kalır; ortak ekranların ihtiyaç duyduğu yerde az sayıda arayüz üzerinden erişilir.",
        fig=("Üç kutu: Android kabuğu, ortak modül ve iOS kabuğu; her birinde ne olduğu", "Her parçanın yeri."),
        head=["Özellik", "Android", "İlk sürümde iOS"], rows=[["Ana ekran widget'ları", "Yerel widget sınıfları", "Yok"], ["Reklamları kaldırma satın alımı", "Google Play faturalama", "Yok"], ["Görsel olarak paylaşma", "Android paylaşım ekranı", "Yalnız düz metin"], ["Uygulama içi güncelleme istemi", "Google Play", "Karşılığı yok"], ["Banner reklam ve onay", "Android kabuğu", "Swift'te bağlandı"]], cap="İki platform arasında farklı olanlar."),
    "es": dict(tldr="La lógica, el contenido y las pantallas van al módulo compartido; widgets, actualizaciones, compras, anuncios y detalles de la tienda se quedan en las capas de cada plataforma; cuando las pantallas compartidas los necesitan, pasan por unas pocas interfaces.",
        fig=("Tres cajas: capa Android, módulo compartido y capa iOS con lo que contiene cada una", "Dónde vive cada parte."),
        head=["Función", "Android", "iOS en la primera versión"], rows=[["Widgets de pantalla de inicio", "Clases nativas de widgets", "No incluida"], ["Compra para quitar anuncios", "Facturación de Google Play", "No incluida"], ["Compartir como imagen", "Menú de compartir de Android", "Solo texto"], ["Aviso de actualización", "Google Play", "Sin equivalente"], ["Banner y consentimiento", "Capa Android", "Conectado en Swift"]], cap="Lo que cambió entre las dos plataformas."),
    "pt": dict(tldr="Lógica, conteúdo e telas vão para o módulo compartilhado; widgets, atualizações, compras, anúncios e detalhes da loja ficam nas cascas de cada plataforma; quando as telas compartilhadas precisam deles, passam por poucas interfaces.",
        fig=("Três caixas: casca Android, módulo compartilhado e casca iOS com o que cada uma guarda", "Onde fica cada parte."),
        head=["Recurso", "Android", "iOS na primeira versão"], rows=[["Widgets da tela inicial", "Classes nativas de widget", "Ficou de fora"], ["Compra para remover anúncios", "Faturamento do Google Play", "Ficou de fora"], ["Compartilhar como imagem", "Menu de compartilhar do Android", "Só texto"], ["Aviso de atualização", "Google Play", "Sem equivalente"], ["Banner e consentimento", "Casca Android", "Ligado em Swift"]], cap="O que mudou entre as duas plataformas."),
}
for _l, _d in _D.items():
    _c = POST[_l]; _s = _c["sections"]
    assert len(_s) == 7, len(_s)
    _c["tldr"] = _d["tldr"]
    _s[0]["fig"] = {"img": "layers.{lang}.webp", "alt": _d["fig"][0], "cap": _d["fig"][1]}
    _s[4]["table"] = dict(head=_d["head"], rows=_d["rows"], cap=_d["cap"], rowhead=True)
POST["updated"] = "2026-12-22"
