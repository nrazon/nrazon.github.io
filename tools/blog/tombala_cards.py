# Blog: Tombala kartları nasıl üretilir (geliştirici notu, Tombalings kodundan doğrulandı)
POST = {"tags": ["generation", "game-design"],
    "id": "tombala_cards", "app": "tombalings", "date": "2026-11-12",
    "en": {
        "slug": "how-a-tombala-card-is-generated-six-cards-ninety-numbers",
        "title": "How a Tombala Card Is Generated: Six Cards, Ninety Numbers",
        "desc": "Dev notes: how Tombalings builds a Tombala card set where six cards cover 1 to 90 exactly once, and how the rivals are timed to feel human.",
        "intro": "A Tombala card looks simple, but a fair set of cards has strict rules. While building Tombalings I wrote a generator that makes six cards using every number from 1 to 90 exactly once. Here is how it works, and how the rival players are timed so a round feels alive.",
        "sections": [
            {"h": "The rules a card must follow", "p": ["A Tombala card has 3 rows and 9 columns with 15 numbers. Each row holds exactly 5 numbers. Each column holds only numbers from its own range: 1 to 9 in the first column, 10 to 19 in the second, and so on, with 80 to 90 in the last. And every column holds between one and three numbers.",
                                                      "Those rules alone are easy. The hard part is a set of six cards: together they must contain every number from 1 to 90 once, no repeats and no gaps."]},
            {"h": "Why the numbers add up", "p": ["Look at the columns. The first column has 9 possible numbers, the middle columns have 10 each and the last has 11. Across six cards, every column must be used by every card at least once, so each card starts with one number per column. That already uses 9 numbers of its 15.",
                                                  "What is left over are the extra numbers: 3 in the first column, 4 in each of the seven middle columns and 5 in the last. Each card needs exactly 6 extras to reach its 15. The totals match, so a solution exists, but the extras still have to be shared out so that no card gets more than three numbers in one column."]},
            {"h": "Step one: how many numbers per column", "p": ["The generator first decides, for every card and every column, how many numbers it holds: one, two or three. It deals the extras column by column, favouring the cards that still need the most, with a little randomness. If it ever gets stuck, it throws the attempt away and starts again. Retrying is cheap, and it keeps the code short and the result unbiased."]},
            {"h": "Step two: where the numbers sit", "p": ["Next it chooses which cells in the card are filled. Each row must end with 5 numbers, and each column must have the right count. The generator places the busiest columns first, putting each number into the rows that are emptiest so far. When the rows all reach 5, the card layout is valid. If not, it tries a different arrangement."]},
            {"h": "Step three: filling in the numbers", "p": ["Finally, for each column the numbers of that range are shuffled and dealt out to the six cards by the counts chosen in step one. Inside a card the numbers of a column are sorted from small to large, top to bottom, the way printed cards look. The seed of the random generator decides everything, so the same seed always produces the same set. That is useful for testing."]},
            {"h": "Making the rivals feel human", "p": ["The rivals mark every drawn number instantly, but they do not call instantly. When a rival qualifies for a prize, the game waits a reaction time first. Each rival gets its own base reaction between about 0.7 and 2.5 seconds, scaled by the difficulty you choose (faster for sharp rivals, slower for relaxed ones) plus a small random extra. A rival also holds one card, or two about a third of the time.",
                                                     "The auto-call option for the player waits a short, human-like delay too, between 0.6 and 0.9 seconds. Without it, the player would win every tie, which would feel unfair and boring."]},
            {"h": "Testing it", "p": ["Because the game advances with a fixed time step and a seed, a whole round can be replayed in a unit test in milliseconds. The tests check that every strip has exactly 90 distinct numbers, that every card has 15 numbers with 5 per row and that column ranges are respected, over many seeds. It is a good reminder that small rules deserve automatic checks."]},
        ],
        "faq": [
            ["How many numbers are on a Tombala card?", "Fifteen: five in each of the three rows, spread across nine columns."],
            ["What is a strip of six cards?", "Six cards that together contain every number from 1 to 90 exactly once."],
            ["Do the rivals react instantly?", "No. They mark instantly but wait a short reaction time before calling, which depends on the difficulty you choose."],
            ["Is the draw order random?", "Yes. The numbers 1 to 90 are shuffled and drawn once each."],
        ],
    },
    "tr": {
        "slug": "tombala-karti-nasil-uretilir-alti-kart-doksan-sayi",
        "title": "Tombala Kartı Nasıl Üretilir? Altı Kart, Doksan Sayı",
        "desc": "Geliştirici notu: Tombalings, 1'den 90'a her sayıyı tam birer kez kapsayan altılı kart takımını nasıl üretiyor ve rakipler nasıl insan gibi tepki veriyor.",
        "intro": "Tombala kartı basit görünür ama adil bir kart takımının sıkı kuralları vardır. Tombalings'i yaparken 1'den 90'a her sayıyı tam birer kez kullanan altı kart üreten bir üretici yazdım. İşte nasıl çalıştığı ve rakiplerin tur canlı hissettirsin diye nasıl zamanlandığı.",
        "sections": [
            {"h": "Bir kartın uyması gereken kurallar", "p": ["Tombala kartı 3 satır ve 9 sütundan oluşur, 15 sayı taşır. Her satırda tam 5 sayı vardır. Her sütun yalnızca kendi aralığındaki sayıları alır: ilk sütun 1-9, ikinci sütun 10-19 gibi gider, son sütun 80-90. Ve her sütunda bir ile üç arasında sayı bulunur.",
                                                          "Bu kurallar tek başına kolaydır. Zor olan altı kartlık takımdır: birlikte 1'den 90'a her sayıyı bir kez içermeleri gerekir; tekrar da boşluk da olmaz."]},
            {"h": "Sayılar neden tutuyor", "p": ["Sütunlara bak. İlk sütunda 9 olası sayı, ortadaki sütunların her birinde 10, sonuncuda 11 sayı var. Altı kartta her kart her sütunu en az bir kez kullanır, yani her kart sütun başına bir sayıyla başlar. Bu, 15 sayısının 9'unu zaten harcar.",
                                                      "Geriye ekstra sayılar kalır: ilk sütunda 3, ortadaki yedi sütunun her birinde 4, sonuncuda 5. Her kartın 15'e ulaşması için tam 6 ekstraya ihtiyacı var. Toplamlar tutuyor, yani çözüm var; ama ekstraların, hiçbir karta bir sütunda üçten fazla sayı düşmeyecek biçimde paylaştırılması gerekir."]},
            {"h": "Birinci adım: sütun başına kaç sayı", "p": ["Üretici önce her kart ve her sütun için kaç sayı taşıyacağına karar verir: bir, iki ya da üç. Ekstraları sütun sütun dağıtır, en çok ihtiyacı olan kartları biraz rastgelelikle öne alır. Takılırsa denemeyi atar ve baştan başlar. Yeniden denemek ucuzdur; kodu kısa tutar ve sonucu yansız bırakır."]},
            {"h": "İkinci adım: sayılar nereye oturuyor", "p": ["Sonra kartta hangi hücrelerin dolu olacağını seçer. Her satır 5 sayıyla bitmeli, her sütunun sayısı doğru olmalı. Üretici en dolu sütunları önce yerleştirir; her sayıyı o ana kadar en boş kalan satırlara koyar. Bütün satırlar 5'e ulaşınca kart düzeni geçerlidir. Ulaşmazsa başka bir yerleşim dener."]},
            {"h": "Üçüncü adım: sayıları doldurmak", "p": ["Son olarak her sütunun aralığındaki sayılar karıştırılır ve birinci adımda seçilen adetlere göre altı karta dağıtılır. Bir kartın içinde bir sütunun sayıları, basılı kartlarda olduğu gibi yukarıdan aşağıya küçükten büyüğe dizilir. Rastgele sayı üretecinin tohumu her şeyi belirler; aynı tohum hep aynı takımı üretir. Bu test için çok işe yarar."]},
            {"h": "Rakipleri insan gibi hissettirmek", "p": ["Rakipler çekilen her sayıyı anında işaretler ama anında söylemez. Bir rakip bir ödüle hak kazanınca oyun önce bir tepki süresi bekler. Her rakibin kendine ait yaklaşık 0,7 ile 2,5 saniye arası bir temel tepkisi vardır; seçtiğin zorluğa göre ölçeklenir (keskin rakipler daha hızlı, rahat rakipler daha yavaş) ve küçük bir rastgele eklenti gelir. Bir rakip tek kart tutar, üçte bir olasılıkla iki kart.",
                                                      "Oyuncu için otomatik söyleme seçeneği de 0,6 ile 0,9 saniye arası kısa, insana benzer bir gecikme bekler. Bu olmasa oyuncu her eşitliği kazanırdı; bu da haksız ve sıkıcı hissettirirdi."]},
            {"h": "Test etmek", "p": ["Oyun sabit zaman adımı ve tohumla ilerlediği için bütün bir tur birim testte milisaniyeler içinde yeniden oynatılabilir. Testler, çok sayıda tohumda her takımın tam 90 farklı sayı içerdiğini, her kartın satır başına 5 olmak üzere 15 sayı taşıdığını ve sütun aralıklarına uyulduğunu denetler. Küçük kuralların da otomatik denetimi hak ettiğini hatırlatır."]},
        ],
        "faq": [
            ["Tombala kartında kaç sayı var?", "On beş: üç satırın her birinde beş sayı, dokuz sütuna yayılmış."],
            ["Altılı kart takımı nedir?", "Birlikte 1'den 90'a her sayıyı tam birer kez içeren altı kart."],
            ["Rakipler anında tepki verir mi?", "Hayır. Anında işaretler ama söylemeden önce, seçtiğin zorluğa bağlı kısa bir tepki süresi bekler."],
            ["Çekiliş sırası rastgele mi?", "Evet. 1'den 90'a sayılar karıştırılır ve her biri bir kez çekilir."],
        ],
    },
    "es": {
        "slug": "como-se-genera-un-carton-de-tombola-seis-cartones-noventa-numeros",
        "title": "Cómo se genera un cartón de Tómbola: seis cartones, noventa números",
        "desc": "Notas de desarrollo: cómo Tombalings crea series de seis cartones que cubren del 1 al 90 exactamente una vez, y cómo se temporiza a los rivales para que parezcan humanos.",
        "intro": "Un cartón de Tómbola parece sencillo, pero una serie justa de cartones tiene reglas estrictas. Al hacer Tombalings escribí un generador que crea seis cartones usando cada número del 1 al 90 exactamente una vez. Así funciona, y así se temporiza a los rivales para que una ronda parezca viva.",
        "sections": [
            {"h": "Las reglas que debe cumplir un cartón", "p": ["Un cartón de Tómbola tiene 3 filas y 9 columnas con 15 números. Cada fila tiene exactamente 5 números. Cada columna solo admite números de su propio rango: del 1 al 9 en la primera, del 10 al 19 en la segunda, y así hasta el 80 al 90 en la última. Y cada columna tiene entre uno y tres números.",
                                                              "Esas reglas solas son fáciles. Lo difícil es una serie de seis cartones: juntos deben contener cada número del 1 al 90 una vez, sin repeticiones y sin huecos."]},
            {"h": "Por qué las cuentas salen", "p": ["Mira las columnas. La primera tiene 9 números posibles, las centrales 10 cada una y la última 11. En seis cartones, cada cartón usa cada columna al menos una vez, así que cada cartón empieza con un número por columna. Eso ya gasta 9 de sus 15 números.",
                                                  "Lo que queda son números extra: 3 en la primera columna, 4 en cada una de las siete centrales y 5 en la última. Cada cartón necesita exactamente 6 extras para llegar a 15. Los totales cuadran, así que existe solución, pero hay que repartir los extras de modo que ningún cartón tenga más de tres números en una columna."]},
            {"h": "Primer paso: cuántos números por columna", "p": ["El generador decide primero, para cada cartón y cada columna, cuántos números lleva: uno, dos o tres. Reparte los extras columna a columna, favoreciendo a los cartones que más los necesitan, con un poco de azar. Si se atasca, descarta el intento y empieza de nuevo. Reintentar es barato, mantiene el código corto y el resultado sin sesgo."]},
            {"h": "Segundo paso: dónde se colocan", "p": ["Después elige qué casillas del cartón se rellenan. Cada fila debe acabar con 5 números y cada columna con la cantidad correcta. El generador coloca primero las columnas más cargadas, poniendo cada número en las filas que van más vacías. Cuando todas las filas llegan a 5, la disposición es válida. Si no, prueba otra."]},
            {"h": "Tercer paso: rellenar con los números", "p": ["Por último, los números del rango de cada columna se barajan y se reparten entre los seis cartones según las cantidades del primer paso. Dentro de un cartón, los números de una columna se ordenan de menor a mayor, de arriba abajo, como en los cartones impresos. La semilla del generador aleatorio decide todo: la misma semilla produce siempre la misma serie. Eso es muy útil para las pruebas."]},
            {"h": "Que los rivales parezcan humanos", "p": ["Los rivales marcan cada número al instante, pero no cantan al instante. Cuando un rival tiene derecho a un premio, el juego espera primero un tiempo de reacción. Cada rival tiene su propia reacción base de entre 0,7 y 2,5 segundos, escalada según la dificultad que elijas (más rápida con rivales espabilados, más lenta con relajados) más un pequeño extra aleatorio. Un rival lleva un cartón o, aproximadamente una de cada tres veces, dos.",
                                                  "El canto automático del jugador también espera un breve retraso humano, de entre 0,6 y 0,9 segundos. Sin él, el jugador ganaría todos los empates, y eso resultaría injusto y aburrido."]},
            {"h": "Probarlo", "p": ["Como el juego avanza con un paso de tiempo fijo y una semilla, una ronda entera se puede reproducir en una prueba unitaria en milisegundos. Las pruebas comprueban, con muchas semillas, que cada serie tiene exactamente 90 números distintos, que cada cartón tiene 15 números con 5 por fila y que se respetan los rangos de las columnas. Es un buen recordatorio de que hasta las reglas pequeñas merecen comprobaciones automáticas."]},
        ],
        "faq": [
            ["¿Cuántos números tiene un cartón de Tómbola?", "Quince: cinco en cada una de las tres filas, repartidos en nueve columnas."],
            ["¿Qué es una serie de seis cartones?", "Seis cartones que juntos contienen cada número del 1 al 90 exactamente una vez."],
            ["¿Los rivales reaccionan al instante?", "No. Marcan al instante, pero esperan un breve tiempo de reacción antes de cantar, que depende de la dificultad elegida."],
            ["¿El orden del sorteo es aleatorio?", "Sí. Los números del 1 al 90 se barajan y sale cada uno una vez."],
        ],
    },
    "pt": {
        "slug": "como-uma-cartela-de-tombala-e-gerada-seis-cartelas-noventa-numeros",
        "title": "Como uma cartela de Tombala é gerada: seis cartelas, noventa números",
        "desc": "Notas de desenvolvimento: como o Tombalings cria conjuntos de seis cartelas que cobrem de 1 a 90 exatamente uma vez e como os rivais são cronometrados para parecerem humanos.",
        "intro": "Uma cartela de Tombala parece simples, mas um conjunto justo de cartelas tem regras rígidas. Ao fazer o Tombalings, escrevi um gerador que cria seis cartelas usando cada número de 1 a 90 exatamente uma vez. Veja como ele funciona e como os rivais são cronometrados para a rodada parecer viva.",
        "sections": [
            {"h": "As regras que uma cartela deve seguir", "p": ["Uma cartela de Tombala tem 3 linhas e 9 colunas com 15 números. Cada linha tem exatamente 5 números. Cada coluna aceita apenas números da sua própria faixa: de 1 a 9 na primeira, de 10 a 19 na segunda, e assim por diante, com 80 a 90 na última. E cada coluna tem de um a três números.",
                                                              "Essas regras sozinhas são fáceis. O difícil é um conjunto de seis cartelas: juntas, elas precisam conter cada número de 1 a 90 uma vez, sem repetições e sem buracos."]},
            {"h": "Por que as contas fecham", "p": ["Olhe as colunas. A primeira tem 9 números possíveis, as do meio têm 10 cada uma e a última tem 11. Em seis cartelas, cada cartela usa cada coluna pelo menos uma vez, então cada cartela começa com um número por coluna. Isso já gasta 9 dos seus 15 números.",
                                                  "O que sobra são números extras: 3 na primeira coluna, 4 em cada uma das sete do meio e 5 na última. Cada cartela precisa de exatamente 6 extras para chegar a 15. Os totais batem, então existe solução, mas os extras precisam ser repartidos de modo que nenhuma cartela tenha mais de três números em uma coluna."]},
            {"h": "Primeiro passo: quantos números por coluna", "p": ["O gerador decide primeiro, para cada cartela e cada coluna, quantos números ela leva: um, dois ou três. Ele reparte os extras coluna a coluna, favorecendo as cartelas que mais precisam, com um pouco de aleatoriedade. Se travar, descarta a tentativa e começa de novo. Tentar de novo é barato, mantém o código curto e o resultado sem viés."]},
            {"h": "Segundo passo: onde os números ficam", "p": ["Depois ele escolhe quais casas da cartela são preenchidas. Cada linha deve terminar com 5 números e cada coluna com a quantidade certa. O gerador coloca primeiro as colunas mais cheias, pondo cada número nas linhas que estão mais vazias até então. Quando todas as linhas chegam a 5, o desenho da cartela é válido. Se não, ele tenta outro arranjo."]},
            {"h": "Terceiro passo: preencher os números", "p": ["Por fim, os números da faixa de cada coluna são embaralhados e distribuídos entre as seis cartelas conforme as quantidades do primeiro passo. Dentro de uma cartela, os números de uma coluna ficam em ordem crescente, de cima para baixo, como nas cartelas impressas. A semente do gerador aleatório decide tudo: a mesma semente produz sempre o mesmo conjunto. Isso é muito útil para testes."]},
            {"h": "Fazer os rivais parecerem humanos", "p": ["Os rivais marcam cada número na hora, mas não cantam na hora. Quando um rival tem direito a um prêmio, o jogo espera primeiro um tempo de reação. Cada rival tem sua própria reação básica, entre cerca de 0,7 e 2,5 segundos, ajustada pela dificuldade que você escolhe (mais rápida com rivais espertos, mais lenta com os tranquilos) mais um pequeno extra aleatório. Um rival leva uma cartela ou, mais ou menos uma vez em três, duas.",
                                                      "O canto automático do jogador também espera um curto atraso humano, entre 0,6 e 0,9 segundo. Sem ele, o jogador ganharia todos os empates, o que pareceria injusto e chato."]},
            {"h": "Testar", "p": ["Como o jogo avança com um passo de tempo fixo e uma semente, uma rodada inteira pode ser reproduzida em um teste unitário em milissegundos. Os testes verificam, com muitas sementes, que cada conjunto tem exatamente 90 números distintos, que cada cartela tem 15 números com 5 por linha e que as faixas das colunas são respeitadas. É um bom lembrete de que até regras pequenas merecem verificações automáticas."]},
        ],
        "faq": [
            ["Quantos números tem uma cartela de Tombala?", "Quinze: cinco em cada uma das três linhas, espalhados por nove colunas."],
            ["O que é um conjunto de seis cartelas?", "Seis cartelas que juntas contêm cada número de 1 a 90 exatamente uma vez."],
            ["Os rivais reagem na hora?", "Não. Eles marcam na hora, mas esperam um curto tempo de reação antes de cantar, que depende da dificuldade escolhida."],
            ["A ordem do sorteio é aleatória?", "Sim. Os números de 1 a 90 são embaralhados e cada um sai uma vez."],
        ],
    },
}

