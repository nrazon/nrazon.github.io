# -*- coding: utf-8 -*-
"""how-to-calculate-age-exact (K6) sekilleri: ondalik cikarma + odunc alma, ileri sayarak dogrulama. Kullanim: py -3 -X utf8 tools/blog_figs/how_to_calculate_age_exact.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

PID = "how-to-calculate-age-exact"
TX = {
    "en": dict(t1="Exact age by hand: subtract, borrow, subtract", s1="Born 14 Aug 1995, today is 10 Nov 2026", cols=["Day", "Month", "Year"], rows=["Today", "Born", "Age"],
               n1="Days: 10 is less than 14, so borrow a month: 10 + 31 (October) = 41, and 41 - 14 = 27", n2="Months: 11 - 1 borrowed = 10, and 10 - 8 = 2", n3="Years: 2026 - 1995 = 31",
               t2="Check it by counting forward", s2="Add the result back to the birth date: you must land on today", f=["14 Aug 1995", "14 Aug 2026", "14 Oct 2026", "10 Nov 2026"], adds=["+ 31 years", "+ 2 months", "+ 27 days"], res="31 years, 2 months, 27 days"),
    "tr": dict(t1="Elle tam yaş: çıkar, ödünç al, çıkar", s1="14 Ağu 1995 doğumlu, bugün 10 Kas 2026", cols=["Gün", "Ay", "Yıl"], rows=["Bugün", "Doğum", "Yaş"],
               n1="Günler: 10, 14'ten küçük, o hâlde bir ay ödünç al: 10 + 31 (Ekim) = 41 ve 41 - 14 = 27", n2="Aylar: 11 - 1 ödünç = 10 ve 10 - 8 = 2", n3="Yıllar: 2026 - 1995 = 31",
               t2="İleri sayarak doğrula", s2="Sonucu doğum tarihine ekle: bugüne varmalısın", f=["14 Ağu 1995", "14 Ağu 2026", "14 Eki 2026", "10 Kas 2026"], adds=["+ 31 yıl", "+ 2 ay", "+ 27 gün"], res="31 yıl, 2 ay, 27 gün"),
    "es": dict(t1="Edad exacta a mano: resta, pide prestado, resta", s1="Nació el 14 ago 1995, hoy es 10 nov 2026", cols=["Día", "Mes", "Año"], rows=["Hoy", "Nació", "Edad"],
               n1="Días: 10 es menor que 14, así que pedimos un mes: 10 + 31 (octubre) = 41, y 41 - 14 = 27", n2="Meses: 11 - 1 prestado = 10, y 10 - 8 = 2", n3="Años: 2026 - 1995 = 31",
               t2="Compruébalo contando hacia delante", s2="Suma el resultado a la fecha de nacimiento: debes llegar a hoy", f=["14 ago 1995", "14 ago 2026", "14 oct 2026", "10 nov 2026"], adds=["+ 31 años", "+ 2 meses", "+ 27 días"], res="31 años, 2 meses, 27 días"),
    "pt": dict(t1="Idade exata à mão: subtraia, peça emprestado, subtraia", s1="Nasceu em 14 ago 1995, hoje é 10 nov 2026", cols=["Dia", "Mês", "Ano"], rows=["Hoje", "Nasceu", "Idade"],
               n1="Dias: 10 é menor que 14, então pedimos um mês: 10 + 31 (outubro) = 41, e 41 - 14 = 27", n2="Meses: 11 - 1 emprestado = 10, e 10 - 8 = 2", n3="Anos: 2026 - 1995 = 31",
               t2="Confira contando para a frente", s2="Some o resultado à data de nascimento: você deve chegar a hoje", f=["14 ago 1995", "14 ago 2026", "14 out 2026", "10 nov 2026"], adds=["+ 31 anos", "+ 2 meses", "+ 27 dias"], res="31 anos, 2 meses, 27 dias"),
}
ORG, GRN, YEL, BLU = (255, 140, 66), (30, 190, 150), (255, 196, 60), (66, 133, 244)


def fig_borrow(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t1"], font(38, "bold")); text(d, (60, 92), t["s1"], font(24), DIM)
    xs = [300, 450, 630]; lx = 60
    for x, c in zip(xs, t["cols"]): text(d, (x, 150), c, font(24, "semi"), DIM, "mm")
    ys = [260, 350, 470]
    vals = [("10", "11", "2026"), ("14", "8", "1995"), ("27", "2", "31")]
    for r, (y, lab) in enumerate(zip(ys, t["rows"])):
        text(d, (lx, y), lab, font(30, "semi"), DIM, "lm")
        for c, x in enumerate(xs):
            col = GRN if r == 2 else TEXT
            text(d, (x, y), vals[r][c], font(56, "bold"), col, "mm")
        if r == 1: text(d, (190, y), "-", font(56, "bold"), DIM, "mm")
    d.line([(lx * S, 410 * S), (720 * S, 410 * S)], fill=LINE, width=3 * S)
    # odunc alma: gunler 10 -> 41, aylar 11 -> 10
    text(d, (xs[0], 205), "41", font(34, "bold"), ORG, "mm"); text(d, (xs[1], 205), "10", font(34, "bold"), ORG, "mm")
    d.line([((xs[0] - 34) * S, 244 * S), ((xs[0] + 34) * S, 260 * S)], fill=RED if False else (240, 82, 82), width=4 * S)
    d.line([((xs[1] - 24) * S, 244 * S), ((xs[1] + 24) * S, 260 * S)], fill=(240, 82, 82), width=4 * S)
    # sag panel: aciklamalar
    px = 780
    for (k, c), yy in zip((("n1", ORG), ("n2", ORG), ("n3", GRN)), (205, 330, 455)):
        for j, ln in enumerate(wrap(d, t[k], font(22), 370)): text(d, (px, yy + j * 29), ln, font(22), c)
    save(im, PID, "borrow", lang)


def fig_forward(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t2"], font(38, "bold")); text(d, (60, 92), t["s2"], font(24), DIM)
    xs = [150, 450, 750, 1050]; y = 290; cols = [BLU, YEL, ORG, GRN]
    for i in range(3):
        d.line([((xs[i] + 14) * S, y * S), ((xs[i + 1] - 14) * S, y * S)], fill=LINE, width=5 * S)
        text(d, ((xs[i] + xs[i + 1]) / 2, y - 40), t["adds"][i], font(28, "bold"), cols[i + 1], "mm")
    for x, f, c in zip(xs, t["f"], cols):
        d.ellipse([(x - 14) * S, (y - 14) * S, (x + 14) * S, (y + 14) * S], fill=c)
        text(d, (x, y + 52), f, font(26, "bold"), TEXT, "mm")
    rrect(d, (260, 440, 940, 520), 20, fill=PANEL, outline=GRN, width=3)
    text(d, (600, 480), t["res"], font(36, "bold"), GRN, "mm")
    save(im, PID, "forward", lang)


RED = (240, 82, 82)
for lg in TX:
    fig_borrow(lg); fig_forward(lg)
print("tamam")
