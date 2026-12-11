# Karakter sahnesi: yapay zeka ile uretilen duz zeminli gorselleri seffaf webp'ye keser.
# Kullanim: py -3 -X utf8 tools/cast_cutout.py   (tools/cast_src/* -> home/cast/*.webp)
import os, sys
import numpy as np
from PIL import Image, ImageFilter
from collections import deque

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "cast_src")
OUT = os.path.join(os.path.dirname(HERE), "home", "cast")
SIZE = 420

# ad -> zemin turu. YENI karakterlerde "birefnet" kullan (12.12.2026): BiRefNet herhangi bir zeminden keser
# (Araclar/gorsel/gorsel.py, ComfyUI acik olmali); kaynak gorseli "plain light gray seamless background" ile uret.
# Eski magenta/gri/koyu girisler bilerek eski yontemde kaldi: magenta zemin nesnenin uzerine yansidigi icin
# o kaynaklarda eski yontemin renk temizligi daha iyi sonuc veriyor (test: Referans/yerel_gorsel_araclari.md).
JOBS = {"holelings_ball": "dark", "plonklings_jelly": "magenta", "nuzzlings_cat": "magenta", "flipperlings_monster": "magenta"}


def hsv(a):
    r, g, b = [a[..., i] / 255.0 for i in range(3)]
    mx, mn = np.maximum(np.maximum(r, g), b), np.minimum(np.minimum(r, g), b)
    d = mx - mn + 1e-9
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    s = d / (mx + 1e-9)
    return h, s, mx


def flood_edges(cand):
    H, W = cand.shape
    seen = np.zeros_like(cand)
    q = deque([(y, x) for y in (0, H - 1) for x in range(W)] + [(y, x) for x in (0, W - 1) for y in range(H)])
    while q:
        y, x = q.popleft()
        if y < 0 or x < 0 or y >= H or x >= W or seen[y, x] or not cand[y, x]:
            continue
        seen[y, x] = True
        q.extend([(y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)])
    return seen


def bg_mask(a, kind):
    if kind == "magenta":
        h, s, v = hsv(a)
        return (np.abs(h - 305) < 22) & (s > 0.45)
    h, s, v = hsv(a)
    if kind == "dark":  # koyu lacivert zemin: kenardan baslayip cok koyu alani doldur
        cand = v < 0.28
        return flood_edges(cand)
    # gray: kenardan başlayıp zemine benzeyen (gri, doygun degil) alani doldur
    corner = np.median(np.concatenate([a[:6, :6].reshape(-1, 3), a[:6, -6:].reshape(-1, 3), a[-6:, :6].reshape(-1, 3), a[-6:, -6:].reshape(-1, 3)]), axis=0)
    dist = np.sqrt(((a - corner) ** 2).sum(-1))
    cand = (s < 0.10) & (dist < 80) & (v < 0.62)
    return flood_edges(cand)


def largest(fg):
    H, W = fg.shape
    lab = np.zeros((H, W), np.int32)
    n = 0
    best, bs = 0, 0
    for y in range(H):
        for x in range(W):
            if fg[y, x] and not lab[y, x]:
                n += 1
                q = deque([(y, x)])
                lab[y, x] = n
                cnt = 0
                while q:
                    cy, cx = q.popleft()
                    cnt += 1
                    for ny, nx in ((cy + 1, cx), (cy - 1, cx), (cy, cx + 1), (cy, cx - 1)):
                        if 0 <= ny < H and 0 <= nx < W and fg[ny, nx] and not lab[ny, nx]:
                            lab[ny, nx] = n
                            q.append((ny, nx))
                if cnt > bs:
                    best, bs = n, cnt
    return lab == best


def fill_holes(fg):
    H, W = fg.shape
    out = np.zeros_like(fg)
    q = deque([(y, x) for y in (0, H - 1) for x in range(W)] + [(y, x) for x in (0, W - 1) for y in range(H)])
    while q:
        y, x = q.popleft()
        if y < 0 or x < 0 or y >= H or x >= W or out[y, x] or fg[y, x]:
            continue
        out[y, x] = True
        q.extend([(y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)])
    return ~out


def cut_birefnet(name):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "Araclar", "gorsel"))
    import gorsel
    src = next(os.path.join(SRC, name + e) for e in (".png", ".webp", ".jpg") if os.path.exists(os.path.join(SRC, name + e)))
    out = gorsel.cut(src, crop=True, size=SIZE)
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name + ".webp")
    out.save(p, "WEBP", quality=88, method=6)
    print(name, out.size, os.path.getsize(p) // 1024, "KB (birefnet)")


def cut(name, kind):
    if kind == "birefnet":
        return cut_birefnet(name)
    im = Image.open(os.path.join(SRC, name + ".png")).convert("RGB")
    a = np.asarray(im).astype(np.float32)
    bg = bg_mask(a, kind)
    fg = largest(~bg)
    # delikleri doldur (gozler vb.)
    fg = fill_holes(fg)
    alpha = Image.fromarray((fg * 255).astype(np.uint8))
    alpha = alpha.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.9))
    rgb = np.asarray(im).astype(np.float32)
    if kind == "magenta":  # kenardaki magenta tonunu azalt
        al = np.asarray(alpha).astype(np.float32) / 255.0
        edge = (al > 0.02) & (al < 0.98)
        h, s, v = hsv(rgb)
        spill = edge & (np.abs(h - 305) < 40) & (s > 0.2)
        gray = rgb.mean(-1, keepdims=True)
        rgb = np.where(spill[..., None], rgb * 0.45 + gray * 0.55, rgb)
    out = Image.fromarray(rgb.astype(np.uint8)).convert("RGBA")
    out.putalpha(alpha)
    bbox = out.getbbox()
    out = out.crop(bbox)
    out.thumbnail((SIZE, SIZE), Image.LANCZOS)
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, name + ".webp")
    out.save(p, "WEBP", quality=88, method=6)
    print(name, out.size, os.path.getsize(p) // 1024, "KB")


def main():
    for n, k in JOBS.items():
        cut(n, k)
    pip = Image.open(os.path.join(SRC, "lumisprigs_pip.webp")).convert("RGBA")
    pip = pip.crop(pip.getbbox()); pip.thumbnail((SIZE, SIZE), Image.LANCZOS)
    pip.save(os.path.join(OUT, "lumisprigs_pip.webp"), "WEBP", quality=88, method=6)
    print("lumisprigs_pip", pip.size)


if __name__ == "__main__":
    sys.exit(main())
