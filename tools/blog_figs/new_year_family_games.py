# -*- coding: utf-8 -*-
"""new-year-family-games (K69) sekilleri: aksam plani (5 adim) + ornek tombala karti. Kullanim: py -3 -X utf8 tools/blog_figs/new_year_family_games.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

PID = "new-year-family-games"
TX = {
    "en": dict(t1="From dinner to midnight: a loose plan", s1="An order, not a schedule: move on when the room is ready",
               steps=[("After dinner", "Get people standing", "acting without words, drawing and guessing"), ("When the room settles", "Tombala with tea", "two or three rounds"), ("Late hours", "Quiet corner", "cards, jigsaw, wish jar, word games"),
                      ("10 minutes before", "Stop the games", "glasses, everyone in, one clock to check together"), ("After midnight", "One last round", "whatever was most popular")],
               t2="A tombala card: three rows, fifteen numbers", s2="Illustrative card. Each column holds one group of tens (1-9, 10-19 ... 80-90)", win="Row 1 complete: that is the first prize", legend="called and marked"),
    "tr": dict(t1="Yemekten gece yarısına gevşek bir plan", s1="Bir sıra, saat çizelgesi değil: ortam hazır olunca bir sonrakine geç",
               steps=[("Yemekten sonra", "Herkesi ayağa kaldır", "sessiz sinema, çiz ve tahmin et"), ("Ortam sakinleşince", "Çay eşliğinde tombala", "iki üç tur"), ("Geç saatler", "Sakin köşe", "kâğıt, yapboz, dilek kavanozu, kelime oyunları"),
                      ("10 dakika kala", "Oyunları bırak", "bardaklar, herkes salonda, birlikte tek saate bak"), ("Gece yarısından sonra", "Son bir tur", "en çok sevilen oyun")],
               t2="Bir tombala kartı: üç satır, on beş sayı", s2="Örnek kart. Her sütun bir onluğu taşır (1-9, 10-19 ... 80-90)", win="1. satır tamam: birinci çinko", legend="okundu ve işaretlendi"),
    "es": dict(t1="De la cena a la medianoche: un plan flexible", s1="Un orden, no un horario: pasa a lo siguiente cuando la sala esté lista",
               steps=[("Después de cenar", "Poner a todos de pie", "mímica, dibujar y adivinar"), ("Cuando todo se calma", "Tómbola con té", "dos o tres rondas"), ("Últimas horas", "Rincón tranquilo", "cartas, rompecabezas, tarro de deseos, juegos de palabras"),
                      ("10 minutos antes", "Parar los juegos", "copas, todos presentes, mirar juntos un solo reloj"), ("Después de las doce", "Una última ronda", "la que más gustó")],
               t2="Un cartón de tómbola: tres filas, quince números", s2="Cartón de ejemplo. Cada columna tiene un grupo de decenas (1-9, 10-19 ... 80-90)", win="Fila 1 completa: es el primer premio", legend="cantado y marcado"),
    "pt": dict(t1="Do jantar à meia-noite: um plano flexível", s1="Uma ordem, não um horário: passe ao próximo quando a sala estiver pronta",
               steps=[("Depois do jantar", "Colocar todos de pé", "mímica, desenhar e adivinhar"), ("Quando o ambiente acalma", "Tombala com chá", "duas ou três rodadas"), ("Últimas horas", "Canto calmo", "baralho, quebra-cabeça, pote de desejos, jogos de palavras"),
                      ("10 minutos antes", "Parar os jogos", "taças, todos presentes, olhar juntos um só relógio"), ("Depois da meia-noite", "Uma última rodada", "a que mais agradou")],
               t2="Uma cartela de tombala: três linhas, quinze números", s2="Cartela de exemplo. Cada coluna tem um grupo de dezenas (1-9, 10-19 ... 80-90)", win="Linha 1 completa: é o primeiro prêmio", legend="chamado e marcado"),
}
COLS = [(255, 140, 66), (255, 196, 60), (30, 190, 200), (66, 133, 244), (140, 120, 255)]


def fig_plan(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t1"], font(38, "bold")); text(d, (60, 92), t["s1"], font(24), DIM)
    n = 5; gap = 22; w = (W - 120 - gap * (n - 1)) / n; y0, y1 = 170, 560
    for i, (when, title, sub) in enumerate(t["steps"]):
        x0 = 60 + i * (w + gap); c = COLS[i]
        rrect(d, (x0, y0, x0 + w, y1), 22, fill=PANEL, outline=c, width=3)
        d.ellipse([(x0 + 20) * S, (y0 + 20) * S, (x0 + 68) * S, (y0 + 68) * S], fill=c)
        text(d, (x0 + 44, y0 + 44), str(i + 1), font(30, "bold"), (20, 24, 41), "mm")
        yy = y0 + 90
        for ln in wrap(d, when, font(21, "semi"), w - 40): text(d, (x0 + 20, yy), ln, font(21, "semi"), c); yy += 27
        yy += 12
        for ln in wrap(d, title, font(30, "bold"), w - 40): text(d, (x0 + 20, yy), ln, font(30, "bold")); yy += 38
        yy += 8
        for ln in wrap(d, sub, font(22), w - 40): text(d, (x0 + 20, yy), ln, font(22), DIM); yy += 29
        if i < n - 1:
            ax = x0 + w + gap / 2; d.polygon([((ax - 5) * S, (y0 + 44 - 9) * S), ((ax + 7) * S, (y0 + 44) * S), ((ax - 5) * S, (y0 + 44 + 9) * S)], fill=DIM)
    save(im, PID, "plan", lang)


CARD = [[4, 0, 23, 0, 41, 0, 62, 0, 85], [0, 14, 0, 36, 0, 52, 0, 77, 89], [9, 18, 28, 0, 47, 0, 68, 0, 0]]
MARK = {4, 23, 41, 62, 85}


def fig_card(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t2"], font(38, "bold")); text(d, (60, 92), t["s2"], font(23), DIM)
    cw, x0, y0 = 104, 132, 165
    for r in range(3):
        for c in range(9):
            v = CARD[r][c]; bx, by = x0 + c * cw, y0 + r * cw
            if v == 0:
                rrect(d, (bx + 4, by + 4, bx + cw - 4, by + cw - 4), 12, fill=(26, 31, 56)); continue
            if v in MARK:
                rrect(d, (bx + 4, by + 4, bx + cw - 4, by + cw - 4), 12, fill=(255, 140, 66)); text(d, (bx + cw / 2, by + cw / 2), str(v), font(42, "bold"), (20, 24, 41), "mm")
            else:
                rrect(d, (bx + 4, by + 4, bx + cw - 4, by + cw - 4), 12, fill=PANEL, outline=LINE, width=2); text(d, (bx + cw / 2, by + cw / 2), str(v), font(42, "bold"), TEXT, "mm")
    d.rounded_rectangle([(x0 - 4) * S, (y0 - 4) * S, (x0 + 9 * cw + 4) * S, (y0 + 3 * cw + 4) * S], radius=18 * S, outline=LINE, width=3 * S)
    d.rounded_rectangle([(x0 - 10) * S, (y0 - 8) * S, (x0 + 9 * cw + 10) * S, (y0 + cw + 8) * S], radius=20 * S, outline=(255, 196, 60), width=4 * S)
    text(d, (x0, y0 + 3 * cw + 36), t["win"], font(28, "bold"), (255, 196, 60))
    rrect(d, (x0 + 640, y0 + 3 * cw + 28, x0 + 676, y0 + 3 * cw + 60), 8, fill=(255, 140, 66)); text(d, (x0 + 692, y0 + 3 * cw + 44), t["legend"], font(22), DIM, "lm")
    save(im, PID, "card", lang)


for lg in TX:
    fig_plan(lg); fig_card(lg)
print("tamam")
