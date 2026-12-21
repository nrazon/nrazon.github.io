# -*- coding: utf-8 -*-
"""leap-day-birthday-age (K8) sekilleri: artik yil karar semasi + 4 yillik dongu (1.461 gun). Kullanim: py -3 -X utf8 tools/blog_figs/leap_day_birthday_age.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

PID = "leap-day-birthday-age"
TX = {
    "en": dict(t1="Is it a leap year? Three questions", s1="Ask them in this order and stop at the first answer", q=["Divisible by 4?", "Divisible by 100?", "Divisible by 400?"], yes="yes", no="no", leap="Leap year", notleap="Not a leap year",
               t2="A four-year cycle has 1,461 days", s2="Three years of 365 days and one of 366: only one day is 29 February", yr="Year", days="days", dot="birthday: 28 Feb or 1 Mar", d29="29 Feb: the real birthday"),
    "tr": dict(t1="Artık yıl mı? Üç soru", s1="Bu sırayla sor ve ilk cevapta dur", q=["4'e bölünüyor mu?", "100'e bölünüyor mu?", "400'e bölünüyor mu?"], yes="evet", no="hayır", leap="Artık yıl", notleap="Artık yıl değil",
               t2="Dört yıllık döngüde 1.461 gün vardır", s2="365 günlük üç yıl ve 366 günlük bir yıl: yalnız bir gün 29 Şubat", yr="Yıl", days="gün", dot="kutlama: 28 Şubat ya da 1 Mart", d29="29 Şubat: gerçek doğum günü"),
    "es": dict(t1="¿Es año bisiesto? Tres preguntas", s1="Hazlas en este orden y detente en la primera respuesta", q=["¿Es divisible por 4?", "¿Es divisible por 100?", "¿Es divisible por 400?"], yes="sí", no="no", leap="Año bisiesto", notleap="No es bisiesto",
               t2="Un ciclo de cuatro años tiene 1.461 días", s2="Tres años de 365 días y uno de 366: solo un día es 29 de febrero", yr="Año", days="días", dot="cumpleaños: 28 feb o 1 mar", d29="29 feb: el cumpleaños real"),
    "pt": dict(t1="É ano bissexto? Três perguntas", s1="Faça-as nesta ordem e pare na primeira resposta", q=["Divisível por 4?", "Divisível por 100?", "Divisível por 400?"], yes="sim", no="não", leap="Ano bissexto", notleap="Não é bissexto",
               t2="Um ciclo de quatro anos tem 1.461 dias", s2="Três anos de 365 dias e um de 366: só um dia é 29 de fevereiro", yr="Ano", days="dias", dot="aniversário: 28 fev ou 1º mar", d29="29 fev: o aniversário de verdade"),
}
GREEN, RED, ORG, YEL = (30, 190, 150), (240, 82, 82), (255, 140, 66), (255, 196, 60)


def arrow(d, x0, y0, x1, y1, c=DIM):
    d.line([(x0 * S, y0 * S), (x1 * S, y1 * S)], fill=c, width=3 * S)
    if x1 != x0:
        d.polygon([((x1 - 12) * S, (y1 - 9) * S), (x1 * S, y1 * S), ((x1 - 12) * S, (y1 + 9) * S)], fill=c)
    else:
        d.polygon([((x1 - 9) * S, (y1 - 12) * S), (x1 * S, y1 * S), ((x1 + 9) * S, (y1 - 12) * S)], fill=c)


def fig_flow(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t1"], font(38, "bold")); text(d, (60, 92), t["s1"], font(24), DIM)
    xs = [60, 440, 820]; w, h, y = 320, 100, 170
    for i, x in enumerate(xs):
        rrect(d, (x, y, x + w, y + h), 20, fill=PANEL, outline=YEL, width=3)
        text(d, (x + w / 2, y + h / 2), t["q"][i], font(30, "bold"), TEXT, "mm")
        if i < 2:
            arrow(d, x + w, y + h / 2, xs[i + 1] - 4, y + h / 2); text(d, (x + w + 30, y + h / 2 - 26), t["yes"], font(22, "semi"), GREEN, "mm")
    def out(cx, label, ex, ok, lab):
        c = GREEN if ok else RED
        arrow(d, cx, y + h, cx, 360, c); text(d, (cx + 26, y + h + 50), lab, font(22, "semi"), c, "lm")
        rrect(d, (cx - 150, 366, cx + 150, 486), 20, fill=PANEL, outline=c, width=3)
        text(d, (cx, 408), label, font(28, "bold"), TEXT, "mm"); text(d, (cx, 450), ex, font(30, "bold"), c, "mm")
    out(xs[0] + w / 2, t["notleap"], "2026", False, t["no"])
    out(xs[1] + w / 2, t["leap"], "2028", True, t["no"])
    # 3. soru: evet -> artik (2000), hayir -> degil (1900)
    cx = xs[2] + w / 2
    for dx, lab, ok, ex, label in ((-95, t["yes"], True, "2000", t["leap"]), (95, t["no"], False, "1900", t["notleap"])):
        c = GREEN if ok else RED; bx = cx + dx
        arrow(d, bx, y + h, bx, 360, c); text(d, (bx + (-16 if dx < 0 else 16), y + h + 50), lab, font(22, "semi"), c, "rm" if dx < 0 else "lm")
        rrect(d, (bx - 92, 366, bx + 92, 486), 20, fill=PANEL, outline=c, width=3)
        text(d, (bx, 396), label, font(21, "bold"), TEXT, "mm"); text(d, (bx, 448), ex, font(30, "bold"), c, "mm")
    save(im, PID, "flow", lang)


def fig_cycle(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t2"], font(38, "bold")); text(d, (60, 92), t["s2"], font(24), DIM)
    n, gap = 4, 24; w = (W - 120 - gap * (n - 1)) / n; y0, y1 = 190, 450
    for i in range(n):
        x0 = 60 + i * (w + gap); leap = i == 3; c = YEL if leap else (66, 133, 244)
        rrect(d, (x0, y0, x0 + w, y1), 22, fill=PANEL, outline=c, width=4 if leap else 3)
        text(d, (x0 + w / 2, y0 + 44), f"{t['yr']} {i + 1}", font(28, "semi"), DIM, "mm")
        text(d, (x0 + w / 2, y0 + 130), "366" if leap else "365", font(80, "bold"), YEL if leap else TEXT, "mm")
        text(d, (x0 + w / 2, y0 + 192), t["days"], font(26), DIM, "mm")
        dc = YEL if leap else ORG
        d.ellipse([(x0 + w / 2 - 14) * S, (y1 + 38 - 14) * S, (x0 + w / 2 + 14) * S, (y1 + 38 + 14) * S], fill=dc)
        lab = t["d29"] if leap else t["dot"]
        for k, ln in enumerate(wrap(d, lab, font(20), w + gap + 30)): text(d, (x0 + w / 2, y1 + 72 + k * 27), ln, font(20), dc, "mm")
    text(d, (W / 2, 610), "3 × 365 + 366 = 1.461" if lang != "en" else "3 × 365 + 366 = 1,461", font(34, "bold"), TEXT, "mm")
    save(im, PID, "cycle", lang)


for lg in TX:
    fig_flow(lg); fig_cycle(lg)
print("tamam")
