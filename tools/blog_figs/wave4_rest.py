# -*- coding: utf-8 -*-
"""Dalga 4: yercekimi ipucu (K49), Ultimate XOX (K60), gunluk tohum (K4), Compose oyun hissi (K16) sekilleri.
Kullanim: py -3 -X utf8 tools/blog_figs/wave4_rest.py"""
import math
import os
import sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from history_common import *
from wave4_algo import shot, head, ROOT, LANGS

GRAV, UTTT, DAY, JUICE = "gravity-slingshot-puzzle-solver-and-reliable-hints", "ultimate-ttt-not-solved", "daily-puzzle-same-for-everyone", "compose-game-juice"

G_TX = {
    "en": dict(t="A winning hint is not enough: centre it", s="The fan is the winning window, the range of angles that still wins at this power", a="Hint as first found: near the edge", b="Centred hint: in the middle", bt="Hint still wins with this aiming error on both sides", bs="Share of levels in the audit, before and after centring", x=["within 0.75°", "within 1.6°"], lg=["before", "after"]),
    "tr": dict(t="Kazanan ipucu yetmez: ortala", s="Yelpaze kazanma penceresi: bu güçte hâlâ kazandıran açı aralığı", a="İlk bulunan ipucu: kenara yakın", b="Ortalanmış ipucu: tam ortada", bt="İki yana bu kadar sapınca ipucu hâlâ kazanıyor", bs="Denetimdeki bölümlerin oranı, ortalamadan önce ve sonra", x=["0,75° içinde", "1,6° içinde"], lg=["önce", "sonra"]),
    "es": dict(t="No basta una pista ganadora: céntrala", s="El abanico es la ventana: los ángulos que aún ganan con esta potencia", a="Pista tal como se encontró: cerca del borde", b="Pista centrada: en el medio", bt="La pista aún gana con este error a ambos lados", bs="Porcentaje de niveles en la auditoría, antes y después de centrar", x=["dentro de 0,75°", "dentro de 1,6°"], lg=["antes", "después"]),
    "pt": dict(t="Não basta uma dica vencedora: centralize", s="O leque é a janela: os ângulos que ainda vencem nesta força", a="Dica como foi achada: perto da borda", b="Dica centralizada: no meio", bt="A dica ainda vence com este erro para os dois lados", bs="Parcela das fases na auditoria, antes e depois de centralizar", x=["dentro de 0,75°", "dentro de 1,6°"], lg=["antes", "depois"]),
}


def fig_window(lang):
    t = G_TX[lang]; im, d = canvas(); head(d, t["t"], t["s"])
    for k, (lab, ang, col) in enumerate(((t["a"], -108, RED), (t["b"], -90, GRN))):
        cx, cy, R = 320 + k * 560, 560, 370
        d.pieslice([(cx - R) * S, (cy - R) * S, (cx + R) * S, (cy + R) * S], -112, -68, fill=PANEL, outline=LINE, width=2 * S)
        a = math.radians(ang)
        d.line([(cx * S, cy * S), ((cx + R * math.cos(a)) * S, (cy + R * math.sin(a)) * S)], fill=col, width=7 * S)
        d.ellipse([(cx - 14) * S, (cy - 14) * S, (cx + 14) * S, (cy + 14) * S], fill=YEL)
        for j, ln in enumerate(wrap(d, lab, font(22, "semi"), 470)):
            text(d, (cx, 590 + j * 30), ln, font(22, "semi"), col, "ma")
    save(im, GRAV, "window", lang)


def fig_bars(lang):
    t = G_TX[lang]; im, d = canvas(); head(d, t["bt"], t["bs"])
    for i, (lab, col) in enumerate(zip(t["lg"], (DIM, GRN))):
        rrect(d, (860 + i * 150, 130, 888 + i * 150, 154), 5, fill=col); text(d, (898 + i * 150, 142), lab, font(21), TEXT, "lm")
    for g, (lab, vals) in enumerate(zip(t["x"], ((78, 100), (59, 88)))):
        y = 190 + g * 220
        text(d, (50, y + 75), lab, font(24, "semi"), TEXT, "lm")
        for i, (v, col) in enumerate(zip(vals, (DIM, GRN))):
            rrect(d, (300, y + i * 80, 300 + v * 7.4, y + i * 80 + 66), 10, fill=col)
            text(d, (300 + v * 7.4 + 16, y + i * 80 + 33), f"{v}%" if lang != "tr" else f"%{v}", font(28, "bold"), TEXT, "lm")
    save(im, GRAV, "audit", lang)


