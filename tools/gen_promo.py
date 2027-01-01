# "Diger oyunlarim" uzaktan listesi: github-pages/promo/v1/games.json + icons/<anahtar>.png (192px).
# Oyunlar bu dosyayi 48 saatte bir cekip onbellekler; APK icinde yedek kopya (assets/promo_fallback.json) vardir.
# Yeni oyun = GAMES'in basina satir + `py -3 -X utf8 tools/gen_promo.py` + commit/push. Oyunlara surum GEREKMEZ.
# Cardles'in strings.xml'inden mevcut metinler okunur; yenisi/degisen metin DESC_OVERRIDE'a yazilir.
import io, json, os, re, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
ROOT = os.path.dirname(SITE)

# (anahtar, ad, paket, klasor)   en yeni en ustte
GAMES = [
    ('gobblelings', 'Gobblelings', 'com.gobblelings.nesimapps', 'Gobblelings'),
    ('mobblings', 'Mobblings', 'com.mobblings.nesimapps', 'Mobblings'),
    ('rallylings', 'Rallylings', 'com.rallylings.nesimapps', 'Rallylings'),
    ('fairlings', 'Fairlings', 'com.fairlings.nesimapps', 'Fairlings'),
    ('carromlings', 'Carromlings', 'com.carromlings.nesimapps', 'Carromlings'),
    ('tricklings', 'Tricklings', 'com.tricklings.nesimapps', 'Tricklings'),
    ('heaplings', 'Heaplings', 'com.heaplings.nesimapps', 'Heaplings'),
    ('castlelings', 'Castlelings', 'com.castlelings.nesimapps', 'Castlelings'),
    ('sudslings', 'Sudslings', 'com.sudslings.nesimapps', 'Sudslings'),
    ('pucklings', 'Pucklings', 'com.pucklings.nesimapps', 'Pucklings'),
    ('gloplings', 'Gloplings', 'com.gloplings.nesimapps', 'Gloplings'),
    ('okeylings', 'Okeylings', 'com.okeylings.nesimapps', 'Okeylings'),
    ('snorelings', 'Snorelings', 'com.snorelings.nesimapps', 'Snorelings'),
    ('tablelings', 'Tablelings', 'com.tablelings.nesimapps', 'Tablelings'),
    ('knotlings', 'Knotlings', 'com.knotlings.nesimapps', 'Knotlings'),
    ('dioralings', 'Dioralings', 'com.dioralings.nesimapps', 'Dioralings'),
    ('pinlings', 'Pinlings', 'com.pinlings.nesimapps', 'Pinlings'),
    ('cuelings', 'Cuelings', 'com.cuelings.nesimapps', 'Cuelings'),
    ('holelings', 'Holelings', 'com.holelings.nesimapps', 'Holelings'),
    ('plonklings', 'Plonklings', 'com.plonklings.nesimapps', 'Plonklings'),
    ('flipperlings', 'Flipperlings', 'com.flipperlings.nesimapps', 'Flipperlings'),
    ('pathkins', 'Pathkins', 'com.pathkins.nesimapps', 'Pathkins'),
    ('lumisprigs', 'Lumisprigs', 'com.lumisprigs.nesimapps', 'Lumisprigs'),
    ('flowlings', 'Flowlings', 'com.flowlings.nesimapps', 'Flowlings'),
    ('slinglings','Slinglings', 'com.slinglings.nesimapps', 'Slinglings'),
    ('snowlings', 'Snowlings', 'com.snowlings.nesimapps', 'Snowlings'),
    ('pentolings', 'Pentolings', 'com.pentolings.nesimapps', 'Pentolings'),
    ('nudgelings', 'Nudgelings', 'com.nudgelings.nesimapps', 'Nudgelings'),
    ('grumblings', 'Grumblings', 'com.grumblings.nesimapps', 'Grumblings'),
    ('tilelings', 'Tilelings', 'com.tilelings.nesimapps', 'Tilelings'),
    ('logiclings', 'Logiclings', 'com.logiclings.nesimapps', 'Logiclings'),
    ('beamies', 'Beamies', 'com.beamies.nesimapps', 'Beamies'),
    ('cardles', 'Cardles', 'com.cardles.nesimapps', 'Cardles'),
    ('cubbles', 'Cubbles', 'com.cubbles.nesimapps', 'Cubbles'),
    ('sliplines', 'Sliplines', 'com.sliplines.nesimapps', 'OkKacisi'),
    ('2048', '2048', 'com.game2048.nesimapps', 'Game2048'),
    ('tictactoe', 'Tic-Tac-Toe', 'com.tictactoe.nesimapps', 'TicTacToe'),
]
DESC_OVERRIDE = {  # tr, en, es, pt
    'fairlings': ('Gezilen lunapark: on iki stand, üç şirin rakip ve gece turnuvası.',
                  'A carnival to stroll: twelve stands, three cheeky rivals and a night tournament.',
                  'Una feria para pasear: doce casetas, tres rivales y un torneo nocturno.',
                  'Um parque para passear: doze barracas, três rivais e um torneio da noite.'),
    'carromlings': ('Sevimli taşlarla carrom: nişan al, kraliçeyi kapat; kariyer, atış bulmacası ve iki kişi.',
                    'Carrom with cute little coins: aim, cover the queen; career, trick shots and two players.',
                    'Carrom con fichas simpáticas: apunta y cubre la reina; carrera, retos y dos jugadores.',
                    'Carrom com peças fofas: mire e cubra a rainha; carreira, desafios e duas pessoas.'),
    'tricklings': ('Batak, Spades, Hearts ve Sekizli tek masada, sevimli kart karakterlerine karşı.',
                   'Spades, Hearts, Crazy Eights and Batak at one table, against lively card characters.',
                   'Spades, Corazones, Ocho loco y Batak en una mesa, contra personajes muy vivos.',
                   'Spades, Copas, Oito maluco e Batak numa mesa, contra personagens cheios de vida.'),
    'heaplings': ('Ormandaki kütük masada altıgen yığınları diz, renkler aksın, onluklar patlasın: 600 bölüm.',
                  'Stack hexagon friends on a forest table, let colors flow and burst in tens: 600 levels.',
                  'Apila hexágonos en una mesa del bosque y haz estallar grupos de diez: 600 niveles.',
                  'Empilhe hexágonos numa mesa na floresta e estoure grupos de dez: 600 fases.'),
    'castlelings': ('Masal adalarında kutu kapmaca: 100 bölüm, günlük bulmaca ve tek telefonda iki kişi.',
                    'Dots and Boxes on fairy-tale islands: 100 levels, a daily puzzle and two players on one phone.',
                    'Puntos y cajas en islas de cuento: 100 niveles, puzle diario y dos jugadores en un teléfono.',
                    'Jogo dos pontinhos em ilhas encantadas: 100 níveis, desafio diário e dois jogadores no mesmo telefone.'),
    'sudslings': ('Güneşli avluda sabun balonu patlatmaca: 200 bölüm, günlük bulmaca ve klasik mod.',
                  'Pop soap bubbles in a sunny courtyard: 200 levels, a daily puzzle and classic mode.',
                  'Explota burbujas en un patio soleado: 200 niveles, puzle diario y modo clásico.',
                  'Estoure bolhas num pátio ensolarado: 200 níveis, desafio diário e modo clássico.'),
    'pucklings': ('Lunapark iskelesinde hava hokeyi: 18 rakip, 6 masa ve her gün yeni bir maç.',
                  'Air hockey on a funfair pier: 18 rivals, 6 tables and a new match every day.',
                  'Hockey de aire en un muelle de feria: 18 rivales, 6 mesas y una partida nueva cada día.',
                  'Hóquei de mesa num píer de parque: 18 rivais, 6 mesas e uma partida nova todo dia.'),
    'gloplings': ('Sevimli yaratıkları kutuya bırak, aynıları birleştir ve büyüt: fizikli düşür-birleştir bulmacası.',
                  'Drop cute creatures, merge matching pairs and grow them: a physics drop-and-merge puzzle.',
                  'Suelta criaturas adorables, fusiona las iguales y hazlas crecer: un puzle de física.',
                  'Solte criaturas fofas, junte as iguais e faça-as crescer: um quebra-cabeça de física.'),
    'okeylings': ('Klasik Okey ve 101 Okey tek masada: yüzleri ve adları olan üç sevimli rakibe karşı oyna.',
                  'Classic Okey and 101 Okey at one cozy table, against three friendly rivals with faces and names.',
                  'Okey clásico y Okey 101 en una misma mesa, contra tres rivales simpáticos con cara y nombre.',
                  'Okey clássico e Okey 101 na mesma mesa, contra três rivais simpáticos com rosto e nome.'),
    'snorelings': (
        'Uyuyan hayvanlarla tahmin gerektirmeyen mayın tarlası: horlamaları say, kimseyi uyandırma.',
        'A cozy no-guess minesweeper with sleeping animals: count the snores and don\'t wake anyone.',
        'Un buscaminas tierno y sin adivinar con animalitos dormidos: cuenta los ronquidos y no despiertes a nadie.',
        'Um campo minado fofo e sem chute com bichinhos dormindo: conte os roncos e não acorde ninguém.'),
    'tablelings': ('Tavla, dama, pişti ve Kızma Birader tek kutuda; sevimli peluş rakiplere karşı oyna.',
                   'Backgammon, checkers, Ludo and the Turkish card game Pishti in one cozy box, against cute plush rivals.',
                   'Backgammon, damas, ludo y Pishti, el juego de cartas turco, en una sola caja contra adorables rivales de peluche.',
                   'Gamão, damas, ludo e Pishti, o jogo de cartas turco, numa só caixa contra rivais de pelúcia fofos.'),
    'knotlings': ('Sevimli Knotling\'leri sürükle, ipleri çöz: 20 dünyada 300 rahatlatıcı bulmaca.',
                  'Drag the cute Knotlings and untangle the ropes: 300 relaxing puzzles in 20 worlds.',
                  'Arrastra a los adorables Knotlings y desenreda las cuerdas: 300 puzles relajantes en 20 mundos.',
                  'Arraste os Knotlings fofos e desembarace as cordas: 300 quebra-cabeças relaxantes em 20 mundos.'),
    'dioralings': ('Minik sevimli dünyalarda gizli farkları bul ya da aynı sahneden yapboz kur; her gün yeni bir set.',
                   'Cozy miniature worlds: spot the hidden differences or build the same scene as a jigsaw, with a new daily set.',
                   'Mundos en miniatura acogedores: encuentra las diferencias ocultas o arma la misma escena como puzle, con un set diario.',
                   'Mundos em miniatura aconchegantes: encontre as diferenças escondidas ou monte a mesma cena como quebra-cabeça, com um conjunto diário.'),
    'gobblelings': ('Aç bir ağzı gezdir, şehri yut ve rakiplerinden daha çok büyü: 4 yer, yarış ve süpür modları.', 'Steer a hungry mouth, swallow the town and outgrow your rivals: four places, race and sweep modes.', 'Guía una boca hambrienta, trágate la ciudad y crece más que tus rivales: cuatro lugares y dos modos.', 'Guie uma boca faminta, engula a cidade e cresça mais que os rivais: quatro lugares e dois modos.'),
    'mobblings': ('Tek parmakla sürüden kurtul: silahlarını dönüştür, patronları yen, her turda farklı güçler dene.',
                  'One-finger swarm survival: evolve your weapons, beat big bosses and try new powers every run.',
                  'Sobrevive al enjambre con un dedo: evoluciona tus armas, vence a jefes y prueba poderes nuevos.',
                  'Sobreviva ao enxame com um dedo: evolua suas armas, vença chefes e teste poderes novos.'),
    'rallylings': ('Karakterli masa tenisi: parmağını savur, smaç vur ve falso ver; 6 salonda 18 rakibi yen.',
                   'Table tennis with characters: swipe to smash and spin, and beat 18 rivals across six venues.',
                   'Tenis de mesa con personajes: desliza para rematar y dar efecto, y vence a 18 rivales en seis salas.',
                   'Tênis de mesa com personagens: deslize para cortar e dar efeito e vença 18 rivais em seis arenas.'),
    'pinlings': ('Sevimli lobut karakterleriyle neon bowling: üç salonda rakipleri yen, günlük bulmacayı çöz.',
                 'Neon bowling with cute pin characters: beat rivals across three lanes and solve the daily puzzle.',
                 'Bolos de neón con adorables bolos con carita: vence a rivales en tres salones y resuelve el puzle diario.',
                 'Boliche neon com pinos fofos: vença rivais em três salões e resolva o quebra-cabeça diário.'),
    'cuelings': ('Sevimli bilardo topları: altı salonda 18 maç kazan, günlük bulmaca masasını en az vuruşta temizle.',
                 'Cute pool-ball characters: win 18 matches across six salons and clear the daily puzzle table in as few shots as you can.',
                 'Bolas de billar adorables: gana 18 partidas en seis salones y limpia la mesa-puzle diaria con los menos tiros.',
                 'Bolinhas de sinuca fofas: vença 18 partidas em seis salões e limpe a mesa-quebra-cabeça diária com poucas tacadas.'),
    'holelings': ('Geri çek, bırak, deliğe sok! 14 parkur, 126 delik, günlük delik; süre yok, can yok.',
                  'Pull back, let go and sink it! 14 courses, 126 holes and a daily hole; no timer, no lives.',
                  '¡Tira hacia atrás, suelta y mete la bola! 14 campos, 126 hoyos y un hoyo del día; sin tiempo ni vidas.',
                  'Puxe, solte e acerte o buraco! 14 campos, 126 buracos e um buraco do dia; sem tempo nem vidas.'),
    'plonklings': ('Topu zıplat, jöle tuğlaları patlat, her duvarın arkasındaki resmi ortaya çıkar!',
                   'Bounce the ball, pop jelly bricks and reveal a painted picture in every wall!',
                   '¡Rebota la bola, revienta ladrillos de gelatina y descubre una imagen pintada en cada muro!',
                   'Rebata a bola, estoure tijolos de gelatina e revele uma imagem pintada em cada muro!'),
    'flipperlings': ('Sevimli karakterlerle dolu 14 eğlenceli pinball masasında zıpla, puan topla!',
                     'Flip, bounce and score on 14 playful pinball tables full of cute characters!',
                     '¡Rebota y suma puntos en 14 mesas de pinball llenas de personajes simpáticos!',
                     'Role, bata e some pontos em 14 mesas de pinball cheias de personagens fofos!'),
    'pathkins': ('Gerçek adımların minik yoldaşını yürütür: keşfet, dost edin, kampını kur.',
                 'Your real steps move a tiny explorer. Find things, hatch friends, build a camp.',
                 'Tus pasos reales mueven a un pequeño explorador: descubre, haz amigos y acampa.',
                 'Seus passos reais movem um pequeno explorador: descubra, faça amigos e acampe.'),
    'lumisprigs': ('Sevimli parçaları birleştir, zincir kur ve altı uçan adayı süsle.',
                   'Merge cute pieces, chain big combos and decorate six floating islands.',
                   'Une piezas adorables, encadena combos y decora seis islas flotantes.',
                   'Junte peças fofas, faça combos em cadeia e decore seis ilhas flutuantes.'),
    'flowlings': ('Boru döşe, uykulu bitki dostlara enerji ulaştır, çiçek açışlarını izle.',
                  'Lay pipes, bring energy to sleepy plant pals and watch them bloom.',
                  'Tiende tuberías, lleva energía a plantitas dormidas y mira cómo florecen.',
                  'Coloque os canos, leve energia às plantinhas dorminhocas e veja-as florescer.'),
    'slinglings':('Sevimli postacıları uzayda fırlat, gezegenlerin çevresinden kavisli atışlarla postayı teslim et!',
                   'Sling cute couriers through space, bend shots around planets, deliver the mail!',
                   'Lanza carteros adorables por el espacio y entrega el correo con tiros curvos alrededor de los planetas.',
                   'Lance carteiros fofos pelo espaço e entregue a correspondência com tiros curvos ao redor dos planetas!'),
    'snowlings': ("Yılbaşı kış takvimi: Aralık'ta her gün yeni bir kapı, 6 kış bulmaca oyunu, tebrik kartları ve yeni yıl geri sayımı.",
                  'A winter calendar for December: a new door every day, 6 winter puzzle games, greeting cards and a New Year countdown.',
                  'Un calendario de invierno para diciembre: una puerta nueva cada día, 6 juegos de puzles, tarjetas y cuenta atrás de Año Nuevo.',
                  'Um calendário de inverno para dezembro: uma porta nova por dia, 6 jogos de quebra-cabeça, cartões e contagem regressiva do Ano Novo.'),
    'pentolings': ('Parçaları şekle döşe, renkleri patlat: tek uygulamada iki sevimli bulmaca. 150 bölüm.',
                   'Fit the pieces, pop the colours: two cute puzzle games in one. 150 levels.',
                   'Encaja las piezas, explota los colores: dos puzles adorables en uno. 150 niveles.',
                   'Encaixe as peças, estoure as cores: dois quebra-cabeças fofos em um. 150 níveis.'),
    'nudgelings': ('Araçları kaydır, kristalleri it: tek uygulamada iki sevimli bulmaca. 400 bölüm.',
                   'Slide the pods, push the crystals: two cute puzzle games in one. 400 levels.',
                   'Desliza las cápsulas, empuja los cristales: dos puzles adorables en uno. 400 niveles.',
                   'Deslize as cápsulas, empurre os cristais: dois quebra-cabeças fofos em um. 400 níveis.'),
    'logiclings': ('Her gün yeni mantık bulmacaları, yedi tür: Taç, Koyun Ağılları, Altılı Sudoku ve daha fazlası.',
                   'New logic puzzles every day, seven kinds: Crown, Sheep Pens, Sudoku Six and more.',
                   'Puzles de lógica nuevos cada día, siete tipos: Corona, Corrales, Sudoku Seis y más.',
                   'Novos quebra-cabeças de lógica todo dia, sete tipos: Coroa, Currais, Sudoku Seis e mais.'),
    'tictactoe': ('Bilgisayara karşı XOX ve dokuz tahtalı Ultimate modu; aynı telefonda 2 kişi de oynayabilir.',
                  'Tic-Tac-Toe against the computer, plus Ultimate with nine boards. Two players on one phone too.',
                  'Tres en raya contra la máquina y el modo Ultimate con nueve tableros. También 2 jugadores en un teléfono.',
                  'Jogo da velha contra o computador e o modo Ultimate com nove tabuleiros. Também 2 jogadores em um celular.'),
    'cardles': ('Solitaire koleksiyonu: Klondike, Spider, FreeCell, TriPeaks. Günlük meydan okuma.',
                'Solitaire collection: Klondike, Spider, FreeCell, TriPeaks. New daily challenge.',
                'Colección de solitarios: Klondike, Spider, FreeCell, TriPeaks. Reto diario.',
                'Coleção de paciências: Klondike, Spider, FreeCell, TriPeaks. Desafio diário.'),
}
RES = os.path.join(ROOT, 'Cardles', 'app', 'src', 'main', 'res')


