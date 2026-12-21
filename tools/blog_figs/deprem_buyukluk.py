# -*- coding: utf-8 -*-
"""earthquake-magnitude-vs-intensity (K2) sekilleri: enerji merdiveni + 'tek buyuklukte cok siddet' halkalari. Kullanim: py -3 -X utf8 tools/blog_figs/deprem_buyukluk.py"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from PIL import ImageDraw

PID = "earthquake-magnitude-vs-intensity"
TX = {
    "en": dict(t1="Each magnitude step multiplies the energy", s1="Relative energy released (magnitude 4.0 = 1)", unit="M", note="Axis is logarithmic: every step up is about 32 times more energy.",
               t2="One earthquake, one magnitude, many intensities", s2="Schematic, not a real map", mag="Magnitude 6.0", magsub="one number for the whole event",
               rings=["Strong shaking, damage", "Felt by everyone", "Felt indoors", "Barely felt"], int_lbl="Intensity (MMI)"),
    "tr": dict(t1="Büyüklükteki her adım enerjiyi katlar", s1="Açığa çıkan göreli enerji (büyüklük 4,0 = 1)", unit="M", note="Eksen logaritmiktir: her basamak yaklaşık 32 kat daha fazla enerji demektir.",
               t2="Bir deprem, tek büyüklük, çok sayıda şiddet", s2="Şematik çizim, gerçek harita değildir", mag="Büyüklük 6,0", magsub="tüm olay için tek sayı",
               rings=["Güçlü sarsıntı, hasar", "Herkes hisseder", "İç mekânda hissedilir", "Güçlükle hissedilir"], int_lbl="Şiddet (MMI)"),
    "es": dict(t1="Cada paso de magnitud multiplica la energía", s1="Energía liberada relativa (magnitud 4,0 = 1)", unit="M", note="El eje es logarítmico: cada paso son unas 32 veces más energía.",
               t2="Un sismo, una magnitud, muchas intensidades", s2="Esquema, no un mapa real", mag="Magnitud 6,0", magsub="un solo número para todo el evento",
               rings=["Sacudida fuerte, daños", "La sienten todos", "Se siente en interiores", "Apenas se siente"], int_lbl="Intensidad (MMI)"),
    "pt": dict(t1="Cada passo de magnitude multiplica a energia", s1="Energia liberada relativa (magnitude 4,0 = 1)", unit="M", note="O eixo é logarítmico: cada passo são cerca de 32 vezes mais energia.",
               t2="Um terremoto, uma magnitude, várias intensidades", s2="Esquema, não um mapa real", mag="Magnitude 6,0", magsub="um número só para todo o evento",
               rings=["Tremor forte, danos", "Todos sentem", "Sentido em ambientes fechados", "Quase não se sente"], int_lbl="Intensidade (MMI)"),
}
BAR = [(66, 133, 244), (30, 190, 200), (255, 196, 60), (255, 140, 66), (240, 82, 82)]


def fmt(n, lang):
    s = f"{n:,.0f}"
    return s.replace(",", ".") if lang in ("tr", "es", "pt") else s


def fig_energy(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 44), t["t1"], font(38, "bold")); text(d, (60, 96), t["s1"], font(24), DIM)
    base, top, left, right = 560, 175, 110, 1140
    d.line([(left * S, base * S), (right * S, base * S)], fill=LINE, width=2 * S)
    n, gap = 5, 40; bw = (right - left - gap * (n + 1)) / n
    for i in range(n):
        val = 32 ** i if i else 1
        val = round(10 ** (1.5 * i))                        # 1, 32, 1000, 31623, 1000000
        h = (base - top) * (i + 0.12) / (4 + 0.12)
        x0 = left + gap + i * (bw + gap)
        rrect(d, (x0, base - h, x0 + bw, base), 10, fill=BAR[i])
        text(d, (x0 + bw / 2, base - h - 14), fmt(val, lang) + "×", font(30, "bold"), anchor="ms")
        text(d, (x0 + bw / 2, base + 14), f"{t['unit']} {4 + i}.0".replace(".", "," if lang != "en" else "."), font(28, "semi"), anchor="ma")
    text(d, (60, 628), t["note"], font(22), DIM)
    save(im, PID, "energy", lang)


def fig_rings(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 44), t["t2"], font(38, "bold")); text(d, (60, 96), t["s2"], font(24), DIM)
    cx, cy = 330, 415
    radii = [48, 105, 165, 225]; cols = [(240, 82, 82), (255, 140, 66), (255, 196, 60), (30, 190, 200)]; roman = ["VIII", "VI", "IV", "II"]
    for r, c in reversed(list(zip(radii, cols))):
        mix = tuple(int(BG[k] * 0.55 + c[k] * 0.45) for k in range(3))
        d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=mix, outline=c, width=3 * S)
    # merkez: yildiz
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5; rr = 22 if k % 2 == 0 else 9
        pts.append(((cx + rr * math.cos(a)) * S, (cy + rr * math.sin(a)) * S))
    d.polygon(pts, fill=(255, 255, 255))
    # sag taraf: aciklama satirlari
    x = 720
    text(d, (x, 175), t["mag"], font(44, "bold"), (255, 196, 60)); text(d, (x, 232), t["magsub"], font(24), DIM)
    text(d, (x, 300), t["int_lbl"], font(26, "semi"), DIM)
    for i, (rm, c, lbl) in enumerate(zip(roman, cols, t["rings"])):
        y = 345 + i * 66
        rrect(d, (x, y, x + 96, y + 50), 12, fill=c)
        text(d, (x + 48, y + 25), rm, font(26, "bold"), (20, 24, 41), anchor="mm")
        text(d, (x + 116, y + 25), lbl, font(26), anchor="lm")
    save(im, PID, "rings", lang)


for lg in TX:
    fig_energy(lg); fig_rings(lg)
print("tamam")