U_TX = {
    "en": dict(t="Where you play decides where they play", s="The cell chosen inside a small board names the opponent's next small board", a="1. X takes the top-right cell of the centre board", b="2. O must now play in the top-right board"),
    "tr": dict(t="Oynadığın hücre rakibin tahtasını seçer", s="Küçük tahtada seçilen hücre, rakibin oynayacağı küçük tahtayı belirler", a="1. X orta tahtanın sağ üst hücresini alır", b="2. O artık sağ üst tahtada oynamak zorunda"),
    "es": dict(t="Donde juegas decide dónde juegan ellos", s="La casilla elegida en un tablero pequeño señala el siguiente tablero del rival", a="1. X toma la esquina superior derecha del tablero central", b="2. O debe jugar en el tablero superior derecho"),
    "pt": dict(t="Onde você joga decide onde o outro joga", s="A casa escolhida num tabuleiro pequeno indica o próximo tabuleiro do adversário", a="1. X ocupa o canto superior direito do tabuleiro central", b="2. O agora tem de jogar no tabuleiro superior direito"),
}


def fig_sent(lang):
    t = U_TX[lang]; im, d = canvas(); head(d, t["t"], t["s"])
    x0, y0, bs, cs = 60, 135, 164, 48
    for b in range(9):
        bx, by = x0 + (b % 3) * (bs + 14), y0 + (b // 3) * (bs + 14)
        rrect(d, (bx, by, bx + bs, by + bs), 10, fill=PANEL, outline=GRN if b == 2 else (YEL if b == 4 else LINE), width=5 if b in (2, 4) else 2)
        for c in range(9):
            x, y = bx + 8 + (c % 3) * (cs + 2), by + 8 + (c // 3) * (cs + 2)
            rrect(d, (x, y, x + cs, y + cs), 6, outline=LINE, width=2)
            if b == 4 and c == 2:
                rrect(d, (x, y, x + cs, y + cs), 6, fill=YEL); text(d, (x + cs / 2, y + cs / 2), "X", font(30, "bold"), BG, "mm")
    for k, (lab, col) in enumerate(((t["a"], YEL), (t["b"], GRN))):
        for j, ln in enumerate(wrap(d, lab, font(26, "semi"), 500)):
            text(d, (650, 230 + k * 170 + j * 36), ln, font(26, "semi"), col)
    save(im, UTTT, "sent", lang)


D_TX = {
    "en": dict(t="The date is the only message", s="Two phones that never talk to each other build the same puzzle", it=[("1. Today", "Each phone reads its own calendar date"), ("2. Number", "The date becomes a number, e.g. 20261222"), ("3. Generator", "That number seeds the same random sequence"), ("4. Puzzle", "Same code, same sequence, same puzzle")], note="No server, no download, works offline."),
    "tr": dict(t="Tek mesaj tarihin kendisi", s="Birbiriyle hiç konuşmayan iki telefon aynı bulmacayı kurar", it=[("1. Bugün", "Her telefon kendi takvim tarihini okur"), ("2. Sayı", "Tarih bir sayıya döner, örn. 20261222"), ("3. Üreteç", "Bu sayı aynı rastgele diziyi başlatır"), ("4. Bulmaca", "Aynı kod, aynı dizi, aynı bulmaca")], note="Sunucu yok, indirme yok, çevrimdışı çalışır."),
    "es": dict(t="La fecha es el único mensaje", s="Dos teléfonos que nunca se comunican crean el mismo puzle", it=[("1. Hoy", "Cada teléfono lee su propia fecha"), ("2. Número", "La fecha se vuelve un número, p. ej. 20261222"), ("3. Generador", "Ese número inicia la misma secuencia aleatoria"), ("4. Puzle", "Mismo código, misma secuencia, mismo puzle")], note="Sin servidor ni descargas, funciona sin conexión."),
    "pt": dict(t="A data é a única mensagem", s="Dois celulares que nunca se comunicam montam o mesmo quebra-cabeça", it=[("1. Hoje", "Cada celular lê a própria data"), ("2. Número", "A data vira um número, ex. 20261222"), ("3. Gerador", "Esse número inicia a mesma sequência aleatória"), ("4. Puzzle", "Mesmo código, mesma sequência, mesmo puzzle")], note="Sem servidor, sem download, funciona offline."),
}

J_TX = {
    "en": dict(t="One formula for the pop, one delay for the wave", s="Taken from the Cubbles drawing code", a="Scale of a placed piece over 480 ms", b="Clear delay: 28 ms × distance from the piece", x="milliseconds"),
    "tr": dict(t="Zıplama için bir formül, dalga için bir gecikme", s="Cubbles çizim kodundan", a="Konan parçanın 480 ms boyunca ölçeği", b="Silinme gecikmesi: 28 ms × parçaya uzaklık", x="milisaniye"),
    "es": dict(t="Una fórmula para el salto, un retraso para la ola", s="Sacado del código de dibujo de Cubbles", a="Escala de la pieza colocada durante 480 ms", b="Retraso al borrar: 28 ms × distancia a la pieza", x="milisegundos"),
    "pt": dict(t="Uma fórmula para o salto, um atraso para a onda", s="Tirado do código de desenho do Cubbles", a="Escala da peça colocada ao longo de 480 ms", b="Atraso ao limpar: 28 ms × distância até a peça", x="milissegundos"),
}


def scale(t):
    u = min(1.0, t / 0.55)
    return 1 + 0.28 * math.sin(u * u * (3 - 2 * u) * math.pi) * (1 - t)


def fig_curve(lang):
    t = J_TX[lang]; im, d = canvas(); head(d, t["t"], t["s"])
    x0, x1, y0, y1 = 110, 640, 570, 190
    text(d, (50, 130), t["a"], font(21, "semi"))
    for v in (1.0, 1.1, 1.2):
        y = y0 - (v - 1) / 0.22 * (y0 - y1)
        d.line([(x0 * S, y * S), (x1 * S, y * S)], fill=LINE, width=S); text(d, (x0 - 12, y), f"{v:.1f}" if lang == "en" else f"{v:.1f}".replace(".", ","), font(19), DIM, "rm")
    pts = [(i / 100, scale(i / 100)) for i in range(101)]
    assert max(v for _, v in pts) < 1.22
    d.line([((x0 + (x1 - x0) * a) * S, (y0 - (v - 1) / 0.22 * (y0 - y1)) * S) for a, v in pts], fill=GRN, width=5 * S, joint="curve")
    for ms in (0, 240, 480):
        text(d, (x0 + (x1 - x0) * ms / 480, y0 + 14), str(ms), font(19), DIM, "ma")
    text(d, ((x0 + x1) / 2, 620), t["x"], font(19), DIM, "ma")
    for j, ln in enumerate(wrap(d, t["b"], font(21, "semi"), 440)):
        text(d, (720, 120 + j * 28), ln, font(21, "semi"))
    for r in range(7):
        for c in range(7):
            k = abs(r - 3) + abs(c - 3)
            x, y = 735 + c * 60, 195 + r * 60
            f = tuple(int(a + (b - a) * k / 6) for a, b in zip(hexrgb(YEL), hexrgb(PANEL)))
            rrect(d, (x, y, x + 56, y + 56), 9, fill=f, outline=LINE, width=2)
            text(d, (x + 28, y + 28), str(k * 28), font(18, "semi"), BG if k < 3 else TEXT, "mm")
    save(im, JUICE, "curve", lang)


def hexrgb(c):
    return tuple(c[:3]) if not isinstance(c, str) else tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


if __name__ == "__main__":
    for lang in LANGS:
        fig_window(lang); fig_bars(lang); fig_sent(lang); fig_curve(lang)
        t = D_TX[lang]
        steps(DAY, "seed", lang, t["t"], t["s"], [(a, b, c) for (a, b), c in zip(t["it"], (BLU, GRN, YEL, RED))], t["note"])
        shot(GRAV, lang, os.path.join(ROOT, "Slinglings", "market_assets", "screenshots", lang, "05_wisp.png"), "hint")
        shot(UTTT, lang, os.path.join(ROOT, "TicTacToe", "market_assets", "screenshots", lang, "3-ultimate.png"), "ultimate")
        shot(DAY, lang, os.path.join(ROOT, "Cardles", "market_assets", "screenshots", lang, "01-home.png"), "home")
        shot(JUICE, lang, os.path.join(ROOT, "Cubbles", "market_assets", "screenshots", lang, "03-combo.png"), "combo")
