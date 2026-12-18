# -*- coding: utf-8 -*-
"""Okeylings gizlilik sayfasini (okeylings/privacy.html) uretir. Kalip: gen_privacy_tablelings.py (P sozlugu ve bolum mantigi oradan alinir, Okeylings'e uyarlanir).
Koddan dogrulandi 18.12.2026: Analytics.kt (Firebase Analytics + Crashlytics, yalniz market surumu; olaylar sahne/mac bitti + reklam teshis), AdMob gecis reklami, remove_ads (yalniz Android), Play Games Saved Games istege bagli, cross-promo listesi nesimapps.com.
Calistir: py -3 -X utf8 tools/gen_privacy_okeylings.py   Yururluk tarihi yayin gununde guncellenir."""
import io, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
code = io.open(os.path.join(HERE, "gen_privacy_tablelings.py"), encoding="utf-8").read()
code = code[:code.index("def section(")]
ns = {"__file__": os.path.join(HERE, "gen_privacy_tablelings.py")}
exec(compile(code, "gen_privacy_tablelings_head", "exec"), ns)
P, G, src = ns["P"], ns["G"], ns["src"]
DATE = {"en": "18 December 2026", "tr": "18 Aralık 2026", "es": "18 de diciembre de 2026", "pt": "18 de dezembro de 2026"}

