# Rehber: Plonklings (tugla kirma), "nasil oynanir". Dayanak: Plonklings/shared sim/Sim.kt (top sayisi, kombo, kapsuller,
# yildiz kurali, tugla turleri), sim/Level.kt, ui/Play.kt (hassasiyet), i18n/Dict.kt (oyun ici ipuclari), market_assets/listing.md.
GUIDE = {'id': 'plonklings-how-to-play',
 'app': 'plonklings',
 'date': '2026-12-06',
 'en': {'slug': 'how-to-play-plonklings-brick-breaker',
        'title': 'How to Play Plonklings: Combos, Power-Ups and Stars',
        'desc': 'Learn how to play Plonklings: drag the paddle, launch the ball, build combos up to x5, catch power-up capsules and earn three stars on every wall.',
        'intro': 'Plonklings is a brick breaker with 140 walls in 7 worlds, and behind every wall hides a painted picture. The rules are easy to learn, but a few small habits turn a clumsy run into '
                 'a three-star one. This guide covers the controls, the bricks, combos, power-ups, the star rule and the special parts of later worlds.',
        'sections': [{'h': 'The controls: drag to move, tap to launch',
                      'p': ['You move the paddle by dragging a finger. The paddle follows how far your finger moves, so you do not have to put your finger under the paddle and block the view. When '
                            'you lift your finger, the paddle simply stays where it is. At the start of a ball, it rests on the paddle: slide to aim and tap to launch it.',
                            'Where the ball touches the paddle decides where it goes next. A hit in the middle sends it nearly straight up, and a hit near an edge sends it off at a sharper angle. '
                            'Learning this is the biggest step in the game, because it lets you aim at the bricks you want instead of waiting for luck.',
                            'If the paddle feels too slow or too fast, open Settings and choose Low, Medium or High sensitivity. Sound and vibration have their own switches there too. Every wall '
                            'gives you three balls, and when the third one is lost the wall ends and you can retry it.']},
                     {'h': 'The bricks and what they do',
                      'p': ['The bricks are little jellies with faces: their eyes follow the ball and they squirm when they are hit. Most bricks break in one, two or three hits, and the harder ones '
                            'are worth more points. Gold bricks are worth the most and matter for the stars, which you will see below.',
                            'Some bricks do something extra when they break. A bomb brick breaks the bricks around it, and if one of those is also a bomb, the blast chains on. A few bricks never '
                            'break at all: steel bricks only bounce the ball away, so plan around them. Spring bricks do not break either, but they give the ball a short burst of speed when it '
                            'touches them.',
                            'Each brick has its own value: one-hit bricks give 50 points, two-hit bricks 100 and three-hit bricks 150, while a gold brick gives 300 and a bomb brick 100. These points '
                            'are multiplied by your combo, so the same brick can be worth very different amounts depending on where in a chain it breaks.']},
                     {'h': 'Combos: do not touch the paddle',
                      'p': ['Every brick you break in a row without letting the ball touch the paddle adds one to your combo. The score of each brick is multiplied by the combo, up to x5. The moment '
                            'the ball touches the paddle, the combo starts again from zero, and losing a ball also resets it.',
                            'When the combo reaches x5, a MAX COMBO lights a fireball for a few seconds: the ball burns through bricks instead of bouncing off them. This is the best moment to clear '
                            'a thick wall, so a good run is often a long chain of bricks high up in the wall, where the ball can bounce between them without coming back down.']},
                     {'h': 'Power-up capsules',
                      'p': ['Some bricks drop a capsule when they break. Slide the paddle under it to catch it. Six kinds exist: wide paddle, multiball, slow-mo, sticky paddle, fireball and splash. '
                            'Catching any of them also gives you a few bonus points.',
                            'Wide paddle makes the paddle longer for about twelve seconds. Slow-mo calms the ball for about ten. Fireball lets the ball burn through bricks for about six seconds. '
                            'Splash makes your next five brick hits also damage the bricks around them. Sticky paddle makes the ball stick to the paddle on the next three catches, so you can aim and '
                            'tap again. Multiball splits every moving ball into two, up to eight balls in total.',
                            'Losing a ball cancels every active power-up, so a ball in danger is a good reason to catch it safely rather than chase a capsule.']},
                     {'h': 'The star rule',
                      'p': ['Every wall can give up to three stars. You get the first star for clearing the wall. The second star needs you to lose at most one ball. For the third star, break every '
                            'gold brick if the wall has any, and if it has none, do not lose a single ball.',
                            'You do not need to memorize this: the pause card shows the three conditions for the wall you are on. Your best result is saved, and the result card tells you when you '
                            'set a new record. A wall can be replayed as often as you like, so a missed star is only a short retry away.']},
                     {'h': 'Habits that earn stars',
                      'p': ['Look at the wall for a moment before you launch. Find the gold bricks, the bombs and the steel bricks first. A bomb in the middle of a cluster is worth saving for the '
                            'moment the ball is already close, and a gold brick tucked behind a steel brick needs an angle, so think about where on the paddle the ball should land.',
                            'Try to send the ball to the sides and over the top of the wall. A ball that gets behind the upper rows often bounces between bricks by itself and builds a long combo '
                            'without any help from you. The edges of the paddle are the tool for that: a hit near the edge sends the ball up the side instead of straight back at the middle.',
                            'Catch capsules only when it is safe. A wide paddle is never worth a lost ball, because losing a ball cancels every power-up. The sticky paddle is especially good for '
                            'gold bricks, since it lets you wait, aim and tap when the angle is right. Splash is best saved for a dense cluster, where five hits can clear a lot of bricks.']},
                     {'h': 'Gadgets, bosses and the Daily Wall',
                      'p': ['From the later worlds, the walls bring playful gadgets. Sliding bars move across the field and the ball bounces off them. Bubble portals send the ball out of the other '
                            'bubble. A little flag wiggles first and then a gust of wind pushes the ball. A magnet pulls the ball gently toward it, and ghost jellies are solid only when they are '
                            'lit. Each one is explained in a short hint on the pause card of the walls that use it.',
                            'At the end of every world waits a boss jelly. Hit the big jelly again and again until its bar is empty, and the wall is yours. The seven worlds are Village Market, '
                            'Harbor, Coral Garden, Snow Village, Desert Caravan, Night City and the Great Castle.',
                            'There is also a Daily Wall. It is the same wall for everyone on the same day, it does not give stars, and its score goes to its own leaderboard. You can sign in with '
                            'Google Play Games for the leaderboards, the achievements and a cloud save that follows you to a new phone. Plonklings plays offline, with no timers and no energy to wait '
                            'for.']},
                     {'h': 'Progress, leaderboards and cloud save',
                      'p': ['Across the 140 walls you can collect up to 420 stars, and the total counts toward a leaderboard. There are three leaderboards: the best score on the Daily Wall, your '
                            'total stars and the number of walls you have cleared. There are also nine achievements to unlock along the way.',
                            'Signing in with Google Play Games is optional. If you do, your progress is saved in the cloud and follows you to a new phone. The Restore purchase button in Settings '
                            'brings back the ad-free purchase on a new device. If you ever want a clean start, Reset progress in Settings erases all stars and scores, also in your cloud save, so use '
                            'it carefully.',
                            'The game is available in English, Turkish, Spanish and Portuguese, and you can change the language in Settings at any time.']}],
        'faq': [['How many balls do I get?', 'Three balls on every wall. When the third one is lost, the wall ends and you can retry it.'],
                ['How do I earn three stars?', 'Clear the wall, lose at most one ball, and break every gold brick. On a wall without gold bricks, the third star is for losing no ball at all.'],
                ['Does the combo reset?', 'Yes. Touching the paddle or losing a ball sets it back to zero, so break as many bricks as you can between paddle touches.'],
                ['Can I use Plonklings without internet?', 'Yes. The walls, the Daily Wall and your progress work offline. Leaderboards and cloud save need Google Play Games and a connection.'],
                ['Can I remove the ads?', 'Plonklings is free with occasional ads between walls. A one-time purchase, the Remove ads button in the menu, removes them.']]},
 'tr': {'slug': 'plonklings-nasil-oynanir-tugla-kirma',
        'title': 'Plonklings Nasıl Oynanır: Kombo, Kapsül ve Yıldızlar',
        'desc': "Plonklings nasıl oynanır: raketi sürükle, topu fırlat, x5'e kadar kombo yap, güç kapsüllerini yakala ve her duvarda üç yıldız topla.",
        'intro': 'Plonklings, 7 dünyada 140 duvarı olan bir tuğla kırma oyunu ve her duvarın arkasında boyalı bir resim saklı. Kuralları öğrenmek kolay, ama birkaç küçük alışkanlık acemi bir '
                 'denemeyi üç yıldızlı bir denemeye çeviriyor. Bu rehber kontrolleri, tuğlaları, komboyu, güç kapsüllerini, yıldız kuralını ve sonraki dünyaların özel parçalarını anlatıyor.',
        'sections': [{'h': 'Kontroller: sürükle ve dokun',
                      'p': ['Raketi parmağını sürükleyerek hareket ettirirsin. Raket, parmağının ne kadar kaydığını izler; yani parmağını raketin altına koyup görüntüyü kapatmak zorunda kalmazsın. '
                            'Parmağını kaldırınca raket olduğu yerde durur. Her topun başında top raketin üstünde bekler: kaydırarak nişan al, fırlatmak için dokun.',
                            'Topun raketin neresine değdiği, nereye gideceğini belirler. Ortaya gelen vuruş topu neredeyse dik yukarı yollar, kenara yakın vuruş daha yatık bir açıyla fırlatır. '
                            'Oyunun en büyük adımı bunu öğrenmek, çünkü şansı beklemek yerine istediğin tuğlaları hedefleyebilirsin.',
                            "Raket sana fazla yavaş ya da hızlı gelirse Ayarlar'dan Düşük, Orta ya da Yüksek hassasiyeti seç. Ses ve titreşimin de orada kendi düğmeleri var. Her duvarda üç top "
                            'hakkın var; üçüncü top kaybolunca duvar biter ve yeniden deneyebilirsin.']},
                     {'h': 'Tuğlalar ve yaptıkları',
                      'p': ['Tuğlalar yüzlü küçük jöleler: gözleri topu izliyor ve vurulunca kıpırdanıyorlar. Çoğu tuğla bir, iki ya da üç vuruşta kırılır; sert olanlar daha çok puan verir. Altın '
                            'tuğlalar en çok puanı verir ve yıldızlar için önemlidir, aşağıda göreceksin.',
                            'Bazı tuğlalar kırılınca ekstra bir şey yapar. Bomba tuğla çevresindeki tuğlaları kırar; onlardan biri de bombaysa patlama zincirleme devam eder. Bazı tuğlalar hiç '
                            'kırılmaz: çelik tuğlalar topu yalnızca geri sektirir, onlara göre plan yapmak gerekir. Yay tuğlalar da kırılmaz ama değen topa kısa bir hız verir.',
                            'Her tuğlanın puanı farklıdır: tek vuruşluk tuğlalar 50, iki vuruşluk olanlar 100, üç vuruşluk olanlar 150 puan verir; altın tuğla 300, bomba tuğla ise 100 puan '
                            'değerindedir. Bu puanlar komboyla çarpıldığı için aynı tuğla, zincirin neresinde kırıldığına göre çok farklı değer kazanır.']},
                     {'h': 'Kombo: rakete değme',
                      'p': ["Top rakete değmeden art arda kırdığın her tuğla komboya bir ekler. Her tuğlanın puanı kombo ile çarpılır, en çok x5'e kadar. Top rakete değdiği anda kombo sıfırdan "
                            'başlar; top kaybetmek de komboyu sıfırlar.',
                            "Kombo x5'e ulaşınca MAX KOMBO bir ateş topunu birkaç saniyeliğine yakar: top tuğlalardan sekmek yerine içinden geçerek yakar. Kalın bir duvarı temizlemenin en iyi anı "
                            'budur. Bu yüzden iyi bir deneme çoğu zaman duvarın üst kısmında uzun bir tuğla zinciridir; top orada tuğlalar arasında geri inmeden sekip durur.']},
                     {'h': 'Güç kapsülleri',
                      'p': ['Bazı tuğlalar kırılınca kapsül düşürür. Yakalamak için raketi altına getir. Altı çeşit var: geniş raket, çoklu top, yavaş çekim, yapışkan raket, ateş topu ve sıçrama. '
                            'Hangisini yakalarsan yakala birkaç bonus puan da gelir.',
                            'Geniş raket, raketi yaklaşık on iki saniye uzatır. Yavaş çekim topu yaklaşık on saniye sakinleştirir. Ateş topu, topun yaklaşık altı saniye tuğlaların içinden geçmesini '
                            'sağlar. Sıçrama, sonraki beş tuğla vuruşunun çevredeki tuğlalara da zarar vermesini sağlar. Yapışkan raket, sonraki üç yakalamada topu raketine yapıştırır; böylece '
                            'yeniden nişan alıp dokunabilirsin. Çoklu top, hareket eden her topu ikiye böler, toplamda en çok sekiz top olur.',
                            'Top kaybetmek bütün aktif güçleri iptal eder. Yani tehlikedeki bir topu kapsülün peşinden koşmak yerine güvenle yakalamak daha akıllıca.']},
                     {'h': 'Yıldız kuralı',
                      'p': ['Her duvardan en çok üç yıldız alınır. İlk yıldız duvarı temizlemek için. İkinci yıldız için en çok bir top kaybetmiş olmalısın. Üçüncü yıldız için duvarda altın tuğla '
                            'varsa hepsini kır; yoksa tek top bile kaybetme.',
                            'Bunu ezberlemen gerekmiyor: duraklat kartı bulunduğun duvarın üç koşulunu gösteriyor. En iyi sonucun kaydedilir ve yeni rekor kırınca sonuç kartı söyler. Bir duvarı '
                            'istediğin kadar tekrar oynayabilirsin, yani kaçırdığın yıldız kısa bir denemelik uzaklıkta.']},
                     {'h': 'Yıldız kazandıran alışkanlıklar',
                      'p': ['Topu fırlatmadan önce duvara bir an bak. Önce altın tuğlaları, bombaları ve çelik tuğlaları bul. Bir kümenin ortasındaki bombayı, top zaten yakınken kullanmak için '
                            'saklamaya değer; çelik tuğlanın arkasına saklanmış bir altın tuğla ise açı ister, bu yüzden topun raketin neresine inmesi gerektiğini düşün.',
                            'Topu duvarın kenarlarına ve üstüne yollamaya çalış. Üst sıraların arkasına geçen top çoğu zaman tuğlalar arasında kendi kendine sekip senin hiçbir şey yapmadan uzun bir '
                            'kombo kurmanı sağlar. Raketin kenarları bunun için araçtır: kenara yakın bir vuruş topu ortaya geri yollamak yerine yan taraftan yukarı çıkarır.',
                            'Kapsülleri yalnızca güvenliyken yakala. Geniş raket hiçbir zaman bir top kaybetmeye değmez, çünkü top kaybetmek bütün güçleri iptal eder. Yapışkan raket altın tuğlalar '
                            'için özellikle iyidir; beklemene, nişan almana ve açı doğru olunca dokunmana izin verir. Sıçramayı yoğun bir kümeye saklamak en iyisi, çünkü beş vuruş orada çok sayıda '
                            'tuğlayı temizleyebilir.',
                            'Takıldığın bir duvarda duraklat kartına bak. Orada o duvarın yıldız koşulları ve varsa o duvarın parçalarının kısa açıklamaları yazar. Yıldızı kaçırmak bir hata değil, '
                            'sadece bir sonraki deneme için bilgi: duvarı istediğin kadar yeniden oynayabilirsin ve en iyi sonucun saklanır.']},
                     {'h': 'Parçalar, patronlar ve Günlük Duvar',
                      'p': ['Sonraki dünyalardan itibaren duvarlar eğlenceli parçalar getirir. Kayan çubuklar sahada gidip gelir ve top onlardan sekebilir. Balon geçitler topu diğer balondan '
                            'çıkarır. Küçük bir bayrak önce dalgalanır, sonra bir rüzgâr esip topu iter. Mıknatıs topu yavaşça kendine çeker, hayalet jöleler ise yalnızca ışıklandıklarında katıdır. '
                            'Her biri, onu kullanan duvarların duraklat kartında kısa bir ipucuyla anlatılır.',
                            'Her dünyanın sonunda bir patron jöle bekler. Koca jöleye çubuğu bitene kadar tekrar tekrar vur, duvar senin olur. Yedi dünya: Köy Pazarı, Liman, Mercan Bahçesi, Kar '
                            'Köyü, Çöl Kervanı, Gece Şehri ve Büyük Kale.',
                            'Bir de Günlük Duvar var. Aynı gün herkes için aynı duvardır, yıldız vermez ve skoru kendi liderlik tablosuna gider. Liderlik tabloları, başarımlar ve yeni telefona '
                            'taşınan bulut kaydı için Google Play Oyunlar ile giriş yapabilirsin. Plonklings internetsiz çalışır; bekleyeceğin sayaç ya da enerji yok.']},
                     {'h': 'İlerleme, liderlik tabloları ve bulut kaydı',
                      'p': ["140 duvar boyunca en çok 420 yıldız toplayabilirsin ve toplam bir liderlik tablosuna sayılır. Üç liderlik tablosu var: Günlük Duvar'daki en iyi skor, toplam yıldız sayın "
                            've temizlediğin duvar sayısı. Yol boyunca açabileceğin dokuz başarım da var.',
                            "Google Play Oyunlar ile giriş yapmak isteğe bağlı. Yaparsan ilerlemen bulutta saklanır ve yeni telefona seninle gelir. Ayarlar'daki Satın almayı geri yükle düğmesi, "
                            "reklamsız satın alımı yeni cihazda geri getirir. Temiz bir başlangıç istersen Ayarlar'daki İlerlemeyi sıfırla bütün yıldızları ve skorları, bulut kaydındakiler dahil "
                            'siler; dikkatli kullan.',
                            "Oyun İngilizce, Türkçe, İspanyolca ve Portekizce olarak sunuluyor ve dili Ayarlar'dan istediğin zaman değiştirebilirsin."]}],
        'faq': [['Kaç top hakkım var?', 'Her duvarda üç top. Üçüncü top kaybolunca duvar biter ve yeniden deneyebilirsin.'],
                ['Üç yıldızı nasıl alırım?', 'Duvarı temizle, en çok bir top kaybet ve bütün altın tuğlaları kır. Altın tuğlası olmayan duvarda üçüncü yıldız hiç top kaybetmemek için.'],
                ['Kombo sıfırlanır mı?', 'Evet. Rakete değmek ya da top kaybetmek sıfırlar; yani raket temasları arasında olabildiğince çok tuğla kır.'],
                ["Plonklings'i internetsiz oynayabilir miyim?",
                 'Evet. Duvarlar, Günlük Duvar ve ilerleme internetsiz çalışır. Liderlik tabloları ve bulut kaydı için Google Play Oyunlar ve bağlantı gerekir.'],
                ['Reklamları kaldırabilir miyim?',
                 'Plonklings ücretsizdir ve duvarlar arasında seyrek reklam gösterir. Menüdeki Reklamsız düğmesinden yapılan tek seferlik satın alma onları kaldırır.']]},
 'es': {'slug': 'como-jugar-a-plonklings-rompeladrillos',
        'title': 'Cómo jugar a Plonklings: combos, potenciadores y estrellas',
        'desc': 'Aprende a jugar a Plonklings: arrastra la pala, lanza la bola, encadena combos hasta x5, atrapa cápsulas de poder y gana tres estrellas en cada muro.',
        'intro': 'Plonklings es un rompeladrillos con 140 muros en 7 mundos, y detrás de cada muro se esconde una imagen pintada. Las reglas se aprenden rápido, pero unos pocos hábitos convierten '
                 'una partida torpe en una de tres estrellas. Esta guía explica los controles, los ladrillos, los combos, los potenciadores, la regla de las estrellas y las partes especiales de los '
                 'mundos más avanzados.',
        'sections': [{'h': 'Los controles: arrastra para mover, toca para lanzar',
                      'p': ['Mueves la pala arrastrando un dedo. La pala sigue cuánto se mueve tu dedo, así que no tienes que poner el dedo debajo de la pala y tapar la vista. Cuando levantas el '
                            'dedo, la pala se queda donde está. Al empezar cada bola, esta descansa sobre la pala: desliza para apuntar y toca para lanzarla.',
                            'El punto de la pala donde toca la bola decide hacia dónde sale. Un golpe en el centro la manda casi recta hacia arriba, y un golpe cerca del borde la lanza con un ángulo '
                            'más abierto. Aprender esto es el mayor paso del juego, porque te permite apuntar a los ladrillos que quieres en vez de esperar a la suerte.',
                            'Si la pala te parece demasiado lenta o demasiado rápida, abre Ajustes y elige sensibilidad Baja, Media o Alta. El sonido y la vibración también tienen allí sus propios '
                            'interruptores. Cada muro te da tres bolas, y cuando pierdes la tercera el muro termina y puedes reintentarlo.']},
                     {'h': 'Los ladrillos y lo que hacen',
                      'p': ['Los ladrillos son gelatinas con cara: sus ojos siguen a la bola y se retuercen cuando los golpeas. La mayoría se rompe con uno, dos o tres golpes, y los más duros dan '
                            'más puntos. Los ladrillos dorados dan más puntos y cuentan para las estrellas, como verás más abajo.',
                            'Algunos ladrillos hacen algo extra al romperse. Un ladrillo bomba rompe los que tiene alrededor, y si uno de ellos también es una bomba, la explosión sigue en cadena. '
                            'Unos pocos no se rompen nunca: los ladrillos de acero solo hacen rebotar la bola, así que hay que planificar con ellos. Los ladrillos de muelle tampoco se rompen, pero '
                            'dan a la bola un breve impulso de velocidad cuando la tocan.',
                            'Cada ladrillo tiene su propio valor: los de un golpe dan 50 puntos, los de dos golpes 100 y los de tres golpes 150, mientras que un ladrillo dorado da 300 y un ladrillo '
                            'bomba 100. Esos puntos se multiplican por tu combo, así que el mismo ladrillo puede valer cantidades muy distintas según el lugar de la cadena en que se rompa.']},
                     {'h': 'Combos: no toques la pala',
                      'p': ['Cada ladrillo que rompes seguido sin que la bola toque la pala suma uno a tu combo. La puntuación de cada ladrillo se multiplica por el combo, hasta x5. En cuanto la '
                            'bola toca la pala, el combo vuelve a cero, y perder una bola también lo reinicia.',
                            'Cuando el combo llega a x5, un COMBO MÁXIMO enciende una bola de fuego durante unos segundos: la bola atraviesa los ladrillos en lugar de rebotar. Es el mejor momento '
                            'para limpiar un muro grueso. Por eso una buena partida suele ser una larga cadena de ladrillos en la parte alta del muro, donde la bola rebota entre ellos sin volver a '
                            'bajar.']},
                     {'h': 'Cápsulas de poder',
                      'p': ['Algunos ladrillos sueltan una cápsula al romperse. Pon la pala debajo para atraparla. Hay seis tipos: pala ancha, multibola, cámara lenta, pala pegajosa, bola de fuego y '
                            'salpicadura. Atrapar cualquiera te da además unos puntos de bonificación.',
                            'La pala ancha alarga la pala unos doce segundos. La cámara lenta calma la bola unos diez. La bola de fuego deja que la bola atraviese los ladrillos unos seis segundos. '
                            'La salpicadura hace que tus próximos cinco golpes a ladrillos también dañen los ladrillos de alrededor. La pala pegajosa hace que la bola se pegue a la pala en las '
                            'próximas tres veces que la atrapes, para que apuntes y toques otra vez. La multibola divide cada bola en movimiento en dos, hasta un total de ocho bolas.',
                            'Perder una bola cancela todos los poderes activos, así que, si una bola está en peligro, conviene atraparla con seguridad en lugar de perseguir una cápsula.']},
                     {'h': 'La regla de las estrellas',
                      'p': ['Cada muro da hasta tres estrellas. La primera es por despejar el muro. La segunda exige perder como máximo una bola. Para la tercera, rompe todos los ladrillos dorados '
                            'si el muro los tiene, y si no tiene ninguno, no pierdas ni una sola bola.',
                            'No hace falta memorizarlo: la tarjeta de pausa muestra las tres condiciones del muro en el que estás. Tu mejor resultado se guarda y la tarjeta de resultado te avisa '
                            'cuando logras un récord nuevo. Puedes repetir un muro cuantas veces quieras, así que una estrella perdida está a un reintento de distancia.']},
                     {'h': 'Hábitos que dan estrellas',
                      'p': ['Mira el muro un momento antes de lanzar. Localiza primero los ladrillos dorados, las bombas y los ladrillos de acero. Merece la pena guardar para más tarde una bomba en '
                            'medio de un grupo, hasta que la bola ya esté cerca, y un ladrillo dorado escondido detrás de uno de acero necesita un ángulo, así que piensa en qué punto de la pala debe '
                            'caer la bola.',
                            'Intenta mandar la bola hacia los lados y por encima del muro. Una bola que se cuela detrás de las filas de arriba suele rebotar sola entre los ladrillos y construye un '
                            'combo largo sin que hagas nada. Los bordes de la pala sirven para eso: un golpe cerca del borde manda la bola por el lateral en vez de devolverla al centro.',
                            'Atrapa las cápsulas solo cuando sea seguro. Una pala ancha nunca compensa una bola perdida, porque perder una bola cancela todos los poderes. La pala pegajosa es '
                            'especialmente buena para los ladrillos dorados, porque te deja esperar, apuntar y tocar cuando el ángulo es el correcto. La salpicadura es mejor guardarla para un grupo '
                            'denso, donde cinco golpes pueden despejar muchos ladrillos.',
                            'Si te atascas en un muro, mira la tarjeta de pausa. Ahí aparecen las condiciones de estrellas de ese muro y, si los tiene, una breve explicación de sus aparatos. Perder '
                            'una estrella no es un error, solo información para el siguiente intento: puedes repetir el muro cuantas veces quieras y tu mejor resultado se conserva.']},
                     {'h': 'Aparatos, jefes y el Muro Diario',
                      'p': ['A partir de los mundos avanzados, los muros traen aparatos divertidos. Las barras deslizantes se mueven por el campo y la bola rebota en ellas. Los portales de burbuja '
                            'sacan la bola por la otra burbuja. Una banderita se agita primero y luego una ráfaga de viento empuja la bola. Un imán atrae la bola con suavidad, y las gelatinas '
                            'fantasma solo son sólidas cuando están iluminadas. Cada uno se explica con una pista breve en la tarjeta de pausa de los muros que lo usan.',
                            'Al final de cada mundo espera una gelatina jefe. Golpea una y otra vez a la gelatina gigante hasta vaciar su barra y el muro será tuyo. Los siete mundos son Mercado del '
                            'Pueblo, Puerto, Jardín de Coral, Aldea Nevada, Caravana del Desierto, Ciudad Nocturna y el Gran Castillo.',
                            'También hay un Muro Diario. Es el mismo muro para todos el mismo día, no da estrellas y su puntuación va a su propia tabla de clasificación. Puedes iniciar sesión con '
                            'Google Play Juegos para las tablas, los logros y un guardado en la nube que te sigue a un teléfono nuevo. Plonklings funciona sin conexión, sin temporizadores ni energía '
                            'que esperar.']},
                     {'h': 'Progreso, clasificaciones y guardado en la nube',
                      'p': ['Entre los 140 muros puedes reunir hasta 420 estrellas, y el total cuenta para una clasificación. Hay tres tablas: la mejor puntuación del Muro Diario, tus estrellas '
                            'totales y el número de muros que has despejado. También hay nueve logros que desbloquear por el camino.',
                            'Iniciar sesión con Google Play Juegos es opcional. Si lo haces, tu progreso se guarda en la nube y te sigue a un teléfono nuevo. El botón Restaurar compra de Ajustes '
                            'recupera la compra sin anuncios en un dispositivo nuevo. Si alguna vez quieres empezar de cero, Reiniciar progreso en Ajustes borra todas las estrellas y puntuaciones, '
                            'también en tu guardado en la nube, así que úsalo con cuidado.',
                            'El juego está disponible en inglés, turco, español y portugués, y puedes cambiar el idioma en Ajustes cuando quieras.']}],
        'faq': [['¿Cuántas bolas tengo?', 'Tres bolas en cada muro. Cuando pierdes la tercera, el muro termina y puedes reintentarlo.'],
                ['¿Cómo consigo tres estrellas?',
                 'Despeja el muro, pierde como máximo una bola y rompe todos los ladrillos dorados. En un muro sin ladrillos dorados, la tercera estrella es por no perder ninguna bola.'],
                ['¿Se reinicia el combo?', 'Sí. Tocar la pala o perder una bola lo pone a cero, así que rompe todos los ladrillos que puedas entre un toque y otro de la pala.'],
                ['¿Puedo jugar a Plonklings sin internet?',
                 'Sí. Los muros, el Muro Diario y tu progreso funcionan sin conexión. Las tablas y el guardado en la nube necesitan Google Play Juegos y conexión.'],
                ['¿Puedo quitar los anuncios?', 'Plonklings es gratis, con anuncios ocasionales entre muros. Una compra única, el botón Sin anuncios del menú, los elimina.']]},
 'pt': {'slug': 'como-jogar-plonklings-quebra-tijolos',
        'title': 'Como jogar Plonklings: combos, poderes e estrelas',
        'desc': 'Aprenda a jogar Plonklings: arraste a raquete, lance a bola, encadeie combos até x5, pegue cápsulas de poder e ganhe três estrelas em cada muro.',
        'intro': 'Plonklings é um quebra-tijolos com 140 muros em 7 mundos, e atrás de cada muro se esconde uma imagem pintada. As regras são fáceis de aprender, mas alguns hábitos pequenos '
                 'transformam uma partida desajeitada em uma de três estrelas. Este guia explica os controles, os tijolos, os combos, os poderes, a regra das estrelas e as partes especiais dos '
                 'mundos mais adiantados.',
        'sections': [{'h': 'Os controles: arraste para mover, toque para lançar',
                      'p': ['Você move a raquete arrastando um dedo. A raquete acompanha o quanto seu dedo se move, então você não precisa colocar o dedo embaixo da raquete e tampar a visão. Quando '
                            'você levanta o dedo, a raquete fica onde está. No começo de cada bola, ela descansa sobre a raquete: deslize para mirar e toque para lançar.',
                            'O ponto da raquete em que a bola encosta decide para onde ela vai. Uma batida no meio manda a bola quase reta para cima, e uma batida perto da borda a lança com um '
                            'ângulo mais aberto. Aprender isso é o maior passo do jogo, porque permite mirar nos tijolos que você quer em vez de esperar pela sorte.',
                            'Se a raquete parecer lenta ou rápida demais, abra Ajustes e escolha sensibilidade Baixa, Média ou Alta. O som e a vibração também têm interruptores próprios lá. Cada '
                            'muro dá três bolas, e quando a terceira se perde o muro termina e você pode tentar de novo.']},
                     {'h': 'Os tijolos e o que eles fazem',
                      'p': ['Os tijolos são gelatinas com rostinho: os olhos seguem a bola e eles se contorcem quando são atingidos. A maioria quebra com uma, duas ou três batidas, e os mais duros '
                            'valem mais pontos. Os tijolos dourados valem mais ainda e contam para as estrelas, como você verá abaixo.',
                            'Alguns tijolos fazem algo extra ao quebrar. Um tijolo-bomba quebra os que estão ao redor, e se um deles também for uma bomba, a explosão continua em cadeia. Poucos nunca '
                            'quebram: os tijolos de aço só fazem a bola ricochetear, então é preciso planejar com eles. Os tijolos de mola também não quebram, mas dão à bola um breve impulso de '
                            'velocidade quando ela os toca.',
                            'Cada tijolo tem seu próprio valor: os de uma batida dão 50 pontos, os de duas batidas 100 e os de três batidas 150, enquanto um tijolo dourado dá 300 e um tijolo-bomba '
                            '100. Esses pontos são multiplicados pelo seu combo, então o mesmo tijolo pode valer quantias muito diferentes conforme o ponto da cadeia em que quebra.']},
                     {'h': 'Combos: não encoste na raquete',
                      'p': ['Cada tijolo que você quebra em sequência sem que a bola toque a raquete soma um ao seu combo. A pontuação de cada tijolo é multiplicada pelo combo, até x5. No instante '
                            'em que a bola toca a raquete, o combo volta a zero, e perder uma bola também o reinicia.',
                            'Quando o combo chega a x5, um COMBO MÁXIMO acende uma bola de fogo por alguns segundos: a bola atravessa os tijolos em vez de ricochetear. É o melhor momento para limpar '
                            'um muro grosso. Por isso uma boa partida costuma ser uma longa cadeia de tijolos na parte alta do muro, onde a bola quica entre eles sem voltar para baixo.']},
                     {'h': 'Cápsulas de poder',
                      'p': ['Alguns tijolos soltam uma cápsula ao quebrar. Coloque a raquete embaixo dela para pegá-la. Existem seis tipos: raquete larga, multibola, câmera lenta, raquete grudenta, '
                            'bola de fogo e respingo. Pegar qualquer uma também dá alguns pontos de bônus.',
                            'A raquete larga alonga a raquete por cerca de doze segundos. A câmera lenta acalma a bola por cerca de dez. A bola de fogo deixa a bola atravessar os tijolos por cerca '
                            'de seis segundos. O respingo faz com que suas próximas cinco batidas em tijolos também machuquem os tijolos ao redor. A raquete grudenta faz a bola grudar na raquete nas '
                            'próximas três vezes em que você a pegar, para mirar e tocar de novo. A multibola divide cada bola em movimento em duas, até um total de oito bolas.',
                            'Perder uma bola cancela todos os poderes ativos, então, se uma bola está em perigo, vale mais a pena pegá-la com segurança do que correr atrás de uma cápsula.']},
                     {'h': 'A regra das estrelas',
                      'p': ['Cada muro dá até três estrelas. A primeira é por limpar o muro. A segunda exige perder no máximo uma bola. Para a terceira, quebre todos os tijolos dourados se o muro '
                            'tiver algum, e se não tiver nenhum, não perca nenhuma bola.',
                            'Você não precisa decorar isso: o cartão de pausa mostra as três condições do muro em que você está. Seu melhor resultado é salvo e o cartão de resultado avisa quando '
                            'você bate um recorde. Você pode repetir um muro quantas vezes quiser, então uma estrela perdida está a uma nova tentativa de distância.']},
                     {'h': 'Hábitos que rendem estrelas',
                      'p': ['Olhe o muro por um instante antes de lançar. Localize primeiro os tijolos dourados, as bombas e os tijolos de aço. Vale a pena guardar uma bomba no meio de um grupo para '
                            'o momento em que a bola já estiver perto, e um tijolo dourado escondido atrás de um de aço pede um ângulo, então pense em que ponto da raquete a bola deve cair.',
                            'Tente mandar a bola para os lados e por cima do muro. Uma bola que passa para trás das fileiras de cima costuma quicar sozinha entre os tijolos e monta um combo longo '
                            'sem que você faça nada. As bordas da raquete servem para isso: uma batida perto da borda manda a bola pela lateral em vez de devolvê-la ao centro.',
                            'Pegue as cápsulas só quando for seguro. Uma raquete larga nunca compensa uma bola perdida, porque perder uma bola cancela todos os poderes. A raquete grudenta é '
                            'especialmente boa para os tijolos dourados, porque deixa você esperar, mirar e tocar quando o ângulo está certo. O respingo é melhor guardado para um grupo denso, onde '
                            'cinco batidas podem limpar muitos tijolos.',
                            'Se você travar em um muro, olhe o cartão de pausa. Nele aparecem as condições de estrelas daquele muro e, se houver, uma breve explicação dos aparelhos dele. Perder uma '
                            'estrela não é um erro, é só informação para a próxima tentativa: você pode repetir o muro quantas vezes quiser e o seu melhor resultado é guardado.']},
                     {'h': 'Aparelhos, chefes e o Muro Diário',
                      'p': ['A partir dos mundos mais adiantados, os muros trazem aparelhos divertidos. Barras deslizantes se movem pelo campo e a bola ricocheteia nelas. Portais de bolha fazem a '
                            'bola sair pela outra bolha. Uma bandeirinha balança primeiro e depois uma rajada de vento empurra a bola. Um ímã puxa a bola com suavidade, e as gelatinas fantasma só '
                            'são sólidas quando estão iluminadas. Cada um é explicado por uma dica curta no cartão de pausa dos muros que o usam.',
                            'No fim de cada mundo espera uma gelatina chefe. Acerte a gelatina gigante de novo e de novo até esvaziar a barra dela, e o muro é seu. Os sete mundos são Mercado da '
                            'Vila, Porto, Jardim de Coral, Vila Nevada, Caravana do Deserto, Cidade Noturna e o Grande Castelo.',
                            'Existe também um Muro Diário. É o mesmo muro para todos no mesmo dia, não dá estrelas e a pontuação vai para o ranking próprio. Você pode entrar com o Google Play Jogos '
                            'para os rankings, as conquistas e um salvamento na nuvem que acompanha você em um celular novo. Plonklings funciona sem internet, sem cronômetros nem energia para '
                            'esperar.']},
                     {'h': 'Progresso, rankings e salvamento na nuvem',
                      'p': ['Nos 140 muros você pode juntar até 420 estrelas, e o total conta para um ranking. Há três rankings: a melhor pontuação do Muro Diário, o total de estrelas e o número de '
                            'muros que você limpou. Também há nove conquistas para desbloquear pelo caminho.',
                            'Entrar com o Google Play Jogos é opcional. Se você entrar, seu progresso é salvo na nuvem e acompanha você em um celular novo. O botão Restaurar compra em Ajustes traz '
                            'de volta a compra sem anúncios em um aparelho novo. Se um dia quiser recomeçar do zero, Reiniciar progresso em Ajustes apaga todas as estrelas e pontuações, inclusive no '
                            'salvamento na nuvem, então use com cuidado.',
                            'O jogo está disponível em inglês, turco, espanhol e português, e você pode trocar o idioma em Ajustes quando quiser.']}],
        'faq': [['Quantas bolas eu tenho?', 'Três bolas em cada muro. Quando a terceira se perde, o muro termina e você pode tentar de novo.'],
                ['Como consigo três estrelas?',
                 'Limpe o muro, perca no máximo uma bola e quebre todos os tijolos dourados. Em um muro sem tijolos dourados, a terceira estrela é por não perder nenhuma bola.'],
                ['O combo reinicia?', 'Sim. Encostar na raquete ou perder uma bola o zera, então quebre o máximo de tijolos que puder entre um toque e outro na raquete.'],
                ['Posso jogar Plonklings sem internet?',
                 'Sim. Os muros, o Muro Diário e seu progresso funcionam sem conexão. Os rankings e o salvamento na nuvem precisam do Google Play Jogos e de conexão.'],
                ['Posso remover os anúncios?', 'Plonklings é grátis, com anúncios ocasionais entre os muros. Uma compra única, o botão Sem anúncios do menu, os elimina.']]}}
