# -*- coding: utf-8 -*-
"""tic-tac-toe-history-variants (K12) sekilleri: oyun agaci hunisi + catal ornegi. Kullanim: py -3 -X utf8 tools/blog_figs/ttt_history.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

PID = "tic-tac-toe-history-variants"
TX = {
    "en": dict(t1="From 255,168 games to 765 positions", s1="The whole game fits in a few numbers; all values counted by a short program", bars=["Complete games", "Reachable positions", "Different up to rotation and mirror"],
               out="How the 255,168 games end", xw="X wins", ow="O wins", dr="Draws",
               t2="The fork: one move, two threats", s2="X plays the bottom-left corner and O can block only one of the two lines", b1="Before: X to move", b2="After: two threats", th="threat"),
    "tr": dict(t1="255.168 oyundan 765 konuma", s1="Bütün oyun birkaç sayıya sığar; değerler kısa bir programla sayıldı", bars=["Tam oyun", "Ulaşılabilir konum", "Döndürme ve yansıtma sayılmadan farklı"],
               out="255.168 oyun nasıl biter", xw="X kazanır", ow="O kazanır", dr="Beraberlik",
               t2="Çatal: tek hamle, iki tehdit", s2="X sol alt köşeyi oynar ve O iki hattan yalnız birini engelleyebilir", b1="Önce: sıra X'te", b2="Sonra: iki tehdit", th="tehdit"),
    "es": dict(t1="De 255.168 partidas a 765 posiciones", s1="Todo el juego cabe en pocos números; valores contados con un programa corto", bars=["Partidas completas", "Posiciones alcanzables", "Distintas salvo giro y espejo"],
               out="Cómo terminan las 255.168 partidas", xw="Gana X", ow="Gana O", dr="Empates",
               t2="La horquilla: una jugada, dos amenazas", s2="X juega la esquina inferior izquierda y O solo puede bloquear una de las dos líneas", b1="Antes: juega X", b2="Después: dos amenazas", th="amenaza"),
    "pt": dict(t1="De 255.168 partidas a 765 posições", s1="O jogo todo cabe em poucos números; valores contados por um programa curto", bars=["Partidas completas", "Posições alcançáveis", "Diferentes sem contar giro e espelho"],
               out="Como terminam as 255.168 partidas", xw="X vence", ow="O vence", dr="Empates",
               t2="O garfo: uma jogada, duas ameaças", s2="X joga o canto inferior esquerdo e O só consegue bloquear uma das duas linhas", b1="Antes: vez do X", b2="Depois: duas ameaças", th="ameaça"),
}
BLU, ORG, GRN, YEL, RED = (66, 133, 244), (255, 140, 66), (30, 190, 150), (255, 196, 60), (240, 82, 82)


def fmt(n, lang):
    return f"{n:,}".replace(",", "," if lang == "en" else ".")


def fig_tree(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t1"], font(38, "bold")); text(d, (60, 92), t["s1"], font(24), DIM)
    vals = [255168, 5478, 765]; cols = [BLU, ORG, GRN]; wmax = 1080
    ws = [wmax, 330, 120]
    for i, (v, w, c) in enumerate(zip(vals, ws, cols)):
        y = 150 + i * 105
        text(d, (60, y), t["bars"][i], font(24, "semi"), DIM, "lm")
        rrect(d, (60, y + 22, 60 + w, y + 74), 14, fill=c)
        text(d, (60 + w + 16, y + 48), fmt(v, lang), font(34, "bold"), TEXT if w < 600 else (12, 18, 40), "lm" if w < 600 else "rm") if w < 600 else text(d, (60 + w - 16, y + 48), fmt(v, lang), font(34, "bold"), (12, 18, 40), "rm")
    text(d, (60, 480), t["out"], font(24, "semi"), DIM, "lm")
    parts = [(131184, BLU, t["xw"]), (77904, ORG, t["ow"]), (46080, GRN, t["dr"])]
    x = 60
    for v, c, lab in parts:
        w = wmax * v / 255168
        rrect(d, (x, 505, x + w - 4, 565), 12, fill=c)
        text(d, (x + (w - 4) / 2, 535), fmt(v, lang), font(26, "bold"), (12, 18, 40), "mm")
        text(d, (x + (w - 4) / 2, 590), lab, font(22, "semi"), c, "mm")
        x += w
    save(im, PID, "tree", lang)


def board(d, ox, oy, cell, marks, hot=(), thr=(), lab=""):
    for r in range(3):
        for c in range(3):
            i = r * 3 + c; x0, y0 = ox + c * cell, oy + r * cell
            ol = YEL if i in hot else (RED if i in thr else LINE)
            rrect(d, (x0 + 4, y0 + 4, x0 + cell - 4, y0 + cell - 4), 14, fill=PANEL, outline=ol, width=4 if (i in hot or i in thr) else 2)
            if i in marks:
                text(d, (x0 + cell / 2, y0 + cell / 2), marks[i], font(int(cell * 0.62), "bold"), BLU if marks[i] == "X" else ORG, "mm")
            elif i in thr:
                text(d, (x0 + cell / 2, y0 + cell / 2), "!", font(int(cell * 0.5), "bold"), RED, "mm")


def fig_fork(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t2"], font(38, "bold")); text(d, (60, 92), t["s2"], font(24), DIM)
    cell = 130
    m1 = {0: "X", 7: "X", 4: "O", 2: "O"}; m2 = dict(m1); m2[6] = "X"
    board(d, 120, 190, cell, m1, hot=(6,))
    board(d, 700, 190, cell, m2, thr=(3, 8))
    text(d, (120 + cell * 1.5, 160), t["b1"], font(26, "bold"), TEXT, "mm"); text(d, (700 + cell * 1.5, 160), t["b2"], font(26, "bold"), TEXT, "mm")
    ax = 560
    d.line([(ax * S, 380 * S), ((ax + 80) * S, 380 * S)], fill=DIM, width=5 * S)
    d.polygon([((ax + 66) * S, 366 * S), ((ax + 90) * S, 380 * S), ((ax + 66) * S, 394 * S)], fill=DIM)
    save(im, PID, "fork", lang)


for lg in TX:
    fig_tree(lg); fig_fork(lg)
print("tamam")
