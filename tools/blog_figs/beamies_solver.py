# -*- coding: utf-8 -*-
"""beamies-solver-difficulty-curve (K62) sekilleri. Sayilar Beamies/app/src/main/assets/levels.txt'den; hedef par formulu Generator.parTarget ile ayni.
Ekran: Beamies/market_assets/screenshots/<dil>/03-devriye.png (bolum 33). Kullanim: py -3 -X utf8 tools/blog_figs/beamies_solver.py"""
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

PID = "beamies-solver-difficulty-curve"
APP = os.path.join(os.path.dirname(G), "Beamies")
LINES = open(os.path.join(APP, "app", "src", "main", "assets", "levels.txt")).read().split()


def par(line):
    g = re.findall(r"(\d+)[UDLR]", line.split("#")[9])
    return sum(1 for i, x in enumerate(g) if i == 0 or g[i - 1] != x)


def target(i):
    r = (i - 1) // 10
    m = [.5, .6, .8, .95, 1.1, .5, 1, 1.25, 1.5, 2.0][(i - 1) % 10]
    return max(1, int((3 + 21 * (r / 39) ** .85) * m + .5))


P = [par(x) for x in LINES]
T = [target(i) for i in range(1, 401)]
assert len(P) == 400 and sum(p >= t for p, t in zip(P, T)) == 317 and sum(p < .8 * t for p, t in zip(P, T)) == 58 and (P[399], T[399]) == (21, 48)
GREEN, DIMCELL = (48, 208, 124), (52, 60, 102)

TX = {
    "en": dict(t="Level 1: eight steps, one drag", s="The same gate moves all the way, so the whole route counts as a single move (par 1)", start="Start", after="step", end="All 6 aliens home",
               h="Difficulty by region: target and delivered", hs="Average par of the ten levels in each of the 40 regions", tg="target", got="delivered", x="region"),
    "tr": dict(t="1. bölüm: sekiz adım, tek sürükleme", s="Baştan sona aynı kapı hareket ediyor; bu yüzden bütün yol tek hamle sayılır (par 1)", start="Başlangıç", after="adım", end="6 uzaylı da evde",
               h="Bölgelere göre zorluk: hedef ve sonuç", hs="40 bölgenin her birindeki on bölümün ortalama par'ı", tg="hedef", got="gerçekleşen", x="bölge"),
    "es": dict(t="Nivel 1: ocho pasos, un arrastre", s="Se mueve el mismo portal todo el tiempo, así que todo el recorrido cuenta como una jugada (par 1)", start="Inicio", after="paso", end="Los 6 alienígenas en casa",
               h="Dificultad por región: objetivo y resultado", hs="Par medio de los diez niveles de cada una de las 40 regiones", tg="objetivo", got="logrado", x="región"),
    "pt": dict(t="Nível 1: oito passos, um arrasto", s="O mesmo portal se move o tempo todo, então o caminho inteiro conta como uma jogada (par 1)", start="Início", after="passo", end="Os 6 alienígenas em casa",
               h="Dificuldade por região: meta e resultado", hs="Par médio dos dez níveis de cada uma das 40 regiões", tg="meta", got="obtido", x="região"),
}


def frames():
    f = LINES[0].split("#")
    assert f[0] == "4,4" and f[1] == "-"
    aliens = {int(x.split(".")[0]) for x in f[4].split(",")}
    pos = int(f[3]); out = [(pos, set(aliens), "")]
    for g, d in re.findall(r"(\d+)([UDLR])", f[9]):
        pos += {"U": -4, "D": 4, "L": -1, "R": 1}[d]
        aliens -= {pos, pos + 1, pos + 4, pos + 5}
        out.append((pos, set(aliens), d))
    assert len(out) == 9 and not out[-1][1]
    return out