def res_text(d, key):
    s = io.open(os.path.join(RES, d, 'strings.xml'), encoding='utf-8').read()
    m = re.search(r'<string name="promo_%s">(.*?)</string>' % re.escape(key), s, re.S)
    return m.group(1).replace("\\'", "'").replace('\\"', '"').strip()


def icon_src(key, folder):
    for p in (os.path.join(ROOT, folder, 'market_assets', 'icon-512.png'),
              os.path.join(ROOT, 'Cardles', 'app', 'src', 'main', 'res', 'drawable-nodpi', f'promo_{key}.png')):
        if os.path.exists(p):
            return p
    sys.exit('ikon yok: ' + key)


out = []
os.makedirs(os.path.join(SITE, 'promo', 'v1', 'icons'), exist_ok=True)
for key, name, pkg, folder in GAMES:
    if key in DESC_OVERRIDE:
        tr, en, es, pt = DESC_OVERRIDE[key]
    else:
        tr, en, es, pt = (res_text(d, key) for d in ('values-tr', 'values', 'values-es', 'values-pt'))
    for t in (tr, en, es, pt):
        assert 10 < len(t) < 140, (key, t)
    Image.open(icon_src(key, folder)).convert('RGBA').resize((192, 192), Image.LANCZOS).save(
        os.path.join(SITE, 'promo', 'v1', 'icons', f'{key}.png'), optimize=True)
    out.append({'key': key, 'name': name, 'pkg': pkg, 'icon': f'icons/{key}.png', 'tr': tr, 'en': en, 'es': es, 'pt': pt})
