# -*- coding: utf-8 -*-
"""json-editor-freeze-regex-culprit (K92) sekilleri: once/sonra olcumu + buyuk metin korumalari. Kullanim: py -3 -X utf8 tools/blog_figs/json_regex_freeze.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

PID = "json-editor-freeze-regex-culprit"
TX = {
    "en": dict(t1="Before and after replacing one regex", s1="Test input: a 13 MB JSON file", m=["Longest single freeze", "Total time"], b="Before", a="After",
               t2="Three guards for big text", s2="The full text always stays in memory; only what the editor draws is limited", q=["Any line of 200,000+ characters?", "More than 2,000,000 characters?"], y="yes", n="no",
               r1="Input editor: first 3,000 characters, output: first 100,000, with a banner", r2="First 20,000 lines and the total line count", r3="Show everything as usual", keep="Copy and download always use the full text"),
    "tr": dict(t1="Tek bir düzenli ifadeyi değiştirmeden önce ve sonra", s1="Test girdisi: 13 MB'lık JSON dosyası", m=["En uzun tek donma", "Toplam süre"], b="Önce", a="Sonra",
               t2="Büyük metin için üç koruma", s2="Metnin tamamı hep bellekte kalır; yalnız editörün çizdiği sınırlanır", q=["200.000+ karakterlik satır var mı?", "2.000.000 karakterden uzun mu?"], y="evet", n="hayır",
               r1="Girdi editörü: ilk 3.000 karakter, çıktı: ilk 100.000, bir bantla", r2="İlk 20.000 satır ve toplam satır sayısı", r3="Her şey her zamanki gibi gösterilir", keep="Kopyala ve indir her zaman metnin tamamını kullanır"),
    "es": dict(t1="Antes y después de cambiar una sola regex", s1="Entrada de prueba: un archivo JSON de 13 MB", m=["Congelación única más larga", "Tiempo total"], b="Antes", a="Después",
               t2="Tres protecciones para texto grande", s2="El texto completo siempre queda en memoria; solo se limita lo que dibuja el editor", q=["¿Alguna línea de 200.000+ caracteres?", "¿Más de 2.000.000 de caracteres?"], y="sí", n="no",
               r1="Editor de entrada: primeros 3.000 caracteres, salida: primeros 100.000, con un aviso", r2="Primeras 20.000 líneas y el total de líneas", r3="Se muestra todo como siempre", keep="Copiar y descargar usan siempre el texto completo"),
    "pt": dict(t1="Antes e depois de trocar uma única regex", s1="Entrada de teste: um arquivo JSON de 13 MB", m=["Maior travamento isolado", "Tempo total"], b="Antes", a="Depois",
               t2="Três proteções para texto grande", s2="O texto completo sempre fica na memória; só o que o editor desenha é limitado", q=["Alguma linha de 200.000+ caracteres?", "Mais de 2.000.000 de caracteres?"], y="sim", n="não",
               r1="Editor de entrada: primeiros 3.000 caracteres, saída: primeiros 100.000, com um aviso", r2="Primeiras 20.000 linhas e o total de linhas", r3="Mostra tudo como de costume", keep="Copiar e baixar usam sempre o texto completo"),
}
RED, GRN, BLU, YEL, ORG = (240, 82, 82), (30, 190, 150), (66, 133, 244), (255, 196, 60), (255, 140, 66)


def fig_ba(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t1"], font(38, "bold")); text(d, (60, 92), t["s1"], font(24), DIM)
    data = [(1754, 82, "ms", "1754 ms", "82 ms"), (2.9, 0.9, "s", "2.9 s" if lang == "en" else "2,9 s", "0.9 s" if lang == "en" else "0,9 s")]
    for i, (b, a, u, bl, al) in enumerate(data):
        y = 170 + i * 220; mx = 760
        text(d, (60, y), t["m"][i], font(30, "bold"), TEXT, "lm")
        for j, (v, lab, col, nm) in enumerate(((b, bl, RED, t["b"]), (a, al, GRN, t["a"]))):
            yy = y + 30 + j * 66
            text(d, (60, yy + 26), nm, font(24, "semi"), DIM, "lm")
            w = max(10, mx * v / b)
            rrect(d, (200, yy, 200 + w, yy + 52), 12, fill=col)
            text(d, (200 + w + 16, yy + 26), lab, font(32, "bold"), col, "lm")
    save(im, PID, "beforeafter", lang)


def box(d, x0, y0, x1, y1, col):
    rrect(d, (x0, y0, x1, y1), 14, fill=PANEL, outline=col, width=3)


def fig_guards(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t2"], font(38, "bold")); text(d, (60, 92), t["s2"], font(24), DIM)
    # q1 -> yes -> r1 ; no -> q2 -> yes -> r2 ; no -> r3
    for (yc, qq) in ((205, t["q"][0]), (385, t["q"][1])):
        box(d, 60, yc - 45, 400, yc + 45, YEL)
        ls = wrap(d, qq, font(23, "bold"), 300)
        for k, ln in enumerate(ls): text(d, (230, yc - 15 * (len(ls) - 1) + k * 30), ln, font(23, "bold"), TEXT, "mm")
    for (x, y0, y1, lab) in ((230, 250, 340, t["n"]),):
        d.line([(x * S, y0 * S), (x * S, y1 * S)], fill=DIM, width=3 * S); text(d, (x + 14, (y0 + y1) / 2), lab, font(22, "semi"), DIM, "lm")
    d.line([(230 * S, 430 * S), (230 * S, 520 * S)], fill=DIM, width=3 * S); text(d, (244, 475), t["n"], font(22, "semi"), DIM, "lm")
    for y, r, col, yy in ((205, t["r1"], RED, 205), (385, t["r2"], ORG, 385), (565, t["r3"], GRN, 565)):
        if y != 565:
            d.line([(400 * S, y * S), (520 * S, y * S)], fill=DIM, width=3 * S); text(d, (460, y - 22), t["y"], font(22, "semi"), DIM, "mm")
        else:
            d.line([(230 * S, 520 * S), (230 * S, 540 * S)], fill=DIM, width=3 * S); d.line([(230 * S, 565 * S), (520 * S, 565 * S)], fill=DIM, width=3 * S)
        box(d, 520, y - 45, 1140, y + 45, col)
        for k, ln in enumerate(wrap(d, r, font(25, "bold"), 560)): text(d, (540, y - 14 * (len(wrap(d, r, font(25, "bold"), 560)) - 1) + k * 30), ln, font(25, "bold"), TEXT, "lm")
    text(d, (60, 628), t["keep"], font(24, "semi"), GRN, "lm")
    save(im, PID, "guards", lang)


for lg in TX:
    fig_ba(lg); fig_guards(lg)
print("tamam")
