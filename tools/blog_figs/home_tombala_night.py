# -*- coding: utf-8 -*-
"""home_tombala_night_organizer (K57) sekilleri + tablo sayilari (benzetim: kurallara uygun 6'li kart setleri, sabit tohum).
Kullanim: py -3 -X utf8 tools/blog_figs/home_tombala_night.py"""
import os
import random
import statistics
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from history_common import *

PID = "home_tombala_night_organizer"
COLS = [list(range(1, 10))] + [list(range(c * 10, c * 10 + 10)) for c in range(1, 8)] + [list(range(80, 91))]


def strip(rng):
    """6 kart: 90 sayinin tamami birer kez, kart basina 15 sayi, sutun basina 1-3, satir basina 5."""
    while True:
        cnt = [[1] * 9 for _ in range(6)]
        left = [len(c) - 6 for c in COLS]
        ok = True
        for k in range(6):
            for _ in range(6):
                opts = [c for c in range(9) if left[c] and cnt[k][c] < 3]
                if not opts:
                    ok = False; break
                c = rng.choices(opts, weights=[left[o] for o in opts])[0]
                cnt[k][c] += 1; left[c] -= 1
            if not ok:
                break
        if not ok or any(left):
            continue
        nums = [rng.sample(c, len(c)) for c in COLS]
        cards = []
        for k in range(6):
            while True:
                rows = [[], [], []]
                for c in sorted(range(9), key=lambda c: -cnt[k][c]):
                    free = sorted(range(3), key=lambda r: (len(rows[r]), rng.random()))[:cnt[k][c]]
                    for r in free:
                        rows[r].append(c)
                if all(len(r) == 5 for r in rows):
                    break
            vals = {c: [nums[c].pop() for _ in range(cnt[k][c])] for c in range(9)}
            cards.append([set(vals[c].pop() for c in row) for row in rows])
        assert sorted(x for card in cards for row in card for x in row) == list(range(1, 91))
        return cards


def simulate(players, games=20000):
    rng = random.Random(2026 + players)
    res = [[], [], []]
    for _ in range(games):
        cards = strip(rng)
        if players > 6:
            cards = cards + strip(rng)
        cards = cards[:players] if players <= 6 else rng.sample(cards, players)
        order = rng.sample(range(1, 91), 90)
        at = {n: i + 1 for i, n in enumerate(order)}
        done = [sorted(max(at[n] for n in row) for row in card) for card in cards]
        res[0].append(min(d[0] for d in done)); res[1].append(min(d[1] for d in done)); res[2].append(min(d[2] for d in done))
    return [int(statistics.median(x)) for x in res]


TX = {
    "en": dict(t="Checking a claim", s="The same four steps every time, so nobody has to argue", items=[("1. Stop", "A player calls. Stop drawing."), ("2. Read", "The caller reads out the numbers of the row or card."), ("3. Tick", "The organizer checks each number on the 1-90 master sheet."), ("4. Decide", "All there: the prize. One missing: play goes on, no teasing.")],
               h="A 60 to 90 minute evening", hs="The schedule from this guide", tm=[("10 min", "Welcome, hand out cards, explain the three stages and the two house rules"), ("45-60 min", "Three or four rounds, about 12 to 15 minutes each, with a stretch between them"), ("10-15 min", "A short final round with the best prize, then thanks and the crown"), ("breaks", "Snacks, new cards, and a look at who has not won yet")]),
    "tr": dict(t="Bir iddiayı kontrol etmek", s="Her seferinde aynı dört adım; kimsenin tartışmasına gerek kalmaz", items=[("1. Dur", "Bir oyuncu seslenir. Çekiliş durur."), ("2. Oku", "Seslenen, satırın ya da kartın sayılarını okur."), ("3. İşaretle", "Düzenleyen her sayıyı 1-90 ana listesinden kontrol eder."), ("4. Karar", "Hepsi varsa ödül. Biri eksikse oyun sürer, dalga geçilmez.")],
               h="60-90 dakikalık bir akşam", hs="Bu rehberdeki program", tm=[("10 dk", "Karşılama, kartları dağıtma, üç aşamayı ve iki ev kuralını anlatma"), ("45-60 dk", "Her biri 12-15 dakikalık üç ya da dört tur, arada kısa mola"), ("10-15 dk", "En güzel ödülle kısa bir final turu, sonra teşekkür ve taç"), ("aralar", "Atıştırmalık, yeni kartlar ve henüz kazanmayanlara bir bakış")]),
    "es": dict(t="Comprobar un aviso", s="Siempre los mismos cuatro pasos, así nadie discute", items=[("1. Parar", "Alguien canta. Se deja de sacar."), ("2. Leer", "Quien canta lee los números de la línea o del cartón."), ("3. Marcar", "La persona que organiza comprueba cada número en la hoja maestra del 1 al 90."), ("4. Decidir", "Están todos: premio. Falta uno: se sigue, sin burlas.")],
               h="Una velada de 60 a 90 minutos", hs="El programa de esta guía", tm=[("10 min", "Bienvenida, repartir cartones, explicar las tres fases y las dos reglas de casa"), ("45-60 min", "Tres o cuatro rondas de 12 a 15 minutos, con una pausa entre ellas"), ("10-15 min", "Una ronda final corta con el mejor premio, gracias y la corona"), ("pausas", "Algo de picar, cartones nuevos y mirar quién no ha ganado aún")]),
    "pt": dict(t="Conferindo um grito", s="Sempre os mesmos quatro passos, assim ninguém discute", items=[("1. Parar", "Alguém grita. O sorteio para."), ("2. Ler", "Quem gritou lê os números da linha ou da cartela."), ("3. Marcar", "Quem organiza confere cada número na folha mestra de 1 a 90."), ("4. Decidir", "Todos lá: prêmio. Faltou um: o jogo segue, sem zoação.")],
               h="Uma noite de 60 a 90 minutos", hs="A programação deste guia", tm=[("10 min", "Boas-vindas, distribuir cartelas, explicar as três fases e as duas regras da casa"), ("45-60 min", "Três ou quatro rodadas de 12 a 15 minutos, com uma pausa entre elas"), ("10-15 min", "Uma rodada final curta com o melhor prêmio, agradecimento e a coroa"), ("pausas", "Petiscos, cartelas novas e ver quem ainda não ganhou")]),
}

if __name__ == "__main__":
    for lang, t in TX.items():
        steps(PID, "claim", lang, t["t"], t["s"], [(a, b, c) for (a, b), c in zip(t["items"], (RED, BLU, YEL, GRN))])
        timeline(PID, "evening", lang, t["h"], t["hs"], [(a, b, c) for (a, b), c in zip(t["tm"], (BLU, GRN, YEL, RED))])
    for n in (4, 6, 10):
        print(n, simulate(n))