data = json.dumps({'v': 1, 'games': out}, ensure_ascii=False, indent=1) + '\n'
io.open(os.path.join(SITE, 'promo', 'v1', 'games.json'), 'w', encoding='utf-8', newline='\n').write(data)
print(len(out), 'oyun yazildi')

# Sans Oyunlari'na ozel liste (games_sans.json): genel liste + Tombalings en basta. Tombalings genel listeye GIRMEZ (kullanici karari);
# yalniz Sans Oyunlari uygulamasi bu dosyayi ceker, diger oyunlar games.json'u kullanmaya devam eder.
SANS_EXTRA = [('tombalings', 'Tombalings', 'com.tombalings.nesimapps', 'Tombalings',
               ('Tombala ve Bingo sevimli rakiplere karşı: sayıları işaretle, çinko ve tombalayı ilk sen yap. Gerçek para yok.',
                'Tombala and Bingo against cute rivals: mark your numbers and call the line and the full house first. No real money.',
                'Tómbola y Bingo contra rivales simpáticos: marca tus números y canta línea y bingo antes que nadie. Sin dinero real.',
                'Tômbola e Bingo contra rivais fofos: marque seus números e cante a linha e a cartela cheia primeiro. Sem dinheiro real.'))]
extra = []
for key, name, pkg, folder, (tr, en, es, pt) in SANS_EXTRA:
    for t in (tr, en, es, pt):
        assert 10 < len(t) < 140, (key, t)
    Image.open(icon_src(key, folder)).convert('RGBA').resize((192, 192), Image.LANCZOS).save(
        os.path.join(SITE, 'promo', 'v1', 'icons', f'{key}.png'), optimize=True)
    extra.append({'key': key, 'name': name, 'pkg': pkg, 'icon': f'icons/{key}.png', 'tr': tr, 'en': en, 'es': es, 'pt': pt})
data = json.dumps({'v': 1, 'games': extra + out}, ensure_ascii=False, indent=1) + '\n'
io.open(os.path.join(SITE, 'promo', 'v1', 'games_sans.json'), 'w', encoding='utf-8', newline='\n').write(data)
print('games_sans.json:', len(extra) + len(out), 'oyun')
