# -*- coding: utf-8 -*-
"""pisti-and-the-fishing-card-games (K99) sekilleri: el puani + tek yigin hamlesi. Kullanim: py -3 -X utf8 tools/blog_figs/pisti_fishing.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from history_common import *

PID = "pisti-and-the-fishing-card-games"
TX = {
 "en": dict(t="16 card points in a Pishti hand", s="Pishti bonuses come on top: 10, or 20 for a jack taken by a jack", rows=[("Ten of diamonds", 3), ("Most cards", 3), ("Two of clubs", 2), ("Four aces", 4), ("Four jacks", 4)],
            st=("What can you do with your card?", "The table holds one single pile", [("Same rank", "Your card matches the top card: take the whole pile", GRN), ("A jack", "Takes the pile whatever lies on top", YEL), ("Anything else", "The card simply joins the pile", DIM)], "A pile of exactly one card taken by matching it is a pishti (10 points).")),
 "tr": dict(t="Bir Pişti elinde 16 kart puanı", s="Pişti primleri ayrıca: 10, vale ile alınan valede 20", rows=[("Karo onlusu", 3), ("En çok kart", 3), ("Sinek ikilisi", 2), ("Dört as", 4), ("Dört vale", 4)],
            st=("Kartınla ne yapabilirsin?", "Masada tek bir yığın var", [("Aynı sayı", "Kartın üstteki kartla eşleşir: bütün yığını alırsın", GRN), ("Vale", "Üstte ne olursa olsun yığını alır", YEL), ("Başka kart", "Kart yığına eklenir", DIM)], "Tek kartlık yığını eşleşerek almak piştidir (10 puan).")),
 "es": dict(t="16 puntos de cartas en una mano de Pishti", s="Los premios de pishti se suman: 10, o 20 si una J se lleva otra J", rows=[("Diez de diamantes", 3), ("Más cartas", 3), ("Dos de tréboles", 2), ("Cuatro ases", 4), ("Cuatro jotas", 4)],
            st=("¿Qué puede hacer tu carta?", "En la mesa hay un solo montón", [("Mismo valor", "Coincide con la de arriba: te llevas todo el montón", GRN), ("Una J", "Se lleva el montón sea cual sea la carta de arriba", YEL), ("Cualquier otra", "La carta se suma al montón", DIM)], "Llevarte un montón de una sola carta igualándola es un pishti (10 puntos).")),
 "pt": dict(t="16 pontos de cartas numa mão de Pishti", s="Os bônus de pishti somam: 10, ou 20 quando um valete leva outro", rows=[("Dez de ouros", 3), ("Mais cartas", 3), ("Dois de paus", 2), ("Quatro ases", 4), ("Quatro valetes", 4)],
            st=("O que sua carta pode fazer?", "Na mesa há um único monte", [("Mesmo valor", "Iguala a carta de cima: você leva o monte todo", GRN), ("Um valete", "Leva o monte, qualquer que seja a carta de cima", YEL), ("Qualquer outra", "A carta entra no monte", DIM)], "Levar um monte de uma só carta igualando-a é um pishti (10 pontos).")),
}


def fig_points(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 36), t["t"], font(36, "bold")); text(d, (60, 90), t["s"], font(21), DIM)
    assert sum(v for _, v in t["rows"]) == 16
    for i, (name, v) in enumerate(t["rows"]):
        y = 160 + i * 90
        text(d, (60, y + 34), name, font(28, "semi"), TEXT, "lm")
        rrect(d, (420, y, 420 + v * 160, y + 68), 12, fill=(48, 110, 190))
        text(d, (420 + v * 160 + 22, y + 34), str(v), font(36, "bold"), GRN, "lm")
    save(im, PID, "points", lang)


for lg in TX:
    fig_points(lg)
    a, b, c, note = TX[lg]["st"]
    steps_items = c
    im, d = canvas()
    text(d, (60, 36), a, font(36, "bold")); text(d, (60, 90), b, font(21), DIM)
    for i, (head, body, col) in enumerate(c):
        x = 60 + i * 370
        rrect(d, (x, 170, x + 340, 500), 16, fill=PANEL, outline=col, width=3)
        text(d, (x + 170, 225), head, font(28, "bold"), col, "mm")
        for k, ln in enumerate(wrap(d, body, font(24), 300)):
            text(d, (x + 170, 300 + k * 36), ln, font(24), TEXT, "mm")
    for k, ln in enumerate(wrap(d, note, font(24, "semi"), 1080)):
        text(d, (600, 560 + k * 34), ln, font(24, "semi"), GRN, "mm")
    save(im, PID, "one-pile", lg)
print("tamam")
