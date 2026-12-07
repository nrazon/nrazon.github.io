# -*- coding: utf-8 -*-
"""Blog kapak görselleri (metinsiz, 4 dilde ortak): blog/covers/<yazı-id>.webp (1200x630: og:image + büyük kart) ve <yazı-id>-sm.webp (600x315: liste kartı).
Her yazı için deterministik: ilk etiketin rengi + id özetiyle ton/şekil farkı; uygulama yazısında uygulama simgesi, diğerlerinde Nesim Apps işareti.
Özgün çizim kapak = ayrı iş (Trello). Kullanım: py -3 tools/gen_covers.py [--force]   (build_site.py çağırır; var olan dosya atlanır)."""
import colorsys
import hashlib
import importlib.util
import json
import os
import sys

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

TOOLS = os.path.dirname(os.path.abspath(__file__))
G = os.path.dirname(TOOLS)
OUT = os.path.join(G, "blog", "covers")
W, H = 1200, 630
PALETTE = {  # ilk etiket -> (renk A, renk B)
    "devlog": ("#2B2F8F", "#7B4DDB"), "algorithms": ("#0B6E8A", "#2F6FE0"), "android": ("#136F4A", "#2EB67D"), "ios": ("#202638", "#4A5878"),
    "history": ("#7A4A1E", "#D69A3A"), "earthquake": ("#7B2A1E", "#E5684F"), "tools": ("#0D6B63", "#21B5A3"), "astronomy": ("#0B1743", "#5A3DCB"),
    "compose": ("#0E5A8C", "#35B8F2"), "generation": ("#5B21B6", "#E04C9B"), "health": ("#A3123A", "#F4637F"), "game-design": ("#B03E0C", "#F29A1E"), "ads": ("#33405A", "#6B7A99"),
}


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def shift(rgb, dh, ds=1.0, dv=1.0):
    h, s, v = colorsys.rgb_to_hsv(*rgb)
    return colorsys.hsv_to_rgb((h + dh) % 1, min(1, s * ds), min(1, v * dv))


def rounded(im, r):
    im = im.convert("RGBA")
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, im.size[0] - 1, im.size[1] - 1), radius=int(im.size[0] * r), fill=255)
    im.putalpha(ImageChops.multiply(im.getchannel("A"), m))
    return im


def icon_for(app, home):
    if app:
        for cand in (os.path.join(G, app, "icon.png"), os.path.join(TOOLS, "cover_src", app + ".png")):
            if os.path.exists(cand):
                return rounded(Image.open(cand), .22)
    return rounded(Image.open(os.path.join(TOOLS, "cover_src", "logo.png")).crop((3, 3, 509, 509)), .2)


def make(pid, tags, app, home, tint):
    h = int(hashlib.md5(pid.encode()).hexdigest(), 16)
    ca, cb = PALETTE.get(tags[0] if tags else "devlog", PALETTE["devlog"])
    ca, cb = hexrgb(ca), hexrgb(cb)
    if app and tint:
        cb = hexrgb(tint)
        ca = shift(cb, 0, 1.0, .38)
    dh = ((h % 41) - 20) / 360
    ca, cb = shift(ca, dh), shift(cb, dh)
    ang = np.deg2rad(110 + (h >> 8) % 50)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    t = ((xx - W / 2) * np.cos(ang) + (yy - H / 2) * np.sin(ang)) / (abs(W * np.cos(ang)) + abs(H * np.sin(ang)))
    t = np.clip(t + .5, 0, 1)[..., None]
    img = np.array(ca, np.float32) * (1 - t) + np.array(cb, np.float32) * t
    for i in range(3):  # yumuşak ışık lekeleri
        cx, cy = (h >> (12 + i * 5)) % W, (h >> (20 + i * 4)) % H
        rr = 260 + (h >> (3 + i)) % 160
        g = np.exp(-(((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * (rr / 1.7) ** 2)))[..., None]
        img = img + g * (.22 if i else .30) * (1 - img)
    base = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).convert("RGBA")
    S = 2
    ov = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    kind = (h >> 4) % 3
    for i in range(5):  # büyük, silik şekiller
        cx, cy = ((h >> (6 + i * 7)) % (W + 200)) - 100, ((h >> (9 + i * 5)) % (H + 160)) - 80
        r = 70 + ((h >> (2 + i * 3)) % 120)
        a = 30 + ((h >> i) % 26)
        box = ((cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S)
        if (kind + i) % 3 == 0:
            d.ellipse(box, outline=(255, 255, 255, a), width=10 * S)
        elif (kind + i) % 3 == 1:
            d.rounded_rectangle(box, radius=r * S // 3, outline=(255, 255, 255, a), width=8 * S)
        else:
            d.ellipse(box, fill=(255, 255, 255, a // 2))
    ov = ov.resize((W, H), Image.LANCZOS)
    base = Image.alpha_composite(base, ov)
    ic = icon_for(app, home).resize((330, 330), Image.LANCZOS)
    ic = ic.rotate(-7 + (h % 9) - 4, resample=Image.BICUBIC, expand=True)
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ox, oy = 760 + (h % 60) - 30, (H - ic.size[1]) // 2
    sh.paste((0, 0, 0, 120), (ox + 10, oy + 26), ic.getchannel("A"))
    base = Image.alpha_composite(base, sh.filter(ImageFilter.GaussianBlur(26)))
    base.alpha_composite(ic, (ox, oy))
    return base.convert("RGB")


def main():
    force = "--force" in sys.argv
    sys.path.insert(0, TOOLS)
    spec = importlib.util.spec_from_file_location("gen_blog", os.path.join(TOOLS, "gen_blog.py"))
    gb = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gb)
    home = {a["slug"]: a for a in json.load(open(os.path.join(TOOLS, "home_data.json"), encoding="utf-8"))}
    os.makedirs(OUT, exist_ok=True)
    n = 0
    for p in gb.load_posts():
        big = os.path.join(OUT, p["id"] + ".webp")
        if os.path.exists(big) and not force:
            continue
        app = p.get("app")
        im = make(p["id"], p.get("tags", []), app, home, home[app]["tint"] if app else None)
        im.save(big, "WEBP", quality=80, method=6)
        im.resize((600, 315), Image.LANCZOS).save(os.path.join(OUT, p["id"] + "-sm.webp"), "WEBP", quality=78, method=6)
        n += 1
    print(f"gen_covers: {n} yeni kapak")


if __name__ == "__main__":
    main()
