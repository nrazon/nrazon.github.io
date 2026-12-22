# -*- coding: utf-8 -*-
"""mahjong-history (K9) sekilleri: zaman cizelgesi + serbest tas kurali. Kullanim: py -3 -X utf8 tools/blog_figs/mahjong_history.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from history_common import *

PID = "mahjong-history"
TX = {
 "en": dict(tl=("From table game to solitaire puzzle", "Dates named in this article", [("19th century", "Mahjong, a four-player tile game, is usually dated to China", BLU), ("1981", "Brodie Lockard creates Mah-Jongg on the PLATO system", GRN), ("1986", "Shanghai by Activision brings it to home computers", GRN), ("Later", "Windows Vista ships Mahjong Titans; phones add touch, hints and daily puzzles", YEL)]),
            t="When is a tile free?", s="Nothing on top, and the left or right side open", free="free", blocked="blocked", top="covered"),
 "tr": dict(tl=("Masa oyunundan tek kişilik bulmacaya", "Yazıda geçen tarihler", [("19. yüzyıl", "Dört kişilik taş oyunu Mahjong genellikle Çin'e tarihlenir", BLU), ("1981", "Brodie Lockard, PLATO sisteminde Mah-Jongg'u yapar", GRN), ("1986", "Activision'ın Shanghai'ı bunu ev bilgisayarlarına taşır", GRN), ("Sonrası", "Windows Vista'da Mahjong Titans; telefonlar dokunma, ipucu ve günlük bulmaca ekler", YEL)]),
            t="Bir taş ne zaman serbesttir?", s="Üstünde taş yok ve sol ya da sağ yanı açık", free="serbest", blocked="kilitli", top="üstü kapalı"),
 "es": dict(tl=("Del juego de mesa al solitario", "Fechas que cita el artículo", [("Siglo XIX", "El mahjong, para cuatro jugadores, se suele fechar en China", BLU), ("1981", "Brodie Lockard crea Mah-Jongg en el sistema PLATO", GRN), ("1986", "Shanghai, de Activision, lo lleva a los ordenadores domésticos", GRN), ("Después", "Windows Vista trae Mahjong Titans; los móviles añaden toque, pistas y retos diarios", YEL)]),
            t="¿Cuándo está libre una ficha?", s="Nada encima y el lado izquierdo o derecho libre", free="libre", blocked="bloqueada", top="cubierta"),
 "pt": dict(tl=("Do jogo de mesa ao paciência", "Datas citadas no artigo", [("Século XIX", "O mahjong, para quatro jogadores, costuma ser datado na China", BLU), ("1981", "Brodie Lockard cria Mah-Jongg no sistema PLATO", GRN), ("1986", "Shanghai, da Activision, leva-o aos computadores domésticos", GRN), ("Depois", "O Windows Vista traz o Mahjong Titans; celulares somam toque, dicas e desafios diários", YEL)]),
            t="Quando uma peça está livre?", s="Nada em cima e o lado esquerdo ou direito livre", free="livre", blocked="presa", top="coberta"),
}


def tile(d, x, y, col, label, dy=95):
    rrect(d, (x, y, x + 180, y + 220), 16, fill=(243, 232, 208), outline=col, width=5)
    text(d, (x + 90, y + dy), label, font(26, "bold"), (30, 36, 64), "mm")


def fig_free(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 36), t["t"], font(36, "bold")); text(d, (60, 90), t["s"], font(21), DIM)
    # sol ve sag ucta serbest, ortadaki iki yani dolu; yaninda ustune tas konmus bir tas
    y = 300
    for i, (lab, col) in enumerate(((t["free"], GRN), (t["blocked"], RED), (t["free"], GRN))):
        tile(d, 90 + i * 186, y, col, lab, 110)
    tile(d, 780, y, RED, t["top"], 190)
    tile(d, 870, y - 100, GRN, t["free"], 100)
    save(im, PID, "free-tile", lang)


for lg in TX:
    fig_free(lg); timeline(PID, "timeline", lg, *TX[lg]["tl"])
print("tamam")
