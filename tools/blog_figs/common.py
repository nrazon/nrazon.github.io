# -*- coding: utf-8 -*-
"""Blog sekilleri icin ortak cizim yardimcilari (Pillow). Sekiller koyu kart zeminli ve KENDI KENDINE yeterli: site temasi acik ya da koyu olsa da okunur.
Her sekil dile gore ayri uretilir (blog/img/<yazi-id>/<ad>.<dil>.webp); metinler sekil betiginde dil sozlugunde durur."""
import os
from PIL import Image, ImageDraw, ImageFont

G = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONTS = r"C:\Windows\Fonts"
BG, PANEL, TEXT, DIM, LINE = (30, 36, 64), (37, 44, 77), (243, 244, 250), (169, 176, 207), (70, 79, 120)
W, H, S = 1200, 675, 2          # cikti boyutu ve asiri ornekleme katsayisi


def font(size, weight="regular"):
    name = {"regular": "segoeui.ttf", "semi": "segoeuisl.ttf" if False else "seguisb.ttf", "bold": "segoeuib.ttf"}[weight]
    return ImageFont.truetype(os.path.join(FONTS, name), int(size * S))


def canvas():
    im = Image.new("RGB", (W * S, H * S), BG)
    return im, ImageDraw.Draw(im)


def text(d, xy, s, f, fill=TEXT, anchor="la"):
    d.text((xy[0] * S, xy[1] * S), s, font=f, fill=fill, anchor=anchor)


def rrect(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle([v * S for v in box], radius=r * S, fill=fill, outline=outline, width=int(width * S))


def wrap(d, s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) / S <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines


def save(im, pid, name, lang):
    out = os.path.join(G, "blog", "img", pid)
    os.makedirs(out, exist_ok=True)
    im.resize((W, H), Image.LANCZOS).save(os.path.join(out, f"{name}.{lang}.webp"), "WEBP", quality=88, method=6)