R = {  # (aranan, yeni); aranan metin Tablelings P sozlugunde bulunur (exec sonrasi tirnaklar duz ")
 "en": [('Tablelings ("the game") brings four classic table games together: backgammon, checkers, the Turkish card game Pishti and Ludo, played against plush computer rivals.', 'Okeylings ("the game") brings two tile games together, Classic Okey and 101 Okey, played against computer rivals with portraits.'),
        ('Your career stars, wins, trophies, daily puzzle streak, your unfinished match, the dice statistics, the table cloth you chose, ads-removed status and your settings (sound, vibration, language, rules)', 'Your hands and matches won, trophies, your unfinished match, the portrait and table cloth you chose, ads-removed status and your settings (sound, vibration, language)'),
        ('(stars, wins, streak, settings)', '(wins, trophies, settings)'),
        ('an occasional ad between matches (never during a match) and an optional ad you can choose to watch to get extra hints', 'an occasional ad between hands (never during a hand)'),
        ('"match finished" (which game, which rival, career or quick match, and the stars earned) and "hint used" (free or from an ad)', '"hand started" and "hand finished" (which game, the difficulty level and how long it took)')],
 "tr": [('Tablelings ("oyun"), dört klasik masa oyununu bir araya getirir: tavla, dama, pişti ve Kızma Birader; hepsi peluş bilgisayar rakiplere karşı oynanır.', 'Okeylings ("oyun"), iki taş oyununu bir araya getirir: Klasik Okey ve 101 Okey; ikisi de portreli bilgisayar rakiplere karşı oynanır.'),
        ('Kariyer yıldızların, galibiyetlerin, kupaların, günlük bulmaca serin, yarım kalan maçın, zar istatistikleri, seçtiğin masa örtüsü, reklamların kaldırılmış olup olmadığı ve ayarların (ses, titreşim, dil, kurallar)', 'Kazandığın el ve maç sayıları, kupaların, yarım kalan maçın, seçtiğin portre ve masa örtüsü, reklamların kaldırılmış olup olmadığı ve ayarların (ses, titreşim, dil)'),
        ('(yıldızlar, galibiyetler, seri, ayarlar)', '(galibiyetler, kupalar, ayarlar)'),
        ('maçlar arasında ara sıra bir reklam (maç sırasında asla) ve ekstra ipucu kazanmak için izlemeyi seçebileceğin isteğe bağlı bir reklam', 'eller arasında ara sıra bir reklam (el sırasında asla)'),
        ('"maç bitti" (hangi oyun, hangi rakip, kariyer ya da hızlı maç ve kazanılan yıldız) ve "ipucu kullanıldı" (ücretsiz ya da reklamdan)', '"el başladı" ve "el bitti" (hangi oyun, zorluk seviyesi ve ne kadar sürdüğü)')],
 "es": [('Tablelings («el juego») reúne cuatro juegos de mesa clásicos: backgammon, damas, el juego de cartas turco Pishti y ludo, que se juegan contra rivales de peluche controlados por el ordenador.', 'Okeylings («el juego») reúne dos juegos de fichas, el Okey clásico y el Okey 101, que se juegan contra rivales con retrato controlados por el ordenador.'),
        ('Tus estrellas de carrera, victorias, trofeos, tu racha de retos diarios, tu partida sin terminar, las estadísticas de dados, el tapete que elegiste, si has quitado los anuncios y tus ajustes (sonido, vibración, idioma, reglas)', 'Tus manos y partidas ganadas, trofeos, tu partida sin terminar, el retrato y el tapete que elegiste, si has quitado los anuncios y tus ajustes (sonido, vibración, idioma)'),
        ('(estrellas, victorias, racha, ajustes)', '(victorias, trofeos, ajustes)'),
        ('un anuncio ocasional entre partidas (nunca durante una partida) y un anuncio opcional que puedes decidir ver para conseguir pistas extra', 'un anuncio ocasional entre manos (nunca durante una mano)'),
        ('«partida terminada» (qué juego, qué rival, carrera o partida rápida y las estrellas obtenidas) y «pista usada» (gratuita o de un anuncio)', '«mano empezada» y «mano terminada» (qué juego, el nivel de dificultad y cuánto duró)')],
 "pt": [('Tablelings ("o jogo") reúne quatro jogos de mesa clássicos: gamão, damas, o jogo de cartas turco Pishti e ludo, jogados contra rivais de pelúcia controlados pelo computador.', 'Okeylings ("o jogo") reúne dois jogos de peças, o Okey clássico e o Okey 101, jogados contra rivais com retrato controlados pelo computador.'),
        ('Suas estrelas de carreira, vitórias, troféus, sua sequência de desafios diários, sua partida não terminada, as estatísticas dos dados, o pano de mesa que você escolheu, se os anúncios foram removidos e suas configurações (som, vibração, idioma, regras)', 'Suas mãos e partidas vencidas, troféus, sua partida não terminada, o retrato e o pano de mesa que você escolheu, se os anúncios foram removidos e suas configurações (som, vibração, idioma)'),
        ('(estrelas, vitórias, sequência, configurações)', '(vitórias, troféus, configurações)'),
        ('um anúncio ocasional entre as partidas (nunca durante uma partida) e um anúncio opcional que você pode escolher assistir para ganhar dicas extras', 'um anúncio ocasional entre as mãos (nunca durante uma mão)'),
        ('"partida terminada" (qual jogo, qual rival, carreira ou partida rápida e as estrelas ganhas) e "dica usada" (grátis ou de um anúncio)', '"mão iniciada" e "mão terminada" (qual jogo, o nível de dificuldade e quanto tempo levou)')],
}
for lang, pairs in R.items():
    for key in ("intro", "progress", "pgs", "ads", "stats", "more"):
        for a, b in pairs:
            if a in P[lang][key]:
                P[lang][key] = P[lang][key].replace(a, b)
    for a, b in pairs:
        assert not any(a in P[lang][k] for k in ("intro", "progress", "pgs", "ads", "stats", "more")), (lang, a[:40])
    assert all(("Tablelings" not in P[lang][k]) for k in P[lang]), lang

# section() ve cikti kismi tablelings uretecinden, adlar degistirilerek
tail = io.open(os.path.join(HERE, "gen_privacy_tablelings.py"), encoding="utf-8").read()
tail = tail[tail.index("def section("):]
tail = tail.replace("Tablelings", "Okeylings").replace('"tablelings"', '"okeylings"')
tail = tail.replace('("bowling", "bolo", "boliche", "lobut", "pin ", "neon", "Game Center", "iCloud", "rope", "ip çözme", "cuerda", "corda")', '("bowling", "bolo", "boliche", "lobut", "pin ", "neon", "Game Center", "iCloud", "backgammon", "tavla", "Pishti", "Ludo", "damas", "dama")')
exec(compile(tail, "gen_privacy_okeylings_tail", "exec"), {**ns, "P": P, "DATE": DATE, "G": G, "src": src, "io": io, "os": os, "re": re})