def fig_drag(lang):
    t = TX[lang]; im, d = canvas(); fr = frames()
    text(d, (40, 26), t["t"], font(32, "bold")); text(d, (40, 70), t["s"], font(20), DIM)
    pw, ph, u = 224, 268, 46
    for k, (pos, al, mv) in enumerate(fr):
        r, c = divmod(k, 5); x = 30 + c * (pw + 5); y = 110 + r * (ph + 8)
        rrect(d, (x, y, x + pw, y + ph), 14, fill=PANEL, outline=LINE, width=2)
        title = t["start"] if k == 0 else f"{t['after']} {k} " + {"U": "↑", "D": "↓", "L": "←", "R": "→"}[mv]
        text(d, (x + pw / 2, y + 26), title, font(21, "bold"), TEXT, "mm")
        bx, by = x + (pw - 4 * u) / 2, y + 56
        for cell in range(16):
            cr, cc = divmod(cell, 4)
            rrect(d, (bx + cc * u + 2, by + cr * u + 2, bx + (cc + 1) * u - 2, by + (cr + 1) * u - 2), 7, fill=DIMCELL)
        gr, gc = divmod(pos, 4)
        rrect(d, (bx + gc * u, by + gr * u, bx + (gc + 2) * u, by + (gr + 2) * u), 10, fill=(30, 120, 90), outline=GREEN, width=3)
        for a in al:
            cr, cc = divmod(a, 4); cx, cy = bx + cc * u + u / 2, by + cr * u + u / 2
            d.ellipse([(cx - 15) * S, (cy - 13) * S, (cx + 15) * S, (cy + 15) * S], fill=GREEN)
            for ex in (-6, 6):
                d.ellipse([(cx + ex - 4) * S, (cy - 5) * S, (cx + ex + 4) * S, (cy + 3) * S], fill=(255, 255, 255))
                d.ellipse([(cx + ex - 2) * S, (cy - 3) * S, (cx + ex + 2) * S, (cy + 1) * S], fill=(20, 24, 45))
        text(d, (x + pw / 2, y + ph - 18), f"{6 - len(al)} / 6", font(18), DIM, "mm")
    text(d, (30 + 4 * (pw + 5) + pw / 2, 110 + ph + 8 + ph / 2), t["end"], font(17, "bold"), GREEN, "mm")
    save(im, PID, "drag", lang)


def fig_curve(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 36), t["h"], font(36, "bold")); text(d, (60, 86), t["hs"], font(23), DIM)
    tg = [sum(T[i:i + 10]) / 10 for i in range(0, 400, 10)]
    got = [sum(P[i:i + 10]) / 10 for i in range(0, 400, 10)]
    x0, x1, y0, y1 = 100, 1150, 160, 590
    top = 30
    assert max(tg + got) <= top, max(tg + got)
    X = lambda i: x0 + i * (x1 - x0) / 39; Y = lambda v: y1 - v / top * (y1 - y0)
    for v in range(0, top + 1, 5):
        d.line([x0 * S, Y(v) * S, x1 * S, Y(v) * S], fill=LINE, width=S)
        text(d, (x0 - 14, Y(v)), str(v), font(19), DIM, "rm")
    for i in (0, 9, 19, 29, 39):
        text(d, (X(i), y1 + 24), str(i + 1), font(19), DIM, "mm")
    text(d, (x1, y1 + 56), t["x"], font(19), DIM, "rm")
    for data, col in ((tg, (255, 196, 60)), (got, (96, 150, 245))):
        pts = [(X(i) * S, Y(v) * S) for i, v in enumerate(data)]
        d.line(pts, fill=col, width=4 * S, joint="curve")
        for px, py in pts:
            d.ellipse([px - 5 * S, py - 5 * S, px + 5 * S, py + 5 * S], fill=col)
    for i, (lab, col) in enumerate(((t["tg"], (255, 196, 60)), (t["got"], (96, 150, 245)))):
        rrect(d, (130, 180 + i * 38, 158, 188 + i * 38), 3, fill=col)
        text(d, (170, 184 + i * 38), lab, font(22), TEXT, "lm")
    save(im, PID, "curve", lang)


def shot(lang):
    im = Image.open(os.path.join(APP, "market_assets", "screenshots", lang, "03-devriye.png")).convert("RGB")
    assert im.size == (1080, 2340)
    im.crop((0, 110, 1080, 1630)).resize((420, 591), Image.LANCZOS).save(os.path.join(G, "blog", "img", PID, f"level33.{lang}.webp"), "WEBP", quality=88, method=6)


if __name__ == "__main__":
    for lang in TX:
        fig_drag(lang); fig_curve(lang); shot(lang)
    rows = []
    for i in range(0, 400, 50):
        p, tt = P[i:i + 50], T[i:i + 50]
        rows.append((f"{i + 1}-{i + 50}", round(sum(tt) / 50, 1), round(sum(p) / 50, 1), sum(a >= b for a, b in zip(p, tt)), sum(a < .8 * b for a, b in zip(p, tt))))
    print(rows)
