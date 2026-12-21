# -*- coding: utf-8 -*-
"""uuid-v4-vs-v7-read-time-from-guid (K100) sekilleri: v7 dizilimi + ToByteArray sirasi. Kullanim: py -3 -X utf8 tools/blog_figs/uuid_v4_v7.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

PID = "uuid-v4-vs-v7-read-time-from-guid"
TX = {
    "en": dict(t1="Where the time hides in a UUID v7", s1="01a26ebc-d9c0-7a3f-8c21-5d0e9b4a1f67 (the example in the article)", seg=["48 bits: Unix time in ms", "version", "rand_a", "variant", "62 bits random (rand_b)"], dec="01a26ebcd9c0 (hex) = 1797154200000 ms = 2026-12-13 09:30:00 UTC", bits="bits",
               t2="Text order vs. ToByteArray() order", s2="The first three groups are reversed in the byte array (the last two keep their order)", a="ToString()", b="ToByteArray()", g=["group 1", "group 2", "group 3", "group 4 and 5"], fix="Fix: ToByteArray(bigEndian: true) on .NET 8+, or slice the text"),
    "tr": dict(t1="UUID v7'de zaman nerede saklanır", s1="01a26ebc-d9c0-7a3f-8c21-5d0e9b4a1f67 (yazıdaki örnek)", seg=["48 bit: ms cinsinden Unix zamanı", "sürüm", "rand_a", "varyant", "62 bit rastgele (rand_b)"], dec="01a26ebcd9c0 (onaltılık) = 1797154200000 ms = 2026-12-13 09:30:00 UTC", bits="bit",
               t2="Metin sırası ve ToByteArray() sırası", s2="İlk üç grup bayt dizisinde ters çevrilir (son iki grup sırasını korur)", a="ToString()", b="ToByteArray()", g=["grup 1", "grup 2", "grup 3", "grup 4 ve 5"], fix="Çözüm: .NET 8+ için ToByteArray(bigEndian: true) ya da metni dilimle"),
    "es": dict(t1="Dónde se esconde la hora en un UUID v7", s1="01a26ebc-d9c0-7a3f-8c21-5d0e9b4a1f67 (el ejemplo del artículo)", seg=["48 bits: tiempo Unix en ms", "versión", "rand_a", "variante", "62 bits aleatorios (rand_b)"], dec="01a26ebcd9c0 (hex) = 1797154200000 ms = 2026-12-13 09:30:00 UTC", bits="bits",
               t2="Orden del texto frente a ToByteArray()", s2="Los tres primeros grupos se invierten en el arreglo de bytes (los dos últimos conservan el orden)", a="ToString()", b="ToByteArray()", g=["grupo 1", "grupo 2", "grupo 3", "grupos 4 y 5"], fix="Solución: ToByteArray(bigEndian: true) en .NET 8+, o cortar el texto"),
    "pt": dict(t1="Onde fica a hora em um UUID v7", s1="01a26ebc-d9c0-7a3f-8c21-5d0e9b4a1f67 (o exemplo do artigo)", seg=["48 bits: tempo Unix em ms", "versão", "rand_a", "variante", "62 bits aleatórios (rand_b)"], dec="01a26ebcd9c0 (hex) = 1797154200000 ms = 2026-12-13 09:30:00 UTC", bits="bits",
               t2="Ordem do texto e de ToByteArray()", s2="Os três primeiros grupos são invertidos no array de bytes (os dois últimos mantêm a ordem)", a="ToString()", b="ToByteArray()", g=["grupo 1", "grupo 2", "grupo 3", "grupos 4 e 5"], fix="Solução: ToByteArray(bigEndian: true) no .NET 8+, ou fatiar o texto"),
}
C = [(66, 133, 244), (255, 140, 66), (30, 190, 150), (255, 196, 60), (150, 120, 235)]


def fig_layout(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t1"], font(38, "bold")); text(d, (60, 92), t["s1"], font(26, "semi"), DIM)
    # bit genisliklerine gore: 48,4,12,2,62 ; kucukler icin en az genislik
    bits = [48, 4, 12, 2, 62]; mins = [0, 70, 120, 70, 0]
    avail = 1080 - sum(mins); tot = sum(b for b, m in zip(bits, mins) if m == 0)
    ws = [(avail * b / tot if m == 0 else m) for b, m in zip(bits, mins)]
    k = 1080 / sum(ws); ws = [w * k for w in ws]
    x = 60; y0, y1 = 230, 330
    for i, w in enumerate(ws):
        rrect(d, (x, y0, x + w - 4, y1), 12, fill=C[i])
        text(d, (x + (w - 4) / 2, (y0 + y1) / 2), f"{bits[i]}", font(34, "bold"), (12, 18, 40), "mm")
        lab = t["seg"][i]
        yy = 360 if i % 2 == 0 else 420
        d.line([((x + w / 2) * S, y1 * S), ((x + w / 2) * S, (yy - 6) * S)], fill=C[i], width=2 * S)
        text(d, (min(max(x + w / 2, 200), 1000), yy + 12), lab, font(24, "semi"), C[i], "mm")
        x += w
    rrect(d, (60, 520, 1140, 600), 18, fill=PANEL, outline=C[0], width=3)
    text(d, (600, 560), t["dec"], font(30, "bold"), TEXT, "mm")
    save(im, PID, "layout", lang)


def fig_order(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t2"], font(38, "bold")); text(d, (60, 92), t["s2"], font(24), DIM)
    txt = [["01", "a2", "6e", "bc"], ["d9", "c0"], ["7a", "3f"], ["8c", "21", "5d", "0e", "9b", "4a", "1f", "67"]]
    arr = [["bc", "6e", "a2", "01"], ["c0", "d9"], ["3f", "7a"], ["8c", "21", "5d", "0e", "9b", "4a", "1f", "67"]]
    cw = 62
    for row, (lab, data) in enumerate(((t["a"], txt), (t["b"], arr))):
        y = 190 + row * 190
        text(d, (60, y - 28), lab, font(28, "bold"), TEXT, "lm")
        x = 60
        for gi, g in enumerate(data):
            for bi, b in enumerate(g):
                rrect(d, (x, y, x + cw - 6, y + 70), 10, fill=PANEL, outline=C[gi] if gi < 3 else DIM, width=3)
                text(d, (x + (cw - 6) / 2, y + 35), b.upper(), font(26, "bold"), C[gi] if gi < 3 else DIM, "mm")
                x += cw
            x += 14
    d.line([(60 * S, 332 * S), (1140 * S, 332 * S)], fill=LINE, width=2 * S)
    rrect(d, (60, 530, 1140, 600), 16, fill=PANEL, outline=C[2], width=3)
    text(d, (600, 565), t["fix"], font(28, "bold"), C[2], "mm")
    save(im, PID, "order", lang)


for lg in TX:
    fig_layout(lg); fig_order(lg)
print("tamam")
