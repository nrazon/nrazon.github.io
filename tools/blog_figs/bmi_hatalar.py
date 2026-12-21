# -*- coding: utf-8 -*-
"""bmi-common-mistakes-limits (K1) sekilleri: birim hatalari + makullük kontrolu. Kullanim: py -3 -X utf8 tools/blog_figs/bmi_hatalar.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

PID = "bmi-common-mistakes-limits"
TX = {
    "en": dict(t1="Two unit slips that wreck BMI", s1="Same person each time; the left value is right, the right one is what the slip produces", c=["154 lb typed into the kilogram field", "5.9 ft read as 5 ft 9 in"], d=["154 lb, 175 cm", "70 kg, 175 cm"], e=["154 kg, 175 cm", "70 kg, 179.8 cm (5.9 ft = 70.8 in)"], ok="correct", bad="wrong", u="BMI",
               t2="A one-minute sanity check", s2="Height squared times 22 gives a weight with BMI 22", st=["1.75 m x 1.75 m", "x 22", "about 67 kg"], r1="If your weight is far from this, recheck the units first", r2="BMI below about 10 or above about 60 is almost certainly a typing error", w="Waist rule of thumb: below half your height (175 cm: under 87.5 cm)"),
    "tr": dict(t1="BMI'yi bozan iki birim hatası", s1="Her seferinde aynı kişi; soldaki doğru değer, sağdaki hatanın ürettiği değer", c=["154 lb kilogram alanına yazıldı", "5,9 ft, 5 ft 9 in sanıldı"], d=["154 lb, 175 cm", "70 kg, 175 cm"], e=["154 kg, 175 cm", "70 kg, 179,8 cm (5,9 ft = 70,8 in)"], ok="doğru", bad="yanlış", u="BMI",
               t2="Bir dakikalık makullük kontrolü", s2="Boyun karesi çarpı 22, BMI'si 22 olan kiloyu verir", st=["1,75 m x 1,75 m", "x 22", "yaklaşık 67 kg"], r1="Kilon bundan çok uzaksa önce birimleri yeniden kontrol et", r2="BMI'nin 10'un altında ya da 60'ın üstünde çıkması hemen her zaman yazım hatasıdır", w="Bel kuralı: boyunun yarısından az (175 cm için 87,5 cm altı)"),
    "es": dict(t1="Dos errores de unidades que arruinan el IMC", s1="La misma persona cada vez; a la izquierda el valor correcto, a la derecha lo que produce el error", c=["154 lb escritas en el campo de kilogramos", "5,9 ft leídos como 5 ft 9 in"], d=["154 lb, 175 cm", "70 kg, 175 cm"], e=["154 kg, 175 cm", "70 kg, 179,8 cm (5,9 ft = 70,8 in)"], ok="correcto", bad="incorrecto", u="IMC",
               t2="Una comprobación de un minuto", s2="Altura al cuadrado por 22 da un peso con IMC 22", st=["1,75 m x 1,75 m", "x 22", "unos 67 kg"], r1="Si tu peso está muy lejos de esto, revisa primero las unidades", r2="Un IMC por debajo de 10 o por encima de 60 casi seguro es un error de tecleo", w="Regla de la cintura: menos de la mitad de tu altura (175 cm: menos de 87,5 cm)"),
    "pt": dict(t1="Dois erros de unidade que estragam o IMC", s1="A mesma pessoa em cada caso; à esquerda o valor certo, à direita o que o erro produz", c=["154 lb digitadas no campo de quilogramas", "5,9 ft lidos como 5 ft 9 in"], d=["154 lb, 175 cm", "70 kg, 175 cm"], e=["154 kg, 175 cm", "70 kg, 179,8 cm (5,9 ft = 70,8 in)"], ok="certo", bad="errado", u="IMC",
               t2="Uma checagem de um minuto", s2="Altura ao quadrado vezes 22 dá um peso com IMC 22", st=["1,75 m x 1,75 m", "x 22", "cerca de 67 kg"], r1="Se seu peso está muito longe disso, reconfira as unidades primeiro", r2="IMC abaixo de 10 ou acima de 60 quase certamente é erro de digitação", w="Regra da cintura: menos da metade da sua altura (175 cm: abaixo de 87,5 cm)"),
}
GRN, RED, BLU, YEL = (30, 190, 150), (240, 82, 82), (66, 133, 244), (255, 196, 60)


def dec(v, lang):
    return f"{v:.1f}".replace(".", ",") if lang != "en" else f"{v:.1f}"


def fig_units(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t1"], font(38, "bold")); text(d, (60, 92), t["s1"], font(22), DIM)
    vals = [(154 * 0.45359237 / 1.75 ** 2, 154 / 1.75 ** 2), (70 / 1.75 ** 2, 70 / (5.9 * 12 * 0.0254) ** 2)]
    for i in range(2):
        y = 160 + i * 235
        text(d, (60, y), t["c"][i], font(30, "bold"), TEXT, "lm")
        for j, (inp, v, col, tag) in enumerate(((t["d"][i], vals[i][0], GRN, t["ok"]), (t["e"][i], vals[i][1], RED, t["bad"]))):
            x = 60 + j * 560
            rrect(d, (x, y + 30, x + 520, y + 190), 18, fill=PANEL, outline=col, width=3)
            text(d, (x + 20, y + 60), inp, font(22, "semi"), DIM, "lm")
            text(d, (x + 20, y + 125), dec(v, lang), font(62, "bold"), col, "lm"); text(d, (x + 190, y + 140), t["u"], font(24), DIM, "lm")
            text(d, (x + 500, y + 60), tag, font(24, "bold"), col, "rm")
    save(im, PID, "units", lang)


def fig_sanity(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t2"], font(38, "bold")); text(d, (60, 92), t["s2"], font(24), DIM)
    xs = [60, 420, 780]; w = 330
    for i, (x, s) in enumerate(zip(xs, t["st"])):
        rrect(d, (x, 170, x + w, 270), 18, fill=PANEL, outline=BLU if i < 2 else GRN, width=3)
        text(d, (x + w / 2, 220), s, font(30, "bold"), TEXT if i < 2 else GRN, "mm")
        if i < 2:
            d.polygon([((xs[i + 1] - 26) * S, 210 * S), ((xs[i + 1] - 8) * S, 220 * S), ((xs[i + 1] - 26) * S, 230 * S)], fill=DIM)
    for k, (txt, col) in enumerate(((t["r1"], YEL), (t["r2"], RED), (t["w"], BLU))):
        y = 330 + k * 100
        rrect(d, (60, y, 1140, y + 76), 16, fill=PANEL, outline=col, width=3)
        ls = wrap(d, txt, font(24, "semi"), 1040)
        for q, ln in enumerate(ls): text(d, (84, y + 38 - 15 * (len(ls) - 1) + q * 30), ln, font(24, "semi"), TEXT, "lm")
    save(im, PID, "sanity", lang)


for lg in TX:
    fig_units(lg); fig_sanity(lg)
print("tamam")
