# -*- coding: utf-8 -*-
"""pentomino-history (K11) sekilleri: 12 parca ve konum sayilari + poliomino aile sayilari. Kullanim: py -3 -X utf8 tools/blog_figs/pento_history.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

PID = "pentomino-history"
P = {
    "F": [(1, 0), (2, 0), (0, 1), (1, 1), (1, 2)], "I": [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4)], "L": [(0, 0), (0, 1), (0, 2), (0, 3), (1, 3)],
    "N": [(1, 0), (1, 1), (0, 2), (1, 2), (0, 3)], "P": [(0, 0), (1, 0), (0, 1), (1, 1), (0, 2)], "T": [(0, 0), (1, 0), (2, 0), (1, 1), (1, 2)],
    "U": [(0, 0), (2, 0), (0, 1), (1, 1), (2, 1)], "V": [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2)], "W": [(0, 0), (0, 1), (1, 1), (1, 2), (2, 2)],
    "X": [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)], "Y": [(1, 0), (0, 1), (1, 1), (1, 2), (1, 3)], "Z": [(0, 0), (1, 0), (1, 1), (1, 2), (2, 2)],
}


def norm(cells):
    mx = min(x for x, y in cells); my = min(y for x, y in cells)
    return frozenset((x - mx, y - my) for x, y in cells)


def orbit(cells):
    out = set(); c = list(cells)
    for _ in range(2):
        for _ in range(4):
            c = [(-y, x) for x, y in c]; out.add(norm(c))
        c = [(-x, y) for x, y in c]
    return out


POS = {k: len(orbit(v)) for k, v in P.items()}
assert len({frozenset(norm(v)) for v in P.values()}) == 12 and sum(POS.values()) == 63, POS
assert len({min(map(lambda s: tuple(sorted(s)), orbit(v))) for v in P.values()}) == 12
TX = {
    "en": dict(t1="The twelve pentominoes", s1="Each piece with the number of different positions it can take on a grid (63 in total)", pos="positions", one="position",
               t2="How fast the polyomino families grow", s2="Number of shapes of each size when turning and flipping count as the same", names=["1 square", "2 (domino)", "3 (tromino)", "4 (tetromino)", "5 (pentomino)", "6 (hexomino)", "7 (heptomino)"]),
    "tr": dict(t1="On iki pentomino", s1="Her parça ve ızgarada alabileceği farklı konum sayısı (toplam 63)", pos="konum", one="konum",
               t2="Poliomino aileleri ne kadar hızlı büyür", s2="Döndürme ve çevirme aynı sayıldığında her boydaki şekil sayısı", names=["1 kare", "2 (domino)", "3 (tromino)", "4 (tetromino)", "5 (pentomino)", "6 (hexomino)", "7 (heptomino)"]),
    "es": dict(t1="Los doce pentominós", s1="Cada pieza con el número de posiciones distintas que puede tomar en una cuadrícula (63 en total)", pos="posiciones", one="posición",
               t2="Qué rápido crecen las familias de poliominós", s2="Número de formas de cada tamaño cuando girar y voltear cuentan como lo mismo", names=["1 cuadrado", "2 (dominó)", "3 (trominó)", "4 (tetrominó)", "5 (pentominó)", "6 (hexominó)", "7 (heptominó)"]),
    "pt": dict(t1="Os doze pentominós", s1="Cada peça com o número de posições diferentes que pode assumir numa grade (63 no total)", pos="posições", one="posição",
               t2="Quão rápido crescem as famílias de poliminós", s2="Número de formas de cada tamanho quando girar e virar contam como a mesma", names=["1 quadrado", "2 (dominó)", "3 (trominó)", "4 (tetrominó)", "5 (pentominó)", "6 (hexominó)", "7 (heptominó)"]),
}
COLS = [(66, 133, 244), (255, 140, 66), (30, 190, 150), (255, 196, 60), (240, 100, 120), (150, 120, 235)]
ORDER = "FILNPTUVWXYZ"


def fig_pieces(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t1"], font(38, "bold")); text(d, (60, 92), t["s1"], font(24), DIM)
    cw, ch, gx, gy = 170, 235, 12, 20; x0, y0 = 60, 150
    for n, k in enumerate(ORDER):
        r, c = divmod(n, 6); x = x0 + c * (cw + gx); y = y0 + r * (ch + gy); col = COLS[c]
        rrect(d, (x, y, x + cw, y + ch), 18, fill=PANEL, outline=LINE, width=2)
        text(d, (x + 18, y + 24), k, font(30, "bold"), col, "lm")
        cells = list(P[k]); w = max(a for a, b in cells) + 1; h = max(b for a, b in cells) + 1; u = 26
        ox = x + (cw - w * u) / 2; oy = y + 56 + (5 * u - h * u) / 2
        for a, b in cells:
            rrect(d, (ox + a * u + 1, oy + b * u + 1, ox + a * u + u - 1, oy + b * u + u - 1), 5, fill=col)
        text(d, (x + cw / 2, y + ch - 28), f"{POS[k]} " + (t["one"] if POS[k] == 1 else t["pos"]), font(22, "semi"), DIM, "mm")
    save(im, PID, "pieces", lang)


def fig_family(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t2"], font(38, "bold")); text(d, (60, 92), t["s2"], font(24), DIM)
    vals = [1, 1, 2, 5, 12, 35, 108]; mx = 720
    for i, (v, nm) in enumerate(zip(vals, t["names"])):
        y = 150 + i * 70; col = (255, 140, 66) if i == 4 else (66, 133, 244)
        text(d, (60, y + 26), nm, font(26, "bold" if i == 4 else "semi"), TEXT if i == 4 else DIM, "lm")
        w = max(8, mx * v / 108)
        rrect(d, (330, y + 4, 330 + w, y + 48), 10, fill=col)
        text(d, (330 + w + 14, y + 26), str(v), font(32, "bold"), col, "lm")
    save(im, PID, "family", lang)


for lg in TX:
    fig_pieces(lg); fig_family(lg)
print("tamam", POS)
