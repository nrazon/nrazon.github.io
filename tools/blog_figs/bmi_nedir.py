# -*- coding: utf-8 -*-
"""what-is-bmi-how-to-read-it (K13) sekilleri: WHO skalasi + olcum hatasi duyarliligi. Kullanim: py -3 -X utf8 tools/blog_figs/bmi_nedir.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

PID = "what-is-bmi-how-to-read-it"
TX = {
    "en": dict(t1="The WHO adult BMI scale", s1="Two examples from the article marked on the scale", g=["Thinness", "Normal", "Overweight", "Obesity I", "Obesity II", "III"], ex=["70 kg, 175 cm", "100 kg, 175 cm"],
               t2="Small errors move the number", s2="Both examples are from the article", a="Weight: 1 kg more", a2="at 1.70 m tall", b="Height: 1 cm more", b2="at 70 kg", unit="BMI", pt="points"),
    "tr": dict(t1="Yetişkinler için WHO BMI ölçeği", s1="Yazıdaki iki örnek ölçek üzerinde işaretli", g=["Zayıflık", "Normal", "Fazla kilolu", "Obezite I", "Obezite II", "III"], ex=["70 kg, 175 cm", "100 kg, 175 cm"],
               t2="Küçük hatalar sayıyı oynatır", s2="İki örnek de yazıdan", a="Kilo: 1 kg fazla", a2="boy 1,70 m iken", b="Boy: 1 cm fazla", b2="70 kg iken", unit="BMI", pt="puan"),
    "es": dict(t1="La escala de IMC de la OMS para adultos", s1="Dos ejemplos del artículo marcados en la escala", g=["Delgadez", "Normal", "Sobrepeso", "Obesidad I", "Obesidad II", "III"], ex=["70 kg, 175 cm", "100 kg, 175 cm"],
               t2="Los pequeños errores mueven el número", s2="Ambos ejemplos son del artículo", a="Peso: 1 kg más", a2="con 1,70 m de altura", b="Altura: 1 cm más", b2="con 70 kg", unit="IMC", pt="puntos"),
    "pt": dict(t1="A escala de IMC da OMS para adultos", s1="Dois exemplos do artigo marcados na escala", g=["Magreza", "Normal", "Sobrepeso", "Obesidade I", "Obesidade II", "III"], ex=["70 kg, 175 cm", "100 kg, 175 cm"],
               t2="Pequenos erros mexem no número", s2="Os dois exemplos são do artigo", a="Peso: 1 kg a mais", a2="com 1,70 m de altura", b="Altura: 1 cm a mais", b2="com 70 kg", unit="IMC", pt="pontos"),
}
BANDS = [(15, 16, (120, 150, 230)), (16, 17, (90, 135, 235)), (17, 18.5, (66, 133, 244)), (18.5, 25, (30, 190, 150)), (25, 30, (255, 196, 60)), (30, 35, (255, 140, 66)), (35, 40, (240, 100, 82)), (40, 42, (200, 60, 90))]
X0, X1, LO, HI = 60, 1140, 15.0, 42.0


def px(v):
    return X0 + (v - LO) / (HI - LO) * (X1 - X0)


def dec(v, lang, nd=1):
    from decimal import Decimal, ROUND_HALF_UP
    s = str(Decimal(repr(round(v, 6))).quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP))
    return s.replace(".", ",") if lang != "en" else s


def fig_scale(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t1"], font(38, "bold")); text(d, (60, 92), t["s1"], font(24), DIM)
    y0, y1 = 330, 400
    for a, b, c in BANDS:
        d.rectangle([px(a) * S, y0 * S, (px(b) - 2) * S, y1 * S], fill=c)
    for v in (16, 17, 18.5, 25, 30, 35, 40):
        text(d, (px(v), y1 + 24), (f"{v:g}").replace(".", ",") if lang != "en" else f"{v:g}", font(24, "bold"), TEXT, "mm")
    groups = [(15, 18.5, t["g"][0], BANDS[2][2]), (18.5, 25, t["g"][1], BANDS[3][2]), (25, 30, t["g"][2], BANDS[4][2]), (30, 35, t["g"][3], BANDS[5][2]), (35, 40, t["g"][4], BANDS[6][2]), (40, 42, t["g"][5], BANDS[7][2])]
    for a, b, lab, c in groups:
        text(d, ((px(a) + px(b)) / 2, y1 + 78), lab, font(24 if b - a > 2 else 22, "semi"), c, "mm")
    for v, lab in ((22.86, t["ex"][0]), (32.65, t["ex"][1])):
        x = px(v)
        d.polygon([((x - 14) * S, 262 * S), ((x + 14) * S, 262 * S), (x * S, 294 * S)], fill=TEXT)
        d.line([(x * S, 294 * S), (x * S, y0 * S)], fill=TEXT, width=3 * S)
        text(d, (x, 224), f"{dec(v, lang)}", font(34, "bold"), TEXT, "mm"); text(d, (x, 188), lab, font(22), DIM, "mm")
    save(im, PID, "scale", lang)


def fig_sens(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t2"], font(38, "bold")); text(d, (60, 92), t["s2"], font(24), DIM)
    cases = [(t["a"], t["a2"], 70 / 1.70 ** 2, 71 / 1.70 ** 2, (66, 133, 244)), (t["b"], t["b2"], 70 / 1.70 ** 2, 70 / 1.71 ** 2, (255, 140, 66))]
    for i, (h, sub, v0, v1, c) in enumerate(cases):
        x0 = 60 + i * 560
        rrect(d, (x0, 160, x0 + 520, 560), 24, fill=PANEL, outline=c, width=3)
        text(d, (x0 + 260, 205), h, font(32, "bold"), TEXT, "mm"); text(d, (x0 + 260, 245), sub, font(24), DIM, "mm")
        text(d, (x0 + 130, 360), dec(v0, lang), font(70, "bold"), TEXT, "mm"); text(d, (x0 + 130, 420), t["unit"], font(24), DIM, "mm")
        text(d, (x0 + 260, 360), "→", font(60, "bold"), DIM, "mm")
        text(d, (x0 + 390, 360), dec(v1, lang), font(70, "bold"), c, "mm"); text(d, (x0 + 390, 420), t["unit"], font(24), DIM, "mm")
        dv = v1 - v0
        text(d, (x0 + 260, 500), ("+" if dv > 0 else "-") + dec(abs(dv), lang, 2) + " " + t["pt"], font(32, "bold"), c, "mm")
    save(im, PID, "sens", lang)


for lg in TX:
    fig_scale(lg); fig_sens(lg)
print("tamam")