_TO = {
    "en": dict(tldr="A strip of six cards must use every number from 1 to 90 once. The generator first decides how many numbers each card takes per column, then places them so every row has five, then fills them in from shuffled ranges.",
               fig=dict(img="card.{lang}.webp", alt="A sample tombala card: three rows of five numbers each, columns limited to their ranges from 1-9 to 80-90", cap="One card from the web tool, which follows the same rules."),
               fig2=dict(img="extras.{lang}.webp", alt="Nine columns: each gives six base numbers and then 3, 4 or 5 extras, 36 extras in total for six cards", cap="Why the strip always adds up."),
               head=["Difficulty", "Rival reaction is multiplied by"], rows=[["Easy", "1.7 (slower)"], ["Normal", "1.0"], ["Hard", "0.6 (faster)"]], cap="The base reaction is 0.7 to 2.5 seconds per rival, plus a small random extra of up to 0.5 seconds."),
    "tr": dict(tldr="Altılı kart seti 1'den 90'a her sayıyı bir kez kullanmalıdır. Üreteç önce her kartın sütun başına kaç sayı alacağını belirler, sonra her satırda beş olacak biçimde yerleştirir, en son karıştırılmış aralıklardan doldurur.",
               fig=dict(img="card.{lang}.webp", alt="Örnek tombala kartı: her satırda beş sayı, sütunlar 1-9'dan 80-90'a aralıklarıyla sınırlı", cap="Aynı kurallarla çalışan web aracından bir kart."),
               fig2=dict(img="extras.{lang}.webp", alt="Dokuz sütun: her biri altı temel sayı ve 3, 4 ya da 5 fazla verir, altı kart için toplam 36 fazla", cap="Set neden hep tutar."),
               head=["Zorluk", "Rakibin tepki süresi çarpanı"], rows=[["Kolay", "1,7 (daha yavaş)"], ["Normal", "1,0"], ["Zor", "0,6 (daha hızlı)"]], cap="Temel tepki rakip başına 0,7 ile 2,5 saniye, üstüne 0,5 saniyeye kadar küçük bir rastgele ek."),
    "es": dict(tldr="Una tira de seis cartones debe usar cada número del 1 al 90 una sola vez. El generador decide primero cuántos números toma cada cartón por columna, luego los coloca para que cada fila tenga cinco y al final los rellena con rangos barajados.",
               fig=dict(img="card.{lang}.webp", alt="Cartón de ejemplo: tres filas de cinco números, columnas limitadas a sus rangos de 1-9 a 80-90", cap="Un cartón de la herramienta web, que sigue las mismas reglas."),
               fig2=dict(img="extras.{lang}.webp", alt="Nueve columnas: cada una da seis números base y 3, 4 o 5 extra, 36 extras en total para seis cartones", cap="Por qué la tira siempre cuadra."),
               head=["Dificultad", "La reacción del rival se multiplica por"], rows=[["Fácil", "1,7 (más lento)"], ["Normal", "1,0"], ["Difícil", "0,6 (más rápido)"]], cap="La reacción base va de 0,7 a 2,5 segundos por rival, más un pequeño azar de hasta 0,5 segundos."),
    "pt": dict(tldr="Uma série de seis cartelas precisa usar cada número de 1 a 90 uma única vez. O gerador decide primeiro quantos números cada cartela pega por coluna, depois os posiciona para cada linha ter cinco e por fim preenche com faixas embaralhadas.",
               fig=dict(img="card.{lang}.webp", alt="Cartela de exemplo: três linhas com cinco números, colunas limitadas às faixas de 1-9 a 80-90", cap="Uma cartela da ferramenta web, que segue as mesmas regras."),
               fig2=dict(img="extras.{lang}.webp", alt="Nove colunas: cada uma dá seis números base e 3, 4 ou 5 extras, 36 extras no total para seis cartelas", cap="Por que a série sempre fecha."),
               head=["Dificuldade", "A reação do rival é multiplicada por"], rows=[["Fácil", "1,7 (mais lento)"], ["Normal", "1,0"], ["Difícil", "0,6 (mais rápido)"]], cap="A reação base vai de 0,7 a 2,5 segundos por rival, mais um pequeno acaso de até 0,5 segundo."),
}
for _l, _d in _TO.items():
    _c = POST[_l]
    _c["tldr"] = _d["tldr"]
    _s = _c["sections"]
    _s[0]["fig"] = _d["fig"]
    _s[1]["fig2"] = _d["fig2"]
    _s[5]["table"] = dict(head=_d["head"], rows=_d["rows"], cap=_d["cap"], rowhead=True)
POST["updated"] = "2026-12-22"
