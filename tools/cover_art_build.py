"""FLUX ile uretilmis blog kapak resimlerini siteye yazar.

Kaynak: ComfyUI cikti klasoru E:/AI/ComfyUI_windows_portable/ComfyUI/output/cover/<id>_00001_.png
Adimlar: tools/cover_art/<id>.png olarak saklar (kaynak yedegi), blog/covers/<id>.webp (1200x630)
ve <id>-sm.webp (600x315) yazar. Uretim istemleri: tools/cover_prompts.py.
Kullanim: py -3 -X utf8 tools/cover_art_build.py [id ...]   (id yoksa hepsi)
"""
import os
import sys
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = "E:/AI/ComfyUI_windows_portable/ComfyUI/output/cover"
KEEP = os.path.join(ROOT, "tools", "cover_art")
OUT = os.path.join(ROOT, "blog", "covers")


def build(pid, src):
    os.makedirs(KEEP, exist_ok=True)
    im = Image.open(src).convert("RGB")
    im.save(os.path.join(KEEP, pid + ".png"), optimize=True)
    # 1216x640 -> 1200x630 (kenarlardan kirp, oran ayni)
    w, h = im.size
    big = im.crop(((w - 1200) // 2, (h - 630) // 2, (w - 1200) // 2 + 1200, (h - 630) // 2 + 630))
    big.save(os.path.join(OUT, pid + ".webp"), "WEBP", quality=80, method=6)
    big.resize((600, 315), Image.LANCZOS).save(os.path.join(OUT, pid + "-sm.webp"), "WEBP", quality=78, method=6)


def main():
    ids = sys.argv[1:]
    if not ids:
        ids = sorted({f.rsplit("_", 2)[0] for f in os.listdir(SRC) if f.endswith(".png")})
    n = 0
    for pid in ids:
        cands = sorted(f for f in os.listdir(SRC) if f.startswith(pid + "_") and f.endswith(".png"))
        if not cands:
            print("YOK", pid)
            continue
        build(pid, os.path.join(SRC, cands[-1]))
        n += 1
    print("yazildi", n)


if __name__ == "__main__":
    main()
