# -*- coding: utf-8 -*-
"""golf-par-bot-126-holes (K88) sekilleri. Delikler ve par: Holelings/shared/.../golf/HoleData.kt; atis izgarasi: Bot.kt (180 yon + 7 ek yon, 7 guc, 4 baslangic evresi).
Ekran: Holelings/market_assets/screenshots/<dil>/02_aim.png. Kullanim: py -3 -X utf8 tools/blog_figs/golf_par_bot.py"""
import collections
import math
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

PID = "golf-par-bot-126-holes"
APP = os.path.join(os.path.dirname(G), "Holelings")
SRC = open(os.path.join(APP, "shared", "src", "commonMain", "kotlin", "com", "holelings", "nesimapps", "golf", "HoleData.kt"), encoding="utf-8").read()
E = {n: (int(p), t) for n, p, t in re.findall(r'Entry\("(w\d\dh\d\d)", (\d+), """(.*?)"""', SRC, re.S)}
assert len(E) == 126
AVG = [sum(E[f"w{w:02d}h{h:02d}"][0] for h in range(1, 10)) / 9 for w in range(1, 15)]
TIER = [(1, 5), (6, 10), (11, 14)]


def tier(a, b):
    v = [E[f"w{w:02d}h{h:02d}"][0] for w in range(a, b + 1) for h in range(1, 10)]
    c = collections.Counter(v)
    return len(v), round(sum(v) / len(v), 2), c[1], c[2], c[3], c[4] + c[5]


assert [tier(*t)[1] for t in TIER] == [2.16, 2.64, 2.86] and [round(AVG[i], 2) for i in (9, 12, 13)] == [2.33, 2.78, 2.33]
BOT = open(os.path.join(APP, "shared", "src", "commonMain", "kotlin", "com", "holelings", "nesimapps", "golf", "Bot.kt"), encoding="utf-8").read()
assert "doubleArrayOf(0.22, 0.34, 0.46, 0.58, 0.72, 0.86, 1.0)" in BOT and "doubleArrayOf(0.0, 0.7, 1.4, 2.1)" in BOT
YEL, BLUE2, GRASS = (255, 196, 60), (96, 150, 245), (62, 128, 86)

TX = {
    "en": dict(t="What the bot tries from one spot", s="Course 1, hole 7: a wall layout from the game, with the shot directions around the tee", d="directions", d2="180 every 2 degrees + 7 near the cup line", p="power levels", q="shots from each resting spot", m="4 start times on holes with moving parts", tee="tee", cup="cup",
               h="Average par of the 14 courses", hs="Nine holes each; the three colors are the tiers the test compares", tg=["courses 1-5", "courses 6-10", "courses 11-14"], x="course"),
    "tr": dict(t="Botun tek noktadan denedikleri", s="1. parkur, 7. delik: oyundaki duvar düzeni ve başlangıç noktasından atış yönleri", d="yön", d2="2 derecede bir 180 + delik doğrultusunda 7", p="güç kademesi", q="atış, her durma noktasından", m="hareketli delikte 4 başlangıç anı", tee="başlangıç", cup="delik",
               h="14 parkurun ortalama par'ı", hs="Her parkur dokuz delik; üç renk testin karşılaştırdığı kademeler", tg=["1-5. parkurlar", "6-10. parkurlar", "11-14. parkurlar"], x="parkur"),
    "es": dict(t="Lo que prueba el bot desde un punto", s="Recorrido 1, hoyo 7: un trazado de muros del juego, con las direcciones de tiro desde la salida", d="direcciones", d2="180 cada 2 grados + 7 junto a la línea al hoyo", p="niveles de fuerza", q="tiros desde cada punto de reposo", m="4 momentos de salida si hay piezas móviles", tee="salida", cup="hoyo",
               h="Par medio de los 14 recorridos", hs="Nueve hoyos cada uno; los tres colores son los grupos que compara la prueba", tg=["recorridos 1-5", "recorridos 6-10", "recorridos 11-14"], x="recorrido"),
    "pt": dict(t="O que o bot testa a partir de um ponto", s="Percurso 1, buraco 7: um traçado de paredes do jogo, com as direções de tacada a partir da saída", d="direções", d2="180 a cada 2 graus + 7 perto da linha ao buraco", p="níveis de força", q="tacadas de cada ponto de parada", m="4 momentos de saída com peças móveis", tee="saída", cup="buraco",
               h="Par médio dos 14 percursos", hs="Nove buracos cada; as três cores são os grupos que o teste compara", tg=["percursos 1-5", "percursos 6-10", "percursos 11-14"], x="percurso"),
}


