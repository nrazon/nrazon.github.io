# -*- coding: utf-8 -*-
"""new-year-first-last-time-zones (K61) sekilleri: 26 saatlik gece yarisi cizelgesi + 'ayni anda iki takvim gunu'. Kullanim: py -3 -X utf8 tools/blog_figs/new_year_first_last_time_zones.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

PID = "new-year-first-last-time-zones"
TX = {
    "en": dict(t1="The new year walks around the planet in 26 hours", s1="Local midnight of January 1st, 2027, shown on the UTC clock", a="10:00 UTC, 31 Dec", b="12:00 UTC, 1 Jan", utc="00:00 UTC", me="Istanbul",
               t2="Same instant, two calendar days", s2="10:00 UTC on December 31st, 2026", same="at the same moment", note="Kiritimati is +14, Honolulu is -10: 24 hours apart.", d1="1 Jan 2027", d2="31 Dec 2026", z1="Kiritimati, UTC+14", z2="Honolulu, UTC-10"),
    "tr": dict(t1="Yeni yıl gezegeni 26 saatte dolaşır", s1="2027 yılbaşının yerel gece yarıları, UTC saatine göre", a="10:00 UTC, 31 Ara", b="12:00 UTC, 1 Oca", utc="00:00 UTC", me="İstanbul",
               t2="Aynı an, iki ayrı takvim günü", s2="31 Aralık 2026, saat 10:00 UTC", same="aynı anda", note="Kiritimati +14, Honolulu -10: aralarında 24 saat var.", d1="1 Oca 2027", d2="31 Ara 2026", z1="Kiritimati, UTC+14", z2="Honolulu, UTC-10"),
    "es": dict(t1="El año nuevo da la vuelta al planeta en 26 horas", s1="Medianoche local del 1 de enero de 2027, en el reloj UTC", a="10:00 UTC, 31 dic", b="12:00 UTC, 1 ene", utc="00:00 UTC", me="Estambul",
               t2="El mismo instante, dos días del calendario", s2="10:00 UTC del 31 de diciembre de 2026", same="en el mismo instante", note="Kiritimati es +14, Honolulu es -10: 24 horas de diferencia.", d1="1 ene 2027", d2="31 dic 2026", z1="Kiritimati, UTC+14", z2="Honolulu, UTC-10"),
    "pt": dict(t1="O ano novo dá a volta ao planeta em 26 horas", s1="Meia-noite local de 1º de janeiro de 2027, no relógio UTC", a="10:00 UTC, 31 dez", b="12:00 UTC, 1 jan", utc="00:00 UTC", me="Istambul",
               t2="O mesmo instante, dois dias do calendário", s2="10:00 UTC de 31 de dezembro de 2026", same="no mesmo instante", note="Kiritimati é +14, Honolulu é -10: 24 horas de diferença.", d1="1 jan 2027", d2="31 dez 2026", z1="Kiritimati, UTC+14", z2="Honolulu, UTC-10"),
}
# (saat, ad, sapma, taraf, seviye, hizalama, vurgu)  saat: 31 Aralik 10:00 UTC'den itibaren
PTS = [(0, "Kiritimati", "+14", "up", 2, "l"), (0.25, "Chatham", "+13:45", "dn", 1, "l"), (1, "Auckland", "+13", "up", 1, "l"), (2, "Fiji", "+12", "up", 0, "l"), (3, "Sydney", "+11", "dn", 0, "l"),
       (8.25, "Kathmandu", "+5:45", "dn", 1, "r"), (8.5, "Kolkata", "+5:30", "up", 0, "l"), (11, "*", "+3", "up", 1, "c"), (19, "New York", "-5", "up", 0, "c"),
       (24, "Honolulu", "-10", "dn", 0, "r"), (25, "Pago Pago", "-11", "up", 0, "r"), (26, "UTC-12", "-12", "up", 1, "r")]
X0, X1, AY = 90, 1110, 385


def lerp(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
def colr(h): return lerp((255, 140, 66), (30, 190, 200), h / 26) if h < 13 else lerp((30, 190, 200), (140, 120, 255), (h - 13) / 13)


def fig_line(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t1"], font(38, "bold")); text(d, (60, 92), t["s1"], font(24), DIM)
    d.line([(X0 * S, AY * S), (X1 * S, AY * S)], fill=LINE, width=4 * S)
    fx = lambda h: X0 + (X1 - X0) * h / 26
    text(d, (X0, 630), t["a"], font(22, "semi"), DIM, "la"); text(d, (X1, 630), t["b"], font(22, "semi"), DIM, "ra")
    # UTC gece yarisi isareti (saat 14)
    ux = fx(14); d.line([(ux * S, (AY - 14) * S), (ux * S, (AY + 14) * S)], fill=TEXT, width=3 * S); text(d, (ux, AY + 22), t["utc"], font(20, "semi"), DIM, "ma")
    for h, name, off, side, lvl, al in PTS:
        x = fx(h); c = colr(h); nm = t["me"] if name == "*" else name
        f1, f2 = font(22, "bold"), font(20)
        w = max(d.textlength(nm, font=f1), d.textlength("UTC" + off, font=f2)) / S + 28; hh = 62
        y_top = AY - 30 - 70 * lvl - hh if side == "up" else AY + 30 + 70 * lvl
        bx = x - 14 if al == "l" else (x + 14 - w if al == "r" else x - w / 2)
        ly0, ly1 = (y_top + hh, AY) if side == "up" else (AY, y_top)
        d.line([(x * S, ly0 * S), (x * S, ly1 * S)], fill=c, width=2 * S)
        rrect(d, (bx, y_top, bx + w, y_top + hh), 14, fill=PANEL, outline=c, width=3 if name == "*" else 2)
        text(d, (bx + w / 2, y_top + 21), nm, f1, TEXT, "mm"); text(d, (bx + w / 2, y_top + 44), "UTC" + off, f2, c, "mm")
        d.ellipse([(x - 9) * S, (AY - 9) * S, (x + 9) * S, (AY + 9) * S], fill=c, outline=BG, width=3 * S)
    save(im, PID, "line", lang)


def fig_days(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t2"], font(38, "bold")); text(d, (60, 92), t["s2"], font(24), DIM)
    for x0, c, dt, z in ((60, (255, 140, 66), t["d1"], t["z1"]), (740, (140, 120, 255), t["d2"], t["z2"])):
        rrect(d, (x0, 190, x0 + 400, 520), 26, fill=PANEL, outline=c, width=4)
        text(d, (x0 + 200, 252), z, font(28, "semi"), DIM, "mm")
        text(d, (x0 + 200, 355), "00:00", font(110, "bold"), TEXT, "mm")
        rrect(d, (x0 + 70, 430, x0 + 330, 490), 30, fill=c)
        text(d, (x0 + 200, 460), dt, font(30, "bold"), (20, 24, 41), "mm")
    text(d, (600, 330), "=", font(90, "bold"), (255, 196, 60), "mm"); text(d, (600, 398), t["same"], font(20, "semi"), (255, 196, 60), "mm")
    text(d, (600, 600), t["note"], font(26), DIM, "mm")
    save(im, PID, "days", lang)


for lg in TX:
    fig_line(lg); fig_days(lg)
print("tamam")
