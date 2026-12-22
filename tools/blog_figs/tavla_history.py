# -*- coding: utf-8 -*-
"""backgammon-history-ur-to-doubling-cube (K93) sekilleri. Kullanim: py -3 -X utf8 tools/blog_figs/tavla_history.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from history_common import *

PID = "backgammon-history-ur-to-doubling-cube"
T = {
 "en": (("Backgammon through time", "Colour shows how sure we are", [("c. 2600–2400 BCE", "Game boards in the Royal Cemetery of Ur", GRN), ("177 BCE", "Babylonian tablet describing a very similar game; rules of Ur are reconstructed from it", BLU), ("c. 480 CE", "Emperor Zeno's tabula throw, known from a poem written around 530", BLU), ("by the 6th c.", "Persians play nard; the story of its inventor is legend", YEL), ("1743", "Edmond Hoyle publishes one of the first English rule books", GRN), ("1920s", "The doubling cube appears in New York gambling clubs", GRN)], [(GRN, "documented"), (BLU, "reconstructed"), (YEL, "partly legend")]),
        ("The dice words of Turkish tavla", "Persian numbers said at the table", ["yek", "du", "se", "cihar", "penc", "ses"], "double six: dusess · six and five: sesbes · gammon: mars")),
 "tr": (("Zaman içinde tavla", "Renk ne kadar emin olduğumuzu gösterir", [("MÖ 2600–2400", "Ur Kraliyet Mezarlığı'nda oyun tahtaları", GRN), ("MÖ 177", "Benzer bir oyunu anlatan Babil tableti; Ur kuralları ondan yeniden kuruldu", BLU), ("y. MS 480", "İmparator Zeno'nun tabula atışı; 530 dolayında yazılan bir şiirden bilinir", BLU), ("6. yy'a kadar", "Persler nard oynar; mucit hikâyesi efsanedir", YEL), ("1743", "Edmond Hoyle ilk İngilizce kural kitaplarından birini yayımlar", GRN), ("1920'ler", "Katlama küpü New York kumar kulüplerinde ortaya çıkar", GRN)], [(GRN, "belgeli"), (BLU, "yeniden kurma"), (YEL, "kısmen efsane")]),
        ("Türk tavlasının zar sözleri", "Masada söylenen Farsça sayılar", ["yek", "dü", "se", "cihar", "penç", "şeş"], "düşeş: altı altı · şeşbeş: altı beş · mars: rakip pul toplayamadan yenmek")),
 "es": (("El backgammon en el tiempo", "El color indica cuánto sabemos", [("c. 2600–2400 a. C.", "Tableros en el Cementerio Real de Ur", GRN), ("177 a. C.", "Tablilla babilónica con un juego muy parecido; las reglas de Ur se reconstruyen de ella", BLU), ("c. 480", "La tirada de tabula del emperador Zenón, conocida por un poema de hacia 530", BLU), ("siglo VI", "Los persas juegan al nard; la historia de su inventor es leyenda", YEL), ("1743", "Edmond Hoyle publica uno de los primeros reglamentos en inglés", GRN), ("años 1920", "El dado doblador aparece en clubes de juego de Nueva York", GRN)], [(GRN, "documentado"), (BLU, "reconstrucción"), (YEL, "en parte leyenda")]),
        ("Las palabras de los dados en la tavla turca", "Números persas dichos en la mesa", ["yek", "dü", "se", "cihar", "penç", "şeş"], "doble seis: düşeş · seis y cinco: şeşbeş · gammon: mars")),
 "pt": (("O gamão ao longo do tempo", "A cor mostra o quanto sabemos", [("c. 2600–2400 a.C.", "Tabuleiros no Cemitério Real de Ur", GRN), ("177 a.C.", "Tábua babilônica com um jogo muito parecido; as regras de Ur são reconstruídas dela", BLU), ("c. 480", "O lance de tabula do imperador Zenão, conhecido por um poema de cerca de 530", BLU), ("século VI", "Os persas jogam nard; a história do inventor é lenda", YEL), ("1743", "Edmond Hoyle publica um dos primeiros regulamentos em inglês", GRN), ("anos 1920", "O dado duplicador surge em clubes de jogo de Nova York", GRN)], [(GRN, "documentado"), (BLU, "reconstrução"), (YEL, "em parte lenda")]),
        ("As palavras dos dados na tavla turca", "Números persas ditos à mesa", ["yek", "dü", "se", "cihar", "penç", "şeş"], "duplo seis: düşeş · seis e cinco: şeşbeş · gammon: mars")),
}
PIPS = {1: [(1, 1)], 2: [(0, 0), (2, 2)], 3: [(0, 0), (1, 1), (2, 2)], 4: [(0, 0), (2, 0), (0, 2), (2, 2)], 5: [(0, 0), (2, 0), (1, 1), (0, 2), (2, 2)], 6: [(0, 0), (2, 0), (0, 1), (2, 1), (0, 2), (2, 2)]}


def dice(lang, title, sub, words, note):
    im, d = canvas()
    text(d, (60, 36), title, font(36, "bold")); text(d, (60, 90), sub, font(21), DIM)
    for i, w in enumerate(words):
        x = 60 + i * 184; size = 150
        rrect(d, (x, 210, x + size, 210 + size), 26, fill=(243, 244, 250))
        for c, r in PIPS[i + 1]:
            cx, cy = x + 38 + c * 37, 248 + r * 37
            d.ellipse([(cx - 13) * S, (cy - 13) * S, (cx + 13) * S, (cy + 13) * S], fill=BG)
        text(d, (x + size / 2, 410), w, font(44, "bold"), GRN, "mm")
        text(d, (x + size / 2, 458), str(i + 1), font(26), DIM, "mm")
    for k, ln in enumerate(wrap(d, note, font(24, "semi"), 1080)):
        text(d, (600, 560 + k * 34), ln, font(24, "semi"), TEXT, "mm")
    save(im, PID, "dice-words", lang)


for lg, (tl, dc) in T.items():
    timeline(PID, "timeline", lg, *tl)
    dice(lg, *dc)
print("tamam")
