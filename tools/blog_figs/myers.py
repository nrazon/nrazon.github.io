# -*- coding: utf-8 -*-
"""myers-diff-from-scratch (K112) sekilleri: duzenleme izgarasi + basa eklenen bos satir (ikisi de gercek motorun ciktisi). Kullanim: py -3 -X utf8 tools/blog_figs/myers.py"""
import json
import os
import subprocess
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

PID = "myers-diff-from-scratch"
A = ["apple", "banana", "cherry", "date"]
B = ["apple", "cherry", "date", "fig"]
A2 = ["alpha", "beta", "gamma"]
B2 = [""] + A2
JS = 'const D=require(process.argv[1]),x=JSON.parse(process.argv[2]);console.log(JSON.stringify(x.map(p=>D.diffLines(p[0].join("\\n"),p[1].join("\\n")).ops)))'
# pairChanges "chg" uretirse izgara yolu degisir; ham yol icin _diffSeq kullanilir
JS_RAW = ('const D=require(process.argv[1]),x=JSON.parse(process.argv[2]);const i=D._intern(x[0],x[1]);'
          'console.log(JSON.stringify(D._diffSeq(i[0],i[1]).ops))')
ENG = os.path.join(G, "devtools", "assets", "diff-engine.js")


def node(js, data):
    return json.loads(subprocess.run(["node", "-e", js, ENG, json.dumps(data)], capture_output=True, text=True, encoding="utf-8", check=True).stdout)


RAW = node(JS_RAW, [A, B])
BL = node(JS, [[A2, B2]])[0]
assert [o["t"] for o in RAW].count("eq") == 3 and [o["t"] for o in RAW].count("del") == 1 and [o["t"] for o in RAW].count("add") == 1
assert [o["t"] for o in BL] == ["add", "eq", "eq", "eq"]
RED, GRN, BLU = (240, 82, 82), (30, 190, 150), (110, 168, 255)
TX = {
    "en": dict(t1="The edit grid", s1="Old text along the top, new text down the side", eq="diagonal: equal line", de="right: delete a line", ad="down: insert a line", res="2 edits, 3 lines unchanged", t2="An empty line added at the top", s2="Only that line is marked; the rest stays unchanged", old="Before", new="After", empty="(empty line)"),
    "tr": dict(t1="Düzenleme ızgarası", s1="Eski metin üstte, yeni metin yanda", eq="çapraz: eşit satır", de="sağa: satır silinir", ad="aşağı: satır eklenir", res="2 düzenleme, 3 satır değişmedi", t2="En başa eklenen boş satır", s2="Yalnız o satır işaretlenir; kalanı değişmez", old="Önce", new="Sonra", empty="(boş satır)"),
    "es": dict(t1="La cuadrícula de edición", s1="Texto antiguo arriba, texto nuevo al costado", eq="diagonal: línea igual", de="derecha: borrar línea", ad="abajo: insertar línea", res="2 cambios, 3 líneas sin cambios", t2="Una línea vacía añadida al principio", s2="Solo se marca esa línea; el resto no cambia", old="Antes", new="Después", empty="(línea vacía)"),
    "pt": dict(t1="A grade de edição", s1="Texto antigo em cima, texto novo ao lado", eq="diagonal: linha igual", de="direita: apagar linha", ad="baixo: inserir linha", res="2 edições, 3 linhas sem mudança", t2="Uma linha vazia adicionada no começo", s2="Só essa linha é marcada; o resto não muda", old="Antes", new="Depois", empty="(linha vazia)"),
}


def fig_grid(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 36), t["t1"], font(38, "bold")); text(d, (60, 92), t["s1"], font(22), DIM)
    x0, y0, cw, ch = 210, 200, 120, 100
    for i in range(len(A) + 1):
        d.line([((x0 + i * cw) * S, y0 * S), ((x0 + i * cw) * S, (y0 + len(B) * ch) * S)], fill=LINE, width=S)
    for j in range(len(B) + 1):
        d.line([(x0 * S, (y0 + j * ch) * S), ((x0 + len(A) * cw) * S, (y0 + j * ch) * S)], fill=LINE, width=S)
    for i, a in enumerate(A):
        text(d, (x0 + i * cw + cw / 2, y0 - 26), a, font(22, "semi"), TEXT, "mm")
    for j, b in enumerate(B):
        text(d, (x0 - 16, y0 + j * ch + ch / 2), b, font(22, "semi"), TEXT, "rm")
    px = py = 0
    for o in RAW:
        nx, ny = px + (o["t"] in ("eq", "del")), py + (o["t"] in ("eq", "add"))
        col = {"eq": GRN, "del": RED, "add": BLU}[o["t"]]
        d.line([((x0 + px * cw) * S, (y0 + py * ch) * S), ((x0 + nx * cw) * S, (y0 + ny * ch) * S)], fill=col, width=9 * S)
        px, py = nx, ny
    d.ellipse([(x0 - 9) * S, (y0 - 9) * S, (x0 + 9) * S, (y0 + 9) * S], fill=TEXT)
    d.ellipse([(x0 + px * cw - 9) * S, (y0 + py * ch - 9) * S, (x0 + px * cw + 9) * S, (y0 + py * ch + 9) * S], fill=TEXT)
    for k, (col, key) in enumerate(((GRN, "eq"), (RED, "de"), (BLU, "ad"))):
        y = 260 + k * 70
        d.line([(740 * S, y * S), (790 * S, y * S)], fill=col, width=9 * S)
        text(d, (806, y), t[key], font(23), TEXT, "lm")
    text(d, (740, 500), t["res"], font(26, "bold"), GRN, "lm")
    save(im, PID, "grid", lang)


def fig_blank(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 36), t["t2"], font(38, "bold")); text(d, (60, 92), t["s2"], font(22), DIM)
    for k, (title, lines) in enumerate(((t["old"], A2), (t["new"], B2))):
        x = 80 + k * 560
        text(d, (x, 170), title, font(28, "bold"), DIM, "lm")
        for i, s in enumerate(lines):
            add = k == 1 and BL[i]["t"] == "add"
            y = (270 if k == 0 else 190) + i * 80 + (30 if k == 0 else 30)
            rrect(d, (x, y, x + 480, y + 66), 12, fill=(28, 74, 66) if add else PANEL, outline=GRN if add else LINE, width=3 if add else 1)
            text(d, (x + 24, y + 33), ("+ " + t["empty"]) if add else s, font(28, "semi"), GRN if add else TEXT, "lm")
    save(im, PID, "blank-line", lang)


for lg in TX:
    fig_grid(lg); fig_blank(lg)
print("tamam")
