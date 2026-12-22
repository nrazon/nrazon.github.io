# -*- coding: utf-8 -*-
"""tombala_cards (K17) sekilleri: gercek uretecin verdigi ornek kart + sutun fazlalari. Kullanim: py -3 -X utf8 tools/blog_figs/tombala_cards.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from history_common import *

PID = "tombala_cards"
CARD = [[0, 0, 0, 37, 45, 0, 60, 74, 85], [1, 14, 23, 38, 0, 51, 0, 0, 0], [3, 0, 0, 0, 48, 55, 67, 0, 86]]  # tombala-arac.js tombalaStrip() ciktisi
SIZE = [9] + [10] * 7 + [11]
assert all(sum(1 for v in r if v) == 5 for r in CARD)
for c in range(9):
    vals = [r[c] for r in CARD if r[c]]
    lo, hi = (1, 9) if c == 0 else ((80, 90) if c == 8 else (c * 10, c * 10 + 9))
    assert 1 <= len(vals) <= 3 and all(lo <= v <= hi for v in vals) and vals == sorted(vals)
assert sum(s - 6 for s in SIZE) == 36
TX = {
 "en": dict(t="One card from the generator", s="3 rows, 9 columns, 5 numbers in every row, 1 to 3 per column", rng="range", t2="Where the 36 extra numbers come from", s2="Each card takes 1 number per column (9), then needs 6 extras: 6 cards × 6 = 36", e="extras"),
 "tr": dict(t="Üretecin verdiği bir kart", s="3 satır, 9 sütun, her satırda 5 sayı, sütun başına 1 ile 3", rng="aralık", t2="36 fazla sayı nereden geliyor", s2="Her kart her sütundan 1 sayı alır (9), sonra 6 fazla gerekir: 6 kart × 6 = 36", e="fazla"),
 "es": dict(t="Un cartón del generador", s="3 filas, 9 columnas, 5 números por fila, de 1 a 3 por columna", rng="rango", t2="De dónde salen los 36 números extra", s2="Cada cartón toma 1 número por columna (9) y necesita 6 más: 6 cartones × 6 = 36", e="extra"),
 "pt": dict(t="Uma cartela do gerador", s="3 linhas, 9 colunas, 5 números por linha, de 1 a 3 por coluna", rng="faixa", t2="De onde vêm os 36 números extras", s2="Cada cartela pega 1 número por coluna (9) e precisa de mais 6: 6 cartelas × 6 = 36", e="extras"),
}
RNG = ["1-9"] + [f"{c}0-{c}9" for c in range(1, 8)] + ["80-90"]


def fig_card(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 36), t["t"], font(36, "bold")); text(d, (60, 90), t["s"], font(21), DIM)
    w, h, x0, y0 = 118, 110, 72, 190
    for c in range(9):
        text(d, (x0 + c * w + w / 2 - 3, y0 - 28), RNG[c], font(21, "semi"), BLU, "mm")
        for r in range(3):
            v = CARD[r][c]; x, y = x0 + c * w, y0 + r * h
            rrect(d, (x, y, x + w - 6, y + h - 6), 12, fill=(243, 244, 250) if v else PANEL, outline=LINE, width=1)
            if v:
                text(d, (x + w / 2 - 3, y + h / 2 - 3), str(v), font(40, "bold"), BG, "mm")
    text(d, (600, 560), f"{t['rng']}: 1-9 · 10-19 · … · 80-90", font(24, "semi"), DIM, "mm")
    save(im, PID, "card", lang)


def fig_extra(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 36), t["t2"], font(36, "bold")); text(d, (60, 90), t["s2"], font(21), DIM)
    w = 118
    for c, size in enumerate(SIZE):
        x = 72 + c * w; base = 560
        six = base - 6 * 36; top = base - size * 36
        rrect(d, (x, six, x + w - 14, base), 6, fill=(48, 110, 190))
        rrect(d, (x, top, x + w - 14, six - 3), 6, fill=(30, 190, 150))
        text(d, (x + (w - 14) / 2, top - 22), f"+{size - 6}", font(30, "bold"), GRN, "mm")
        text(d, (x + (w - 14) / 2, base - 108), "6", font(30, "bold"), TEXT, "mm")
        text(d, (x + (w - 14) / 2, base + 30), RNG[c], font(20, "semi"), DIM, "mm")
    text(d, (600, 640), "3 + 7 × 4 + 5 = 36 " + t["e"], font(26, "bold"), GRN, "mm")
    save(im, PID, "extras", lang)


for lg in TX:
    fig_card(lg); fig_extra(lg)
print("tamam")