def fig_fan(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (40, 26), t["t"], font(32, "bold")); text(d, (40, 70), t["s"], font(20), DIM)
    geo = collections.defaultdict(list)
    for line in E["w01h07"][1].split("\n"):
        k = line.split()
        if k:
            geo[k[0]].append([float(x) for x in k[1:]] if k[0] != "name" else k[1:])
    assert set(geo) <= {"name", "size", "tee", "cup", "poly", "post", "bar", "water"}, set(geo)
    sc = 0.83; ox, oy = 70, 112
    P = lambda x, y: ((ox + x * sc) * S, (oy + y * sc) * S)
    for i, pl in enumerate(geo["poly"]):
        d.polygon([P(pl[j], pl[j + 1]) for j in range(0, len(pl), 2)], fill=GRASS if i == 0 else (37, 44, 77), outline=TEXT, width=3 * S)
    for x, y, w, h in (v[:4] for v in geo["water"]):
        d.rectangle([*P(x, y), *P(x + w, y + h)], fill=(52, 120, 200))
    tx, ty = geo["tee"][0]; cx, cy = geo["cup"][0]
    for a in range(0, 360, 2):
        r = math.radians(a)
        d.line([P(tx, ty), P(tx + 46 * math.cos(r), ty + 46 * math.sin(r))], fill=YEL, width=S)
    for b in geo["bar"]:
        x, y, half, ang = b[:4]
        d.line([P(x - half * math.cos(ang), y - half * math.sin(ang)), P(x + half * math.cos(ang), y + half * math.sin(ang))], fill=(180, 130, 80), width=7 * S)
    for p in geo["post"]:
        d.ellipse([*P(p[0] - p[2], p[1] - p[2]), *P(p[0] + p[2], p[1] + p[2])], fill=TEXT)
    for (x, y), col, lab in (((tx, ty), (255, 255, 255), t["tee"]), ((cx, cy), (15, 18, 34), t["cup"])):
        d.ellipse([*P(x - 9, y - 9), *P(x + 9, y + 9)], fill=col, outline=TEXT, width=2 * S)
        d.text(P(x + (60 if lab == t["tee"] else 16), y - 16), lab, font=font(19, "bold"), fill=TEXT, anchor="lm")
    bx = 470
    for k, (big, small, sub) in enumerate((("187", t["d"], t["d2"]), ("× 7", t["p"], "0.22 · 0.34 · 0.46 · 0.58 · 0.72 · 0.86 · 1.0" if lang == "en" else "0,22 · 0,34 · 0,46 · 0,58 · 0,72 · 0,86 · 1,0"),
                                          ("= 1.309" if lang != "en" else "= 1,309", t["q"], ""), ("× 4", t["m"], "0 · 0.7 · 1.4 · 2.1 s" if lang == "en" else "0 · 0,7 · 1,4 · 2,1 sn" if lang == "tr" else "0 · 0,7 · 1,4 · 2,1 s"))):
        y = 120 + k * 134
        rrect(d, (bx, y, 1160, y + 118), 18, fill=PANEL, outline=YEL if k == 2 else LINE, width=2)
        text(d, (bx + 30, y + 59), big, font(52, "bold"), YEL, "lm")
        text(d, (bx + 260, y + (42 if sub else 59)), small, font(24, "semi"), TEXT, "lm")
        if sub:
            text(d, (bx + 260, y + 80), sub, font(18), DIM, "lm")
    save(im, PID, "fan", lang)


def fig_par(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 36), t["h"], font(36, "bold")); text(d, (60, 86), t["hs"], font(23), DIM)
    x0, base, top, h = 100, 590, 3.5, 390
    step = 1060 / 14
    for v in (0, 1, 2, 3):
        y = base - v / top * h
        d.line([x0 * S, y * S, 1160 * S, y * S], fill=LINE, width=S)
        text(d, (x0 - 14, y), str(v), font(19), DIM, "rm")
    cols = [BLUE2, (30, 190, 150), (255, 140, 66)]
    for i, v in enumerate(AVG):
        x = x0 + i * step; col = cols[0 if i < 5 else 1 if i < 10 else 2]
        rrect(d, (x + 9, base - v / top * h, x + step - 9, base), 6, fill=col)
        lab = f"{v:.2f}" if lang == "en" else f"{v:.2f}".replace(".", ",")
        text(d, (x + step / 2, base - v / top * h - 16), lab, font(19, "semi"), TEXT, "mm")
        text(d, (x + step / 2, base + 22), str(i + 1), font(20), DIM, "mm")
    text(d, (1160, base + 54), t["x"], font(19), DIM, "rm")
    for i, lab in enumerate(t["tg"]):
        rrect(d, (100 + i * 250, 136, 124 + i * 250, 160), 5, fill=cols[i])
        text(d, (136 + i * 250, 148), lab, font(21), TEXT, "lm")
    save(im, PID, "par", lang)


def shot(lang):
    im = Image.open(os.path.join(APP, "market_assets", "screenshots", lang, "02_aim.png")).convert("RGB")
    assert im.size == (1080, 1920)
    im.resize((360, 640), Image.LANCZOS).save(os.path.join(G, "blog", "img", PID, f"aim.{lang}.webp"), "WEBP", quality=88, method=6)


if __name__ == "__main__":
    for lang in TX:
        fig_fan(lang); fig_par(lang); shot(lang)
    print([tier(*x) for x in TIER])
