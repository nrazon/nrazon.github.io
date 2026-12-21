# -*- coding: utf-8 -*-
"""json-parse-big-numbers-strict-parser (K97) sekilleri: sayiyi metin tutmak + hata konumu. Kullanim: py -3 -X utf8 tools/blog_figs/json_big_numbers.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

PID = "json-parse-big-numbers-strict-parser"
TX = {
    "en": dict(t1="Round trip: what happens to a long number", s1="Same input, two paths (Node 22)", a="JSON.parse then JSON.stringify", a1="text", a2="64-bit float", a3="text again", b="Strict parser that keeps the text", b1="text", b2="checked against the JSON grammar", b3="same text", bad="digits changed", ok="identical",
               t2="Error positions: line and column, one-based", s2="One error object with a code and a position, the same in every browser", l1="trailing comma in an object", l2="trailing comma in an array", l3="CRLF counts as one line break", col="column", line="line"),
    "tr": dict(t1="Gidiş dönüş: uzun bir sayıya ne olur", s1="Aynı girdi, iki yol (Node 22)", a="JSON.parse sonra JSON.stringify", a1="metin", a2="64 bit kayan nokta", a3="yine metin", b="Metni koruyan katı ayrıştırıcı", b1="metin", b2="JSON dilbilgisine göre denetlenir", b3="aynı metin", bad="rakamlar değişti", ok="aynı",
               t2="Hata konumları: satır ve sütun, birden başlar", s2="Kod ve konum taşıyan tek hata nesnesi, her tarayıcıda aynı", l1="nesnede sondaki virgül", l2="dizide sondaki virgül", l3="CRLF tek satır sonu sayılır", col="sütun", line="satır"),
    "es": dict(t1="Ida y vuelta: qué pasa con un número largo", s1="La misma entrada, dos caminos (Node 22)", a="JSON.parse y luego JSON.stringify", a1="texto", a2="float de 64 bits", a3="texto otra vez", b="Parser estricto que conserva el texto", b1="texto", b2="comprobado con la gramática JSON", b3="el mismo texto", bad="los dígitos cambiaron", ok="idéntico",
               t2="Posiciones de error: línea y columna, desde uno", s2="Un solo objeto de error con código y posición, igual en todos los navegadores", l1="coma final en un objeto", l2="coma final en un arreglo", l3="CRLF cuenta como un salto de línea", col="columna", line="línea"),
    "pt": dict(t1="Ida e volta: o que acontece com um número longo", s1="A mesma entrada, dois caminhos (Node 22)", a="JSON.parse e depois JSON.stringify", a1="texto", a2="float de 64 bits", a3="texto de novo", b="Parser estrito que mantém o texto", b1="texto", b2="verificado pela gramática JSON", b3="o mesmo texto", bad="os dígitos mudaram", ok="idêntico",
               t2="Posições de erro: linha e coluna, a partir de um", s2="Um único objeto de erro com código e posição, igual em todos os navegadores", l1="vírgula final em um objeto", l2="vírgula final em um array", l3="CRLF conta como uma quebra de linha", col="coluna", line="linha"),
}
BLU, ORG, GRN, YEL, RED = (66, 133, 244), (255, 140, 66), (30, 190, 150), (255, 196, 60), (240, 82, 82)


def flow(d, y, title, steps, vin, vout, ok, lab, col):
    text(d, (60, y), title, font(28, "bold"), TEXT, "lm")
    xs = [60, 440, 820]; w = 320
    for i, (x, s) in enumerate(zip(xs, steps)):
        rrect(d, (x, y + 30, x + w, y + 150), 16, fill=PANEL, outline=col if i == 2 else LINE, width=3)
        text(d, (x + w / 2, y + 62), s, font(18 if len(s) > 28 else (20 if len(s) > 22 else 22), "semi"), DIM, "mm")
        val = vin if i < 2 and not (i == 1 and not ok) else vout
        if i == 1 and not ok: val = "12345678901234567000?" if False else "1.2345678901234567e19"
        if i == 1 and ok: val = "12345678901234567890"
        if i == 2: val = vout
        text(d, (x + w / 2, y + 112), val, font(22 if len(val) > 20 else 26, "bold"), (RED if (i == 2 and not ok) else TEXT), "mm")
        if i < 2:
            d.line([((x + w + 8) * S, (y + 90) * S), ((xs[i + 1] - 8) * S, (y + 90) * S)], fill=DIM, width=3 * S)
            d.polygon([((xs[i + 1] - 22) * S, (y + 80) * S), ((xs[i + 1] - 6) * S, (y + 90) * S), ((xs[i + 1] - 22) * S, (y + 100) * S)], fill=DIM)
    text(d, (xs[2] + w / 2, y + 170), lab, font(24, "bold"), col, "mm")


def fig_round(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t1"], font(38, "bold")); text(d, (60, 92), t["s1"], font(24), DIM)
    flow(d, 160, t["a"], [t["a1"], t["a2"], t["a3"]], "12345678901234567890", "12345678901234567000", False, t["bad"], RED)
    flow(d, 400, t["b"], [t["b1"], t["b2"], t["b3"]], "12345678901234567890", "12345678901234567890", True, t["ok"], GRN)
    save(im, PID, "roundtrip", lang)


def fig_pos(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t2"], font(38, "bold")); text(d, (60, 92), t["s2"], font(24), DIM)
    mono = font(44, "bold")
    cases = [('{"a":1,}', 8, t["l1"], 1), ("[1,2,]", 6, t["l2"], 1)]
    cw = 40
    for r, (src, col, lab, line) in enumerate(cases):
        y = 170 + r * 150
        text(d, (60, y), lab, font(24, "semi"), DIM, "lm")
        for i, ch in enumerate(src):
            x = 60 + i * cw; hit = (i + 1) == col
            rrect(d, (x, y + 24, x + cw - 4, y + 84), 8, fill=PANEL, outline=RED if hit else LINE, width=3 if hit else 1)
            text(d, (x + cw / 2 - 2, y + 54), ch, mono, RED if hit else TEXT, "mm")
        text(d, (60 + len(src) * cw + 30, y + 54), f"{t['line']} {line}, {t['col']} {col}", font(30, "bold"), RED, "lm")
    y = 470
    text(d, (60, y), t["l3"], font(24, "semi"), DIM, "lm")
    rows = ["[", "1,", "]"]
    for i, r_ in enumerate(("[\\r\\n", "1,\\r\\n", "]")):
        yy = y + 30 + i * 36
        text(d, (60, yy + 14), str(i + 1), font(22, "semi"), DIM, "lm"); text(d, (110, yy + 14), r_, font(28, "bold"), TEXT, "lm")
    text(d, (420, y + 30 + 2 * 36 + 14), f"{t['line']} 3, {t['col']} 1", font(30, "bold"), RED, "lm")
    save(im, PID, "position", lang)


for lg in TX:
    fig_round(lg); fig_pos(lg)
print("tamam")
