# Yazi: Komut satirindan Blender'da yakalanan tuzaklar (soluk renk, toon gorunum, boolean sirasi, surumlu sprite seti).
# Dayanak: Referans/tuzaklar.md (Blender 5.3, -b -P, Standard donusumu, modifier_move_to_index), TicTacToe/market_assets/blender/render_pieces.py,
# Slinglings/tools/blender_props.py (SLING_TOON, ShaderToRGB, EEVEE), Bellvault/tools/blender_arka.py + blender_symbols.py (view_transform), Flowlings/PROJE_NOTLARI.md (v1-v4).
POST = {"tags": ["devlog", "game-design"],
    "id": "blender-command-line-traps", "app": None, "date": "2026-12-05",
    "en": {
        "slug": "blender-from-the-command-line-pale-colours-toon-shading-and-boolean-order",
        "title": "Blender From the Command Line: Pale Colours and Boolean Order",
        "desc": "Traps from rendering game art with Blender scripts: pale colours, a three-tone toon look, boolean modifier order and keeping sprite sets in versions.",
        "intro": "I make the art for my games with Blender scripts that run without opening the program. It is fast and repeatable, but a few things behave differently from the screen you see when you work by hand. These are the traps I hit, with the fixes that are now in my scripts: washed-out colours, a toon look built from nodes, a boolean that ignores order and the habit of keeping sprite sets in versions.",
        "sections": [
            {"h": "The setup: a script, a background run, a PNG", "p": [
                "Blender 5.3 runs from the command line in background mode with a script, so a single command builds the whole scene and renders it. Every script starts from factory settings with an empty scene, so nothing from a previous session leaks in. On my machine a 768 pixel transparent PNG of a single piece takes about seven seconds with the CPU path tracer, which makes it practical to re-render a whole set after a change.",
                "The reason to script is repeatability. Colours, camera, lights and sizes are numbers in a file under version control, so a tweak is a one-line change and every asset in a set stays consistent. The cost is that you only see the result after the render, which is where the first trap lives."]},
            {"h": "Trap 1: the colours come out pale", "p": [
                "My first renders looked washed out compared with the colours I had set. The cause was the view transform. In Blender 5 the default is a filmic style transform that compresses highlights and lowers saturation, which is nice for photorealism and wrong for flat game art where a green material should look like the green you picked.",
                "The fix is one line in the script: set the scene view transform to Standard. I put it right after resetting to factory settings in every render script, because the setting belongs to the scene and a freshly reset scene starts with the default again."]},
            {"h": "Trap 2: a boolean union that needs the right place in the stack", "p": [
                "To make a tic-tac-toe cross from two bars without a seam where they cross, I join them with a boolean union modifier. The trap is the order. A modifier stack runs from top to bottom and a new modifier is added at the end, so the boolean would run after the bevel and the subdivision, on geometry that is already smoothed. I want it between the two.",
                "The fix has three parts. The union modifier uses the exact solver. The object that owns the modifier must be the active object. Then the modifier is moved to the position I want, here index one, with the operator that moves a modifier to an index. The second bar is hidden from both the viewport and the render, so only the joined result is visible. The order of the stack is part of the design, so I write it down in a comment next to the code: bevel, boolean union, subdivision."]},
            {"h": "Trap 3: a toon look from nodes", "p": [
                "For the planets in one game I wanted a printed, flat look with three tones instead of realistic shading. The recipe is a chain of nodes. The shader output goes into a Shader to RGB node, which turns the lit result into a plain colour. A conversion to black and white gives a single brightness value. A colour ramp with constant interpolation and three stops maps that brightness to three fixed greys, around fifty, seventy-six and one hundred percent. The result is multiplied with the material colour and sent to an emission shader as the surface.",
                "This works with the real-time render engine, which is what that script uses, and the toon look is switched by an environment variable so the same script can still produce the older realistic version. That switch saved me when I wanted to compare the two on a phone."]},
            {"h": "Keep sprite sets in versions", "p": [
                "My pipe puzzle's sprites went through four script versions. The first set was playable but players described the colours and characters as lifeless, so the second version used richer colours. The third added a rain cloud source piece, and the fourth added hexagonal tiles with clay bases and curved pipe pieces. Each version is a separate script, so I can still re-render the old set to compare.",
                "Versioned scripts also make it safe to experiment. The post-processing step runs over everything, and a preview sheet is generated each time, so a bad idea costs a few minutes and nothing else."]},
            {"h": "A checklist for scripted rendering", "ul": [
                "Start every script from factory settings with an empty scene.",
                "Set the view transform to Standard when colours must match what you chose.",
                "Write the modifier order down and move the boolean to its place explicitly.",
                "Hide helper objects from both the viewport and the render.",
                "Put a look switch, such as toon or realistic, behind an environment variable.",
                "Keep every version of a sprite set as its own script and generate a preview sheet."]},
        ],
        "faq": [
            ["Why do my Blender script renders look pale?", "The default view transform in recent versions compresses colour. Set the scene view transform to Standard for flat, accurate colours."],
            ["Why does my boolean modifier give the wrong shape?", "Modifiers run in stack order. Move the boolean to the position you need and make its owner the active object first."],
            ["How do I get a toon look in Blender?", "Pass the shader through Shader to RGB, convert to brightness, map it with a constant colour ramp to a few tones and use the result as an emission colour."],
            ["Can I run Blender without opening it?", "Yes. Run it in background mode with a Python script, and it builds and renders the scene by itself."],
            ["Why keep old versions of the sprite scripts?", "They let you re-render an older set to compare it with a new one and make experiments safe."],
        ],
    },
    "tr": {
        "slug": "komut-satirindan-blender-soluk-renkler-toon-gorunum-ve-boolean-sirasi",
        "title": "Komut Satırından Blender: Soluk Renkler ve Boolean Sırası",
        "desc": "Blender betikleriyle oyun görseli üretirken tuzaklar: soluk renkler, üç tonlu toon görünüm, boolean sırası ve sprite setlerini sürümlü tutma.",
        "intro": "Oyunlarımın görsellerini, programı açmadan çalışan Blender betikleriyle üretiyorum. Hızlı ve tekrarlanabilir, ama elle çalışırken gördüğün ekrandan birkaç şey farklı davranıyor. Bunlar karşılaştığım tuzaklar ve artık betiklerimde duran çözümleri: solmuş renkler, düğümlerle kurulan bir toon görünüm, sırayı umursamayan bir boolean ve sprite setlerini sürümler halinde tutma alışkanlığı.",
        "sections": [
            {"h": "Kurulum: bir betik, arka planda çalıştırma, bir PNG", "p": [
                "Blender 5.3 komut satırından arka plan kipinde bir betikle çalışır; tek bir komut bütün sahneyi kurar ve çizer. Her betik fabrika ayarlarından boş bir sahneyle başlar, böylece önceki oturumdan hiçbir şey sızmaz. Benim makinemde tek bir parçanın 768 piksellik şeffaf PNG'si işlemcili yol izleyiciyle yaklaşık yedi saniye sürüyor; bu da bir değişiklikten sonra bütün bir seti yeniden çizmeyi pratik kılıyor.",
                "Betik yazmanın nedeni tekrarlanabilirliktir. Renkler, kamera, ışıklar ve boyutlar sürüm denetimindeki bir dosyada sayılardır; bir ince ayar tek satırlık değişikliktir ve setteki her varlık tutarlı kalır. Bedeli, sonucu ancak çizimden sonra görmen; ilk tuzak da burada."]},
            {"h": "Tuzak 1: renkler soluk çıkıyor", "p": [
                "İlk çizimlerim ayarladığım renklere göre solgun görünüyordu. Sebep görünüm dönüşümüydü. Blender 5'te varsayılan, parlak yerleri sıkıştıran ve doygunluğu düşüren film benzeri bir dönüşümdür; gerçekçilik için güzeldir ama yeşil bir malzemenin seçtiğin yeşil gibi görünmesi gereken düz oyun görselleri için yanlıştır.",
                "Çözüm betikte tek satır: sahnenin görünüm dönüşümünü Standard yap. Bunu her çizim betiğinde fabrika ayarlarına döndürmeden hemen sonra koyuyorum, çünkü ayar sahneye aittir ve yeni sıfırlanmış sahne yine varsayılanla başlar."]},
            {"h": "Tuzak 2: yığındaki yerini isteyen boolean birleşimi", "p": [
                "Bir tic-tac-toe çarpısını iki çubuktan, kesiştikleri yerde dikiş olmadan yapmak için onları bir boolean birleşim değiştiricisiyle birleştiriyorum. Tuzak sıradır. Değiştirici yığını yukarıdan aşağı çalışır ve yeni bir değiştirici sona eklenir; yani boolean, pah ve alt bölmeden sonra, zaten yumuşatılmış geometri üzerinde çalışırdı. Ben onu ikisinin arasında istiyorum.",
                "Çözümün üç parçası var. Birleşim değiştiricisi tam (exact) çözücüyü kullanır. Değiştiricinin sahibi etkin nesne olmalıdır. Sonra değiştirici, onu bir sıraya taşıyan işleçle istediğim konuma, burada bir numaraya taşınır. İkinci çubuk hem görünümden hem çizimden gizlenir; yalnız birleşik sonuç görünür. Yığının sırası tasarımın parçasıdır, bu yüzden kodun yanına bir yorumla yazıyorum: pah, boolean birleşim, alt bölme."]},
            {"h": "Tuzak 3: düğümlerle toon görünüm", "p": [
                "Bir oyundaki gezegenler için gerçekçi gölgeleme yerine, üç tonlu, basılmış gibi düz bir görünüm istedim. Tarif bir düğüm zinciri. Gölgelendirici çıktısı, aydınlatılmış sonucu düz bir renge çeviren Shader to RGB düğümüne gider. Siyah beyaza çevirme tek bir parlaklık değeri verir. Sabit aradeğerlemeli ve üç duraklı bir renk rampası bu parlaklığı yüzde elli, yetmiş altı ve yüz civarında üç sabit griye eşler. Sonuç malzeme rengiyle çarpılır ve yüzey olarak bir yayma (emission) gölgelendiricisine verilir.",
                "Bu, o betiğin kullandığı gerçek zamanlı çizim motoruyla çalışır ve toon görünüm bir ortam değişkeniyle açılıp kapanır; aynı betik hâlâ eski gerçekçi sürümü üretebilir. İkisini telefonda karşılaştırmak istediğimde bu anahtar beni kurtardı."]},
            {"h": "Sprite setlerini sürümler halinde tut", "p": [
                "Boru bulmacamın sprite'ları dört betik sürümünden geçti. İlk set oynanabilirdi ama oyuncular renkleri ve karakterleri cansız buldu; ikinci sürüm daha zengin renk kullandı. Üçüncü sürüm bir yağmur bulutu kaynak parçası ekledi, dördüncüsü kil tabanlı altıgen karolar ve eğri boru parçaları getirdi. Her sürüm ayrı bir betik; eski seti yeniden çizip karşılaştırabiliyorum.",
                "Sürümlü betikler denemeyi de güvenli yapar. Son işlem adımı her şey üzerinde çalışır ve her seferinde bir önizleme sayfası üretilir; kötü bir fikir birkaç dakikaya mal olur, başka bir şeye değil."]},
            {"h": "Betikli çizim için kontrol listesi", "ul": [
                "Her betiği fabrika ayarlarından, boş bir sahneyle başlat.",
                "Renklerin seçtiğinle eşleşmesi gerekiyorsa görünüm dönüşümünü Standard yap.",
                "Değiştirici sırasını yaz ve boolean'ı yerine açıkça taşı.",
                "Yardımcı nesneleri hem görünümden hem çizimden gizle.",
                "Toon ya da gerçekçi gibi bir görünüm anahtarını ortam değişkeninin arkasına koy.",
                "Sprite setinin her sürümünü ayrı bir betik olarak tut ve önizleme sayfası üret."]},
        ],
        "faq": [
            ["Blender betik çizimlerim neden soluk görünüyor?", "Son sürümlerdeki varsayılan görünüm dönüşümü rengi sıkıştırır. Düz ve doğru renkler için sahnenin görünüm dönüşümünü Standard yap."],
            ["Boolean değiştiricim neden yanlış şekil veriyor?", "Değiştiriciler yığın sırasıyla çalışır. Boolean'ı gereken konuma taşı ve önce sahibini etkin nesne yap."],
            ["Blender'da toon görünümü nasıl elde ederim?", "Gölgelendiriciyi Shader to RGB'den geçir, parlaklığa çevir, sabit bir renk rampasıyla birkaç tona eşle ve sonucu yayma rengi olarak kullan."],
            ["Blender'ı açmadan çalıştırabilir miyim?", "Evet. Bir Python betiğiyle arka plan kipinde çalıştır; sahneyi kendisi kurar ve çizer."],
            ["Sprite betiklerinin eski sürümleri neden saklanır?", "Eski bir seti yeniden çizip yenisiyle karşılaştırmanı sağlar ve denemeyi güvenli kılar."],
        ],
    },
    "es": {
        "slug": "blender-desde-la-linea-de-comandos-colores-palidos-sombreado-toon-y-orden-booleano",
        "title": "Blender por línea de comandos: colores pálidos y orden booleano",
        "desc": "Trampas al renderizar arte de juegos con scripts de Blender: colores pálidos, aspecto toon de tres tonos, orden booleano y sprites con versiones.",
        "intro": "Hago el arte de mis juegos con scripts de Blender que se ejecutan sin abrir el programa. Es rápido y repetible, pero algunas cosas se comportan distinto de la pantalla que ves al trabajar a mano. Estas son las trampas con las que me topé, con las soluciones que ya están en mis scripts: colores desvaídos, un aspecto toon construido con nodos, un booleano que ignora el orden y la costumbre de guardar los sets de sprites por versiones.",
        "sections": [
            {"h": "La configuración: un script, una ejecución en segundo plano, un PNG", "p": [
                "Blender 5.3 se ejecuta desde la línea de comandos en modo de segundo plano con un script, así que un solo comando construye toda la escena y la renderiza. Cada script parte de los ajustes de fábrica con una escena vacía, de modo que nada de una sesión anterior se filtra. En mi equipo, un PNG transparente de 768 píxeles de una sola pieza tarda unos siete segundos con el trazador de rutas por CPU, lo que hace práctico volver a renderizar un set entero tras un cambio.",
                "La razón para usar scripts es la repetibilidad. Los colores, la cámara, las luces y los tamaños son números en un archivo bajo control de versiones, así que un retoque es un cambio de una línea y todos los activos de un set se mantienen coherentes. El coste es que solo ves el resultado después del render, y ahí está la primera trampa."]},
            {"h": "Trampa 1: los colores salen pálidos", "p": [
                "Mis primeros renders se veían desvaídos comparados con los colores que había definido. La causa era la transformación de vista. En Blender 5 la predeterminada es una transformación de estilo cinematográfico que comprime las luces altas y reduce la saturación, lo cual es agradable para el fotorrealismo y erróneo para arte de juego plano, donde un material verde debe verse como el verde que elegiste.",
                "La solución es una línea en el script: poner la transformación de vista de la escena en Standard. La coloco justo después de restablecer los ajustes de fábrica en cada script de render, porque el ajuste pertenece a la escena y una escena recién restablecida vuelve a empezar con el valor predeterminado."]},
            {"h": "Trampa 2: una unión booleana que necesita su lugar en la pila", "p": [
                "Para hacer una cruz de tres en raya con dos barras, sin costura donde se cruzan, las uno con un modificador booleano de unión. La trampa es el orden. La pila de modificadores se ejecuta de arriba abajo y un modificador nuevo se añade al final, así que el booleano se ejecutaría después del bisel y la subdivisión, sobre geometría ya suavizada. Yo lo quiero entre ambos.",
                "La solución tiene tres partes. El modificador de unión usa el solucionador exacto. El objeto dueño del modificador debe ser el objeto activo. Luego el modificador se mueve a la posición que quiero, aquí el índice uno, con el operador que mueve un modificador a un índice. La segunda barra se oculta tanto en la vista como en el render, de modo que solo se ve el resultado unido. El orden de la pila forma parte del diseño, así que lo anoto en un comentario junto al código: bisel, unión booleana, subdivisión."]},
            {"h": "Trampa 3: un aspecto toon con nodos", "p": [
                "Para los planetas de un juego quería un aspecto plano, como impreso, con tres tonos en lugar de un sombreado realista. La receta es una cadena de nodos. La salida del sombreador va a un nodo Shader to RGB, que convierte el resultado iluminado en un color plano. Una conversión a blanco y negro da un solo valor de brillo. Una rampa de color con interpolación constante y tres paradas asigna ese brillo a tres grises fijos, de aproximadamente cincuenta, setenta y seis y cien por ciento. El resultado se multiplica por el color del material y se envía a un sombreador de emisión como superficie.",
                "Esto funciona con el motor de render en tiempo real, que es el que usa ese script, y el aspecto toon se activa con una variable de entorno, de modo que el mismo script aún puede producir la versión realista anterior. Ese interruptor me salvó cuando quise comparar las dos en un teléfono."]},
            {"h": "Guarda los sets de sprites por versiones", "p": [
                "Los sprites de mi puzle de tuberías pasaron por cuatro versiones de script. El primer set era jugable, pero los jugadores describieron los colores y los personajes como sin vida, así que la segunda versión usó colores más ricos. La tercera añadió una pieza de nube de lluvia y la cuarta trajo baldosas hexagonales con bases de arcilla y piezas de tubería curvas. Cada versión es un script aparte, así que aún puedo volver a renderizar el set antiguo para compararlo.",
                "Los scripts con versiones también hacen seguro experimentar. El paso de posprocesado se ejecuta sobre todo y cada vez se genera una hoja de vista previa, de modo que una mala idea cuesta unos minutos y nada más."]},
            {"h": "Lista de comprobación para el render con scripts", "ul": [
                "Empieza cada script desde los ajustes de fábrica con una escena vacía.",
                "Pon la transformación de vista en Standard cuando los colores deban coincidir con los que elegiste.",
                "Anota el orden de los modificadores y mueve el booleano a su sitio de forma explícita.",
                "Oculta los objetos auxiliares tanto en la vista como en el render.",
                "Pon un interruptor de aspecto, como toon o realista, detrás de una variable de entorno.",
                "Guarda cada versión de un set de sprites como un script propio y genera una hoja de vista previa."]},
        ],
        "faq": [
            ["¿Por qué los renders de mis scripts de Blender se ven pálidos?", "La transformación de vista predeterminada de las versiones recientes comprime el color. Pon la transformación de vista de la escena en Standard para colores planos y fieles."],
            ["¿Por qué mi modificador booleano da una forma incorrecta?", "Los modificadores se ejecutan en el orden de la pila. Mueve el booleano a la posición que necesitas y haz que su dueño sea el objeto activo."],
            ["¿Cómo consigo un aspecto toon en Blender?", "Pasa el sombreador por Shader to RGB, conviértelo en brillo, asígnalo con una rampa de color constante a unos pocos tonos y usa el resultado como color de emisión."],
            ["¿Puedo ejecutar Blender sin abrirlo?", "Sí. Ejecútalo en modo de segundo plano con un script de Python y construye y renderiza la escena por sí solo."],
            ["¿Por qué conservar versiones antiguas de los scripts de sprites?", "Permiten volver a renderizar un set anterior para compararlo con uno nuevo y hacen seguro experimentar."],
        ],
    },
    "pt": {
        "slug": "blender-pela-linha-de-comando-cores-palidas-sombreamento-toon-e-ordem-booleana",
        "title": "Blender pela linha de comando: cores pálidas e ordem booleana",
        "desc": "Armadilhas ao renderizar arte de jogos com scripts do Blender: cores pálidas, aparência toon de três tons, ordem booleana e sprites em versões.",
        "intro": "Faço a arte dos meus jogos com scripts do Blender que rodam sem abrir o programa. É rápido e repetível, mas algumas coisas se comportam diferente da tela que você vê ao trabalhar à mão. Estas são as armadilhas em que caí, com as correções que já estão nos meus scripts: cores desbotadas, uma aparência toon montada com nós, um booleano que ignora a ordem e o hábito de guardar os conjuntos de sprites em versões.",
        "sections": [
            {"h": "A configuração: um script, execução em segundo plano, um PNG", "p": [
                "O Blender 5.3 roda pela linha de comando em modo de segundo plano com um script, então um único comando monta toda a cena e a renderiza. Cada script parte das configurações de fábrica com uma cena vazia, de modo que nada de uma sessão anterior vaza. Na minha máquina, um PNG transparente de 768 pixels de uma única peça leva cerca de sete segundos com o rastreador de caminhos por CPU, o que torna prático renderizar de novo um conjunto inteiro depois de uma mudança.",
                "O motivo de usar scripts é a repetibilidade. Cores, câmera, luzes e tamanhos são números num arquivo sob controle de versão, então um ajuste é uma mudança de uma linha e todos os recursos de um conjunto continuam coerentes. O custo é que você só vê o resultado depois da renderização, e é aí que está a primeira armadilha."]},
            {"h": "Armadilha 1: as cores saem pálidas", "p": [
                "Minhas primeiras renderizações pareciam desbotadas em comparação com as cores que eu havia definido. A causa era a transformação de vista. No Blender 5, a padrão é uma transformação de estilo cinematográfico que comprime as altas luzes e reduz a saturação, o que é bom para fotorrealismo e errado para arte de jogo chapada, em que um material verde deve parecer o verde que você escolheu.",
                "A correção é uma linha no script: definir a transformação de vista da cena como Standard. Eu a coloco logo depois de restaurar as configurações de fábrica em cada script de renderização, porque o ajuste pertence à cena e uma cena recém-restaurada volta a começar com o valor padrão."]},
            {"h": "Armadilha 2: uma união booleana que precisa do seu lugar na pilha", "p": [
                "Para fazer um X de jogo da velha com duas barras, sem emenda onde se cruzam, eu as junto com um modificador booleano de união. A armadilha é a ordem. A pilha de modificadores roda de cima para baixo e um modificador novo é adicionado no fim, então o booleano rodaria depois do chanfro e da subdivisão, sobre uma geometria já suavizada. Eu o quero entre os dois.",
                "A correção tem três partes. O modificador de união usa o solucionador exato. O objeto dono do modificador deve ser o objeto ativo. Depois o modificador é movido para a posição que quero, aqui o índice um, com o operador que move um modificador para um índice. A segunda barra é ocultada tanto na vista quanto na renderização, de modo que só o resultado unido aparece. A ordem da pilha faz parte do projeto, então a anoto num comentário junto ao código: chanfro, união booleana, subdivisão."]},
            {"h": "Armadilha 3: uma aparência toon com nós", "p": [
                "Para os planetas de um jogo, eu queria uma aparência chapada, como impressa, com três tons em vez de um sombreamento realista. A receita é uma cadeia de nós. A saída do sombreador vai para um nó Shader to RGB, que transforma o resultado iluminado em uma cor simples. Uma conversão para preto e branco dá um único valor de brilho. Uma rampa de cor com interpolação constante e três paradas mapeia esse brilho para três cinzas fixos, de cerca de cinquenta, setenta e seis e cem por cento. O resultado é multiplicado pela cor do material e enviado a um sombreador de emissão como superfície.",
                "Isso funciona com o motor de renderização em tempo real, que é o que esse script usa, e a aparência toon é ligada por uma variável de ambiente, de modo que o mesmo script ainda pode produzir a versão realista anterior. Esse interruptor me salvou quando quis comparar as duas num telefone."]},
            {"h": "Guarde os conjuntos de sprites em versões", "p": [
                "Os sprites do meu quebra-cabeça de canos passaram por quatro versões de script. O primeiro conjunto era jogável, mas os jogadores descreveram as cores e os personagens como sem vida, então a segunda versão usou cores mais ricas. A terceira acrescentou uma peça de nuvem de chuva e a quarta trouxe ladrilhos hexagonais com bases de argila e peças de cano curvas. Cada versão é um script separado, então ainda consigo renderizar o conjunto antigo para comparar.",
                "Scripts com versões também tornam seguro experimentar. A etapa de pós-processamento roda sobre tudo e uma folha de prévia é gerada a cada vez, de modo que uma ideia ruim custa alguns minutos e mais nada."]},
            {"h": "Lista de verificação para renderização com scripts", "ul": [
                "Comece cada script das configurações de fábrica com uma cena vazia.",
                "Defina a transformação de vista como Standard quando as cores precisarem coincidir com as que você escolheu.",
                "Anote a ordem dos modificadores e mova o booleano para o seu lugar de forma explícita.",
                "Oculte os objetos auxiliares tanto na vista quanto na renderização.",
                "Coloque um interruptor de aparência, como toon ou realista, atrás de uma variável de ambiente.",
                "Guarde cada versão de um conjunto de sprites como um script próprio e gere uma folha de prévia."]},
        ],
        "faq": [
            ["Por que as renderizações dos meus scripts do Blender parecem pálidas?", "A transformação de vista padrão das versões recentes comprime a cor. Defina a transformação de vista da cena como Standard para cores chapadas e fiéis."],
            ["Por que meu modificador booleano dá a forma errada?", "Os modificadores rodam na ordem da pilha. Mova o booleano para a posição de que precisa e torne seu dono o objeto ativo."],
            ["Como consigo uma aparência toon no Blender?", "Passe o sombreador por Shader to RGB, converta em brilho, mapeie com uma rampa de cor constante para poucos tons e use o resultado como cor de emissão."],
            ["Posso rodar o Blender sem abri-lo?", "Sim. Rode em modo de segundo plano com um script Python, e ele monta e renderiza a cena sozinho."],
            ["Por que guardar versões antigas dos scripts de sprites?", "Elas permitem renderizar de novo um conjunto anterior para compará-lo com um novo e tornam seguro experimentar."],
        ],
    },
}
