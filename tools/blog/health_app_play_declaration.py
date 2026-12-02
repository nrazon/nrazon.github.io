# Yazi: Yuruyus oyununun saglik verisini Play Console'da beyan etmek (Health apps formu) ve "iddia dili". Dayanak: Pathkins/market_assets/YUKLEME_REHBERI.md
# bolum 2.11 (secilen kutular, uc izin gerekcesi), Pathkins listing.md (uc zorunlu cumle), PROJE_NOTLARI.md (olcum/reklam kurali).
# Politika maddelerini ANLATMAZ; yalniz bizim girdigimiz beyanlari ve metin kurallarini anlatir, resmi kurallara bak diye yonlendirir.
POST = {"tags": ["android", "health"],
    "id": "health-app-play-declaration-wording", "app": None, "date": "2026-12-06",
    "en": {
        "slug": "declaring-a-walking-games-health-data-in-play-console-and-wording-the-store-page",
        "title": "Declaring a Walking Game's Health Data in Play Console",
        "desc": "What I entered in the Play Console health form for a walking game that reads Health Connect steps, and how I worded the store page without health claims.",
        "intro": "A game that reads steps is not a medical app, but Google Play still wants to know that it touches health data. This post describes what I entered for a walking game that reads steps from Health Connect: the boxes I ticked, the reasons I wrote for each permission and the sentences I keep on the store page. It is one developer's record, not legal advice, so always check Google's current policy text before you submit.",
        "sections": [
            {"h": "Why the form exists for a game", "p": [
                "The game reads steps, walking distance and walk sessions from Health Connect, so Play Console asks for a health apps declaration. The form is not only for medical software. Anything that reads health data has to say what it reads and why, and the answers are reviewed with the app.",
                "Because the review covers this form, I fill it in completely before the first test release. If the data types are not declared, the player sees a message that the app cannot access Health Connect when they try to connect, which breaks the first run."]},
            {"h": "The boxes I ticked", "p": [
                "On the first screen of the form I ticked one category: activity and fitness. I did not tick the medical categories or the research category, because the game does not diagnose, treat or study anything. It is a game that uses walking as an input.",
                "Picking the honest category matters more than picking the one that sounds safest. I would rather describe the app as what it is."]},
            {"h": "One reason per permission", "p": [
                "The second screen asks for a reason for each Health Connect data type. The game requests three: steps, distance and exercise sessions, and nothing else. There is no location, route, heart rate, sleep or background reading.",
                "For steps I wrote what the game does with them in plain terms: the daily step count moves the companion along a trail, each personal goal reached adds a stop, and steps also set the player's goals, award badges and fill their own weekly and monthly history. For distance I explained that it is used together with walk sessions to recognise a brisk walk. For exercise sessions I listed the badges for longer walks and the numbers shown in the player's own history.",
                "Each reason ends with the same two facts: the data is read only while the app is open, and it stays on the device. Those sentences are true, and the code is built so that they stay true."]},
            {"h": "Three sentences that stay on the store page", "ul": [
                "Health Connect is required, so a player knows what to install before they start.",
                "Step data stays on the phone and is never uploaded, sold or used for ads, and there is no account.",
                "The app is a game, not a medical or fitness device, and gives no health advice."],
             "p2": ["These three appear in every language of the listing and I do not delete them when I shorten the text. The privacy policy also carries the limited-use statement for Health Connect data, and the form answers that the app is not a medical device and that the store description has a health notice."]},
            {"h": "Wording that avoids health claims", "p": [
                "The store text talks about walking, a companion, regions and a camp. It does not promise weight loss, fitness results or any medical benefit, and it says rest days are fine. In the game, a quiet day costs nothing and progress never goes backwards.",
                "I also avoid tone that pressures the player. A health claim does not have to be explicit to feel like one; words about guilt, failure or streak loss can read as coaching. Choosing a gentle tone is partly a design decision and partly because a calm voice matches what the game really is."]},
            {"h": "What the code promises", "p": [
                "A declaration is only as good as the code behind it. The game reads Health Connect while it is open and keeps the numbers on the phone. Analytics and crash reports never receive anything derived from walking, such as step counts, stops, badges, goals or history. The few events that are sent describe ads and the camp games, not the player's body.",
                "That rule is not negotiable in my project, because the data safety form says no health data is collected. If a future feature needs that to change, the form, the privacy page and the store text must change first."]},
            {"h": "A checklist before submitting", "ul": [
                "Request only the Health Connect permissions the game actually needs, and say exactly why for each.",
                "Choose the category that matches what the app really does.",
                "Keep the three notice sentences in every language of the listing.",
                "Check that analytics and logs contain nothing derived from health data.",
                "Read Google's current policy before submitting, because wording and categories change."]},
        ],
        "faq": [
            ["Does a game that reads steps need a health apps declaration?", "In my case yes: an app that reads Health Connect data is asked to declare its health features and to explain each data type."],
            ["Which category did you choose?", "Activity and fitness only. The medical and research categories do not describe a walking game."],
            ["What happens if the data types are not declared?", "The player may see a message that the app cannot access Health Connect when they try to connect it."],
            ["Do you collect health data?", "No. Steps are read on the device while the game is open and are not uploaded, and analytics never receives walking data."],
            ["Is this legal or policy advice?", "No. It is one developer's record of what was entered. Check Google's current policy text before you submit."],
        ],
    },
    "tr": {
        "slug": "yuruyus-oyununun-saglik-verisini-play-consolede-beyan-etmek",
        "title": "Yürüyüş Oyununun Sağlık Verisini Play Console'da Beyan Etmek",
        "desc": "Health Connect'ten adım okuyan yürüyüş oyunu için Play Console sağlık formuna ne girdim ve mağaza sayfasını sağlık iddiası olmadan nasıl yazdım.",
        "intro": "Adım okuyan bir oyun tıbbi uygulama değildir, ama Google Play yine de sağlık verisine dokunduğunu bilmek ister. Bu yazı, Health Connect'ten adım okuyan bir yürüyüş oyunu için neleri girdiğimi anlatıyor: işaretlediğim kutular, her izin için yazdığım gerekçeler ve mağaza sayfasında tuttuğum cümleler. Bir geliştiricinin kaydıdır, hukuki tavsiye değildir; göndermeden önce Google'ın güncel politika metnine mutlaka bak.",
        "sections": [
            {"h": "Form bir oyun için neden var?", "p": [
                "Oyun, Health Connect'ten adım, yürüme mesafesi ve yürüyüş etkinliklerini okuduğu için Play Console sağlık uygulaması beyanı ister. Form yalnızca tıbbi yazılımlar için değildir. Sağlık verisi okuyan her şey neyi neden okuduğunu söylemelidir ve cevaplar uygulamayla birlikte incelenir.",
                "İnceleme bu formu da kapsadığı için ilk test sürümünden önce formu eksiksiz dolduruyorum. Veri türleri beyan edilmezse oyuncu bağlanmaya çalıştığında uygulamanın Health Connect'e erişemediğini söyleyen bir ileti görür; bu da ilk açılışı bozar."]},
            {"h": "İşaretlediğim kutular", "p": [
                "Formun ilk ekranında tek bir kategori işaretledim: etkinlik ve spor. Tıbbi kategorileri ya da araştırma kategorisini işaretlemedim, çünkü oyun hiçbir şeyi teşhis etmez, tedavi etmez, incelemez. Yürümeyi girdi olarak kullanan bir oyundur.",
                "Dürüst kategoriyi seçmek, en güvenli görüneni seçmekten daha önemlidir. Uygulamayı olduğu şey olarak anlatmayı tercih ederim."]},
            {"h": "Her izin için bir gerekçe", "p": [
                "İkinci ekran her Health Connect veri türü için bir gerekçe ister. Oyun üçünü istiyor: adım, mesafe ve egzersiz etkinlikleri; başka hiçbir şey yok. Konum, rota, nabız, uyku ya da arka planda okuma yoktur.",
                "Adım için oyunun onunla ne yaptığını sade biçimde yazdım: günlük adım sayısı yoldaşı patikada ilerletir, ulaşılan her kişisel hedef bir durak ekler, adımlar ayrıca oyuncunun hedeflerini belirler, rozet kazandırır ve kendi haftalık ve aylık geçmişini doldurur. Mesafe için, yürüyüş etkinlikleriyle birlikte tempolu bir yürüyüşü tanımak için kullanıldığını açıkladım. Egzersiz etkinlikleri için daha uzun yürüyüşlerin rozetlerini ve oyuncunun kendi geçmişinde gösterilen sayıları yazdım.",
                "Her gerekçe aynı iki gerçekle biter: veri yalnız uygulama açıkken okunur ve cihazda kalır. Bu cümleler doğru; kod da doğru kalmaları için öyle kurulmuş."]},
            {"h": "Mağaza sayfasında kalan üç cümle", "ul": [
                "Health Connect gereklidir; oyuncu başlamadan önce neyi kuracağını bilir.",
                "Adım verisi telefonda kalır; yüklenmez, satılmaz, reklam için kullanılmaz ve hesap yoktur.",
                "Uygulama bir oyundur; tıbbi ya da spor ölçüm cihazı değildir ve sağlık tavsiyesi vermez."],
             "p2": ["Bu üçü listenin her dilinde yer alıyor ve metni kısaltırken silmiyorum. Gizlilik politikası da Health Connect verisi için sınırlı kullanım ifadesini taşıyor; form, uygulamanın tıbbi cihaz olmadığını ve mağaza açıklamasında sağlık uyarısı bulunduğunu cevaplıyor."]},
            {"h": "Sağlık iddiasından kaçınan dil", "p": [
                "Mağaza metni yürüyüşten, bir yoldaştan, bölgelerden ve bir kamptan söz ediyor. Kilo vermeyi, spor sonuçlarını ya da herhangi bir tıbbi yarar vaat etmiyor ve dinlenme günlerinin sorun olmadığını söylüyor. Oyunda hareketsiz bir gün hiçbir şeye mal olmaz ve ilerleme asla geriye gitmez.",
                "Oyuncuya baskı yapan bir tondan da kaçınıyorum. Bir sağlık iddiasının açık olması gerekmez; suçluluk, başarısızlık ya da seri kaybı sözleri koçluk gibi okunabilir. Nazik bir ton seçmek kısmen bir tasarım kararı, kısmen de sakin bir sesin oyunun gerçekte ne olduğuna uyması."]},
            {"h": "Kodun verdiği söz", "p": [
                "Bir beyan, arkasındaki kod kadar iyidir. Oyun Health Connect'i açıkken okur ve sayıları telefonda tutar. Analitik ve çökme raporları yürüyüşten türeyen hiçbir şey almaz: adım sayısı, durak, rozet, hedef ya da geçmiş. Gönderilen az sayıdaki olay reklamları ve kamp oyunlarını anlatır, oyuncunun bedenini değil.",
                "Benim projemde bu kural pazarlığa kapalı, çünkü veri güvenliği formu sağlık verisi toplanmadığını söylüyor. İleride bir özellik bunun değişmesini gerektirirse önce form, gizlilik sayfası ve mağaza metni değişmeli."]},
            {"h": "Göndermeden önce kontrol listesi", "ul": [
                "Yalnız oyunun gerçekten ihtiyaç duyduğu Health Connect izinlerini iste ve her biri için tam nedenini yaz.",
                "Uygulamanın gerçekte yaptığıyla eşleşen kategoriyi seç.",
                "Üç bildirim cümlesini listenin her dilinde tut.",
                "Analitik ve günlüklerde sağlık verisinden türeyen hiçbir şey olmadığını doğrula.",
                "Göndermeden önce Google'ın güncel politikasını oku; ifadeler ve kategoriler değişir."]},
        ],
        "faq": [
            ["Adım okuyan bir oyun sağlık uygulaması beyanı gerektirir mi?", "Benim durumumda evet: Health Connect verisi okuyan bir uygulamadan sağlık özelliklerini beyan etmesi ve her veri türünü açıklaması istenir."],
            ["Hangi kategoriyi seçtin?", "Yalnız etkinlik ve spor. Tıbbi ve araştırma kategorileri bir yürüyüş oyununu anlatmaz."],
            ["Veri türleri beyan edilmezse ne olur?", "Oyuncu bağlamaya çalıştığında uygulamanın Health Connect'e erişemediğini söyleyen bir ileti görebilir."],
            ["Sağlık verisi topluyor musun?", "Hayır. Adımlar cihazda, oyun açıkken okunur; yüklenmez ve analitiğe yürüyüş verisi gitmez."],
            ["Bu hukuki ya da politika tavsiyesi mi?", "Hayır. Girilenlerin bir geliştiricinin kaydıdır. Göndermeden önce Google'ın güncel politika metnine bak."],
        ],
    },
    "es": {
        "slug": "declarar-los-datos-de-salud-de-un-juego-de-caminar-en-play-console",
        "title": "Declarar datos de salud de un juego de caminar en Play Console",
        "desc": "Qué ingresé en el formulario de salud de Play Console para un juego que lee pasos de Health Connect y cómo redacté la ficha sin afirmaciones de salud.",
        "intro": "Un juego que lee pasos no es una app médica, pero Google Play igualmente quiere saber que toca datos de salud. Este artículo describe lo que ingresé para un juego de caminar que lee pasos de Health Connect: las casillas que marqué, los motivos que escribí para cada permiso y las frases que mantengo en la ficha de la tienda. Es el registro de un desarrollador, no asesoría legal, así que revisa siempre el texto vigente de la política de Google antes de enviar.",
        "sections": [
            {"h": "Por qué existe el formulario para un juego", "p": [
                "El juego lee pasos, distancia caminada y sesiones de caminata desde Health Connect, por lo que Play Console pide una declaración de apps de salud. El formulario no es solo para software médico. Cualquier app que lea datos de salud debe decir qué lee y por qué, y las respuestas se revisan junto con la app.",
                "Como la revisión incluye este formulario, lo relleno por completo antes de la primera versión de prueba. Si no se declaran los tipos de datos, el jugador ve un mensaje de que la app no puede acceder a Health Connect cuando intenta conectarla, lo que estropea el primer uso."]},
            {"h": "Las casillas que marqué", "p": [
                "En la primera pantalla del formulario marqué una sola categoría: actividad y fitness. No marqué las categorías médicas ni la de investigación, porque el juego no diagnostica, no trata ni estudia nada. Es un juego que usa caminar como entrada.",
                "Elegir la categoría honesta importa más que elegir la que suene más segura. Prefiero describir la app como lo que es."]},
            {"h": "Un motivo por permiso", "p": [
                "La segunda pantalla pide un motivo para cada tipo de dato de Health Connect. El juego solicita tres: pasos, distancia y sesiones de ejercicio, y nada más. No hay ubicación, ruta, frecuencia cardíaca, sueño ni lectura en segundo plano.",
                "Para los pasos escribí en términos sencillos lo que el juego hace con ellos: el recuento diario de pasos hace avanzar al compañero por un sendero, cada meta personal alcanzada añade una parada, y los pasos también fijan las metas del jugador, otorgan insignias y llenan su propio historial semanal y mensual. Para la distancia expliqué que se usa junto con las sesiones de caminata para reconocer una caminata rápida. Para las sesiones de ejercicio enumeré las insignias de caminatas más largas y las cifras que se muestran en el historial del propio jugador.",
                "Cada motivo termina con los mismos dos hechos: los datos se leen solo mientras la app está abierta y permanecen en el dispositivo. Esas frases son ciertas, y el código está hecho para que sigan siéndolo."]},
            {"h": "Tres frases que se quedan en la ficha", "ul": [
                "Health Connect es necesario, para que el jugador sepa qué instalar antes de empezar.",
                "Los datos de pasos se quedan en el teléfono y nunca se suben, venden ni usan para anuncios, y no hay cuenta.",
                "La app es un juego, no un dispositivo médico ni deportivo, y no da consejos de salud."],
             "p2": ["Estas tres aparecen en cada idioma de la ficha y no las borro cuando acorto el texto. La política de privacidad también incluye la declaración de uso limitado para los datos de Health Connect, y el formulario responde que la app no es un dispositivo médico y que la descripción de la tienda tiene un aviso de salud."]},
            {"h": "Una redacción que evita afirmaciones de salud", "p": [
                "El texto de la tienda habla de caminar, de un compañero, de regiones y de un campamento. No promete pérdida de peso, resultados de fitness ni ningún beneficio médico, y dice que los días de descanso están bien. En el juego, un día tranquilo no cuesta nada y el progreso nunca retrocede.",
                "También evito un tono que presione al jugador. Una afirmación de salud no tiene que ser explícita para sentirse como tal; las palabras sobre culpa, fracaso o pérdida de racha pueden sonar a entrenamiento. Elegir un tono amable es en parte una decisión de diseño y en parte porque una voz tranquila encaja con lo que el juego realmente es."]},
            {"h": "Lo que promete el código", "p": [
                "Una declaración vale lo que vale el código que la respalda. El juego lee Health Connect mientras está abierto y mantiene las cifras en el teléfono. Las analíticas y los informes de fallos nunca reciben nada derivado de caminar, como recuentos de pasos, paradas, insignias, metas o historial. Los pocos eventos que se envían describen anuncios y los juegos del campamento, no el cuerpo del jugador.",
                "Esa regla no es negociable en mi proyecto, porque el formulario de seguridad de datos dice que no se recogen datos de salud. Si una función futura exigiera cambiarlo, primero deben cambiar el formulario, la página de privacidad y el texto de la tienda."]},
            {"h": "Una lista antes de enviar", "ul": [
                "Solicita solo los permisos de Health Connect que el juego realmente necesita y explica con exactitud por qué para cada uno.",
                "Elige la categoría que coincide con lo que la app hace de verdad.",
                "Mantén las tres frases de aviso en cada idioma de la ficha.",
                "Comprueba que las analíticas y los registros no contienen nada derivado de datos de salud.",
                "Lee la política vigente de Google antes de enviar, porque las redacciones y las categorías cambian."]},
        ],
        "faq": [
            ["¿Un juego que lee pasos necesita la declaración de apps de salud?", "En mi caso sí: a una app que lee datos de Health Connect se le pide declarar sus funciones de salud y explicar cada tipo de dato."],
            ["¿Qué categoría elegiste?", "Solo actividad y fitness. Las categorías médica y de investigación no describen un juego de caminar."],
            ["¿Qué pasa si no se declaran los tipos de datos?", "El jugador puede ver un mensaje de que la app no puede acceder a Health Connect cuando intenta conectarla."],
            ["¿Recoges datos de salud?", "No. Los pasos se leen en el dispositivo mientras el juego está abierto, no se suben, y la analítica nunca recibe datos de caminata."],
            ["¿Es asesoría legal o de políticas?", "No. Es el registro de un desarrollador sobre lo que ingresó. Revisa el texto vigente de la política de Google antes de enviar."],
        ],
    },
    "pt": {
        "slug": "declarar-os-dados-de-saude-de-um-jogo-de-caminhada-no-play-console",
        "title": "Declarar dados de saúde de um jogo de caminhada no Play Console",
        "desc": "O que preenchi no formulário de saúde do Play Console para um jogo que lê passos do Health Connect e como redigi a página sem alegações de saúde.",
        "intro": "Um jogo que lê passos não é um app médico, mas o Google Play ainda assim quer saber que ele toca em dados de saúde. Este artigo descreve o que preenchi para um jogo de caminhada que lê passos do Health Connect: as caixas que marquei, os motivos que escrevi para cada permissão e as frases que mantenho na página da loja. É o registro de um desenvolvedor, não aconselhamento jurídico, então confira sempre o texto atual da política do Google antes de enviar.",
        "sections": [
            {"h": "Por que o formulário existe para um jogo", "p": [
                "O jogo lê passos, distância caminhada e sessões de caminhada do Health Connect, por isso o Play Console pede uma declaração de apps de saúde. O formulário não é só para software médico. Tudo o que lê dados de saúde precisa dizer o que lê e por quê, e as respostas são analisadas junto com o app.",
                "Como a análise inclui esse formulário, eu o preencho por completo antes da primeira versão de teste. Se os tipos de dados não forem declarados, o jogador vê uma mensagem de que o app não consegue acessar o Health Connect quando tenta conectá-lo, o que estraga a primeira execução."]},
            {"h": "As caixas que marquei", "p": [
                "Na primeira tela do formulário marquei uma única categoria: atividade e fitness. Não marquei as categorias médicas nem a de pesquisa, porque o jogo não diagnostica, não trata nem estuda nada. É um jogo que usa a caminhada como entrada.",
                "Escolher a categoria honesta importa mais do que escolher a que parece mais segura. Prefiro descrever o app como o que ele é."]},
            {"h": "Um motivo por permissão", "p": [
                "A segunda tela pede um motivo para cada tipo de dado do Health Connect. O jogo solicita três: passos, distância e sessões de exercício, e nada mais. Não há localização, rota, frequência cardíaca, sono nem leitura em segundo plano.",
                "Para os passos escrevi em termos simples o que o jogo faz com eles: a contagem diária de passos leva o companheiro pela trilha, cada meta pessoal atingida acrescenta uma parada, e os passos também definem as metas do jogador, concedem medalhas e preenchem o seu próprio histórico semanal e mensal. Para a distância expliquei que ela é usada junto com as sessões de caminhada para reconhecer uma caminhada rápida. Para as sessões de exercício listei as medalhas de caminhadas mais longas e os números mostrados no histórico do próprio jogador.",
                "Cada motivo termina com os mesmos dois fatos: os dados são lidos apenas enquanto o app está aberto e permanecem no dispositivo. Essas frases são verdadeiras, e o código foi feito para que continuem sendo."]},
            {"h": "Três frases que ficam na página da loja", "ul": [
                "O Health Connect é necessário, para que o jogador saiba o que instalar antes de começar.",
                "Os dados de passos ficam no telefone e nunca são enviados, vendidos nem usados para anúncios, e não há conta.",
                "O app é um jogo, não um aparelho médico ou esportivo, e não dá conselhos de saúde."],
             "p2": ["Essas três aparecem em todos os idiomas da página e eu não as apago quando encurto o texto. A política de privacidade também traz a declaração de uso limitado para os dados do Health Connect, e o formulário responde que o app não é um aparelho médico e que a descrição da loja tem um aviso de saúde."]},
            {"h": "Uma redação que evita alegações de saúde", "p": [
                "O texto da loja fala de caminhada, de um companheiro, de regiões e de um acampamento. Não promete perda de peso, resultados de condicionamento nem qualquer benefício médico, e diz que dias de descanso não têm problema. No jogo, um dia parado não custa nada e o progresso nunca volta para trás.",
                "Também evito um tom que pressione o jogador. Uma alegação de saúde não precisa ser explícita para parecer uma; palavras sobre culpa, fracasso ou perda de sequência podem soar como treinamento. Escolher um tom gentil é em parte uma decisão de design e em parte porque uma voz calma combina com o que o jogo realmente é."]},
            {"h": "O que o código promete", "p": [
                "Uma declaração vale tanto quanto o código que a sustenta. O jogo lê o Health Connect enquanto está aberto e mantém os números no telefone. A análise e os relatórios de falhas nunca recebem nada derivado da caminhada, como contagem de passos, paradas, medalhas, metas ou histórico. Os poucos eventos enviados descrevem anúncios e os jogos do acampamento, não o corpo do jogador.",
                "Essa regra não é negociável no meu projeto, porque o formulário de segurança de dados diz que nenhum dado de saúde é coletado. Se um recurso futuro exigir mudar isso, primeiro precisam mudar o formulário, a página de privacidade e o texto da loja."]},
            {"h": "Uma lista antes de enviar", "ul": [
                "Solicite apenas as permissões do Health Connect de que o jogo realmente precisa e explique exatamente o motivo de cada uma.",
                "Escolha a categoria que corresponde ao que o app realmente faz.",
                "Mantenha as três frases de aviso em todos os idiomas da página.",
                "Confirme que a análise e os registros não contêm nada derivado de dados de saúde.",
                "Leia a política atual do Google antes de enviar, porque redações e categorias mudam."]},
        ],
        "faq": [
            ["Um jogo que lê passos precisa da declaração de apps de saúde?", "No meu caso sim: um app que lê dados do Health Connect precisa declarar seus recursos de saúde e explicar cada tipo de dado."],
            ["Qual categoria você escolheu?", "Apenas atividade e fitness. As categorias médica e de pesquisa não descrevem um jogo de caminhada."],
            ["O que acontece se os tipos de dados não forem declarados?", "O jogador pode ver uma mensagem de que o app não consegue acessar o Health Connect quando tenta conectá-lo."],
            ["Você coleta dados de saúde?", "Não. Os passos são lidos no dispositivo enquanto o jogo está aberto, não são enviados, e a análise nunca recebe dados de caminhada."],
            ["Isto é aconselhamento jurídico ou de políticas?", "Não. É o registro de um desenvolvedor sobre o que preencheu. Confira o texto atual da política do Google antes de enviar."],
        ],
    },
}
