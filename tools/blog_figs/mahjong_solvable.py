# -*- coding: utf-8 -*-
"""mahjong-solvable (K7) sekilleri. Sayilar mahjong_port.py ile olculdu (53 yerlesim x 5 tohum x 3 zorluk). Kullanim: py -3 -X utf8 tools/blog_figs/mahjong_solvable.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from history_common import *
from PIL import Image

PID = "mahjong-solvable"
TX = {
    "en": dict(t="Play first, paint later", s="Six empty positions in a row; a tile is free when its left or right side is open", a="1. Take the two free ends", b="2. Take the new ends", c="3. Take the last two", d="4. Give each step one picture pair", bad="A random deal of the same pictures: both ends differ, no move at all",
               ct="Matching pairs available per move", cs="Average along the solution, 53 layouts, 5 seeds each (265 deals per level)", lv=["Easy", "Normal", "Hard"]),
    "tr": dict(t="Önce oyna, sonra boya", s="Yan yana altı boş konum; sol ya da sağ yanı açık olan taş serbesttir", a="1. İki serbest ucu al", b="2. Yeni uçları al", c="3. Son ikisini al", d="4. Her adıma bir resim çifti ver", bad="Aynı resimlerle rastgele dağıtım: iki uç farklı, hiç hamle yok",
               ct="Hamle başına eşleşebilen çift", cs="Çözüm boyunca ortalama; 53 yerleşim, her birinde 5 tohum (düzey başına 265 dağıtım)", lv=["Kolay", "Normal", "Zor"]),
    "es": dict(t="Primero jugar, después pintar", s="Seis posiciones vacías en fila; una ficha está libre si su lado izquierdo o derecho está abierto", a="1. Quitar los dos extremos libres", b="2. Quitar los nuevos extremos", c="3. Quitar las dos últimas", d="4. Dar a cada paso una pareja de dibujos", bad="Reparto al azar de los mismos dibujos: extremos distintos, ninguna jugada",
               ct="Parejas disponibles por jugada", cs="Media a lo largo de la solución: 53 diseños, 5 semillas cada uno (265 repartos por nivel)", lv=["Fácil", "Normal", "Difícil"]),
    "pt": dict(t="Primeiro jogar, depois pintar", s="Seis posições vazias em fila; uma peça está livre se o lado esquerdo ou direito está aberto", a="1. Tirar as duas pontas livres", b="2. Tirar as novas pontas", c="3. Tirar as duas últimas", d="4. Dar a cada passo um par de figuras", bad="Distribuição aleatória das mesmas figuras: pontas diferentes, nenhuma jogada",
               ct="Pares disponíveis por jogada", cs="Média ao longo da solução: 53 layouts, 5 sementes cada (265 distribuições por nível)", lv=["Fácil", "Normal", "Difícil"]),
}


def sym(d, x, y, k):
    if k == 0:
        d.ellipse([(x - 17) * S, (y - 17) * S, (x + 17) * S, (y + 17) * S], fill=YEL)
    elif k == 1:
        d.ellipse([(x - 18) * S, (y - 18) * S, (x + 18) * S, (y + 18) * S], fill=BLU)
        d.ellipse([(x - 8) * S, (y - 24) * S, (x + 26) * S, (y + 10) * S], fill=TEXT)
    else:
        import math
        pts = [((x + (21 if i % 2 == 0 else 9) * math.sin(i * math.pi / 5)) * S, (y - (21 if i % 2 == 0 else 9) * math.cos(i * math.pi / 5)) * S) for i in range(10)]
        d.polygon(pts, fill=RED)


def row(d, y, items, marks=(), outline=GRN):
    for i, k in enumerate(items):
        x = 600 + i * 90
        if k == "gone":
            rrect(d, (x, y, x + 76, y + 80), 10, outline=LINE, width=2)
            continue
        rrect(d, (x, y, x + 76, y + 80), 10, fill=TEXT, outline=outline if i in marks else None, width=6)
        if k is not None:
            sym(d, x + 38, y + 40, k)


def fig_build(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (50, 30), t["t"], font(34, "bold")); text(d, (50, 80), t["s"], font(21), DIM)
    rows = [(t["a"], [None] * 6, (0, 5), GRN), (t["b"], ["gone", None, None, None, None, "gone"], (1, 4), GRN),
            (t["c"], ["gone", "gone", None, None, "gone", "gone"], (2, 3), GRN), (t["d"], [0, 1, 2, 2, 1, 0], (), GRN), (t["bad"], [0, 2, 1, 0, 2, 1], (0, 5), RED)]
    for i, (lab, items, marks, col) in enumerate(rows):
        y = 130 + i * 104
        for j, ln in enumerate(wrap(d, lab, font(21, "semi"), 500)):
            text(d, (50, y + 24 + j * 28), ln, font(21, "semi"), RED if col == RED else TEXT)
        row(d, y, items, marks, col)
    save(im, PID, "build", lang)


def fig_levels(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 36), t["ct"], font(34, "bold")); text(d, (60, 90), t["cs"], font(20), DIM)
    assert d.textlength(t["cs"], font=font(20)) / S <= 1100
    for i, (lab, v, col) in enumerate(zip(t["lv"], (14.6, 13.2, 9.9), (GRN, BLU, RED))):
        y = 180 + i * 140
        text(d, (60, y + 45), lab, font(30, "semi"), TEXT, "lm")
        rrect(d, (240, y, 240 + v / 14.6 * 760, y + 90), 14, fill=col)
        s = str(v) if lang == "en" else str(v).replace(".", ",")
        text(d, (240 + v / 14.6 * 760 + 18, y + 45), s, font(34, "bold"), TEXT, "lm")
    save(im, PID, "levels", lang)


if __name__ == "__main__":
    for lang in TX:
        fig_build(lang); fig_levels(lang)
        src = os.path.join(os.path.dirname(G), "Tilelings", "market_assets", "screenshots", lang, "05_solitaire_classic.png")
        im = Image.open(src).convert("RGB")
        im.resize((400, round(400 * im.height / im.width)), Image.LANCZOS).save(os.path.join(G, "blog", "img", PID, f"classic.{lang}.webp"), "WEBP", quality=88, method=6)
