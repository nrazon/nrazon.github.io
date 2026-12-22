# -*- coding: utf-8 -*-
"""draughts-checkers-history-alquerque-turkish (K94) sekilleri: baslangic dizilisleri + zaman cizelgesi. Kullanim: py -3 -X utf8 tools/blog_figs/dama_history.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from history_common import *

PID = "draughts-checkers-history-alquerque-turkish"
TX = {
 "en": dict(t="Two starting positions", s="Same 8x8 board, different games", a="Turkish dama", a2="16 pieces each, rows 2 and 3, all squares used", b="Brazilian draughts", b2="12 pieces each, dark squares only",
            tl=("From alquerque to today", "Only firm points; the rest is tradition", [("c. 12th c.", "Tradition: alquerque pieces moved to a chessboard in southern France", YEL), ("1283", "Libro de los juegos describes alquerque", GRN), ("1490s", "A printed chess book also covers draughts", GRN), ("early 18th c.", "A French 10x10 version with the flying king", GRN), ("2007", "English draughts solved: a draw with perfect play", GRN)], [(GRN, "documented"), (YEL, "tradition")])),
 "tr": dict(t="İki başlangıç dizilişi", s="Aynı 8x8 tahta, farklı oyunlar", a="Türk daması", a2="Her oyuncuda 16 taş, 2. ve 3. sıralar, tüm kareler", b="Brezilya daması", b2="Her oyuncuda 12 taş, yalnız koyu kareler",
            tl=("Alquerque'den bugüne", "Yalnız sağlam noktalar; kalanı gelenek", [("y. 12. yy", "Gelenek: güney Fransa'da alquerque taşları satranç tahtasına taşınır", YEL), ("1283", "Libro de los juegos alquerque'yi anlatır", GRN), ("1490'lar", "Basılı bir satranç kitabı damayı da işler", GRN), ("18. yy başı", "Uçan damalı, 10x10 Fransız sürümü", GRN), ("2007", "İngiliz daması çözüldü: kusursuz oyunda beraberlik", GRN)], [(GRN, "belgeli"), (YEL, "gelenek")])),
 "es": dict(t="Dos posiciones iniciales", s="El mismo tablero 8x8, juegos distintos", a="Dama turca", a2="16 fichas por lado, filas 2 y 3, todas las casillas", b="Damas brasileñas", b2="12 fichas por lado, solo casillas oscuras",
            tl=("Del alquerque a hoy", "Solo puntos firmes; el resto es tradición", [("s. XII", "Tradición: piezas de alquerque sobre un tablero de ajedrez en el sur de Francia", YEL), ("1283", "El Libro de los juegos describe el alquerque", GRN), ("década 1490", "Un libro impreso de ajedrez trata también las damas", GRN), ("inicios s. XVIII", "Versión francesa 10x10 con dama voladora", GRN), ("2007", "Las damas inglesas quedan resueltas: tablas con juego perfecto", GRN)], [(GRN, "documentado"), (YEL, "tradición")])),
 "pt": dict(t="Duas posições iniciais", s="O mesmo tabuleiro 8x8, jogos diferentes", a="Dama turca", a2="16 peças cada, fileiras 2 e 3, todas as casas", b="Damas brasileiras", b2="12 peças cada, só casas escuras",
            tl=("Do alquerque até hoje", "Só pontos firmes; o resto é tradição", [("séc. XII", "Tradição: peças de alquerque num tabuleiro de xadrez no sul da França", YEL), ("1283", "O Libro de los juegos descreve o alquerque", GRN), ("anos 1490", "Um livro impresso de xadrez trata também das damas", GRN), ("início séc. XVIII", "Versão francesa 10x10 com a dama voadora", GRN), ("2007", "As damas inglesas são resolvidas: empate com jogo perfeito", GRN)], [(GRN, "documentado"), (YEL, "tradição")])),
}
LIGHT, DARK = (214, 196, 164), (120, 92, 64)


def board(d, x, y, size, turk):
    c = size / 8
    for r in range(8):
        for col in range(8):
            rrect(d, (x + col * c, y + r * c, x + (col + 1) * c, y + (r + 1) * c), 0, fill=DARK if (r + col) % 2 else LIGHT)
            top = (r in (1, 2)) if turk else (r < 3 and (r + col) % 2)
            bot = (r in (5, 6)) if turk else (r > 4 and (r + col) % 2)
            if top or bot:
                px, py = x + col * c + c / 2, y + r * c + c / 2; rad = c * .38
                d.ellipse([(px - rad) * S, (py - rad) * S, (px + rad) * S, (py + rad) * S], fill=(30, 30, 36) if top else (243, 244, 250), outline=(110, 110, 120), width=S)


def fig_boards(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 36), t["t"], font(36, "bold")); text(d, (60, 90), t["s"], font(21), DIM)
    for x, turk, name, sub in ((150, True, t["a"], t["a2"]), (690, False, t["b"], t["b2"])):
        board(d, x, 130, 360, turk)
        text(d, (x + 180, 525), name, font(30, "bold"), TEXT, "mm")
        for k, ln in enumerate(wrap(d, sub, font(22), 440)):
            text(d, (x + 180, 570 + k * 30), ln, font(22), DIM, "mm")
    save(im, PID, "boards", lang)


for lg in TX:
    fig_boards(lg); timeline(PID, "timeline", lg, *TX[lg]["tl"])
print("tamam")
