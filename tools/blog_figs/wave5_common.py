# -*- coding: utf-8 -*-
"""Dalga 5 (hata / sorun giderme yazilari): tek akis semasi yerlesimi ve yazi sonuna eklenen blok.
Her grup dosyasi (wave5_*.py) DATA listesini verir ve run(DATA) cagirir. Sekiller her calistirmada yeniden uretilir; yazi blogu yalniz bir kez eklenir."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import *

LANGS = ("en", "tr", "es", "pt")
BLOG = os.path.join(os.path.dirname(HERE), "blog")
COLORS = {"bad": (240, 110, 110), "why": (240, 200, 90), "fix": (110, 210, 150), "info": (130, 180, 255)}
MARK = "# Dalga 5 eki"


def flow(pid, lang, title, sub, steps, arrows=True):
    """steps = [(renk anahtari, etiket, metin), ...] 3 ya da 4 adim, ustten alta."""
    im, d = canvas()
    ty = 40
    for ln in wrap(d, title, font(36, "bold"), 1100):
        text(d, (50, ty), ln, font(36, "bold")); ty += 46
    for ln in wrap(d, sub, font(22), 1100):
        text(d, (50, ty + 4), ln, font(22), DIM); ty += 30
    top, bottom, gap = ty + 28, H - 30, 22
    bh = (bottom - top - gap * (len(steps) - 1)) / len(steps)
    for i, (kind, lab, body) in enumerate(steps):
        col = COLORS[kind]; y = top + i * (bh + gap)
        rrect(d, (50, y, 1150, y + bh), 14, fill=PANEL, outline=LINE, width=2)
        rrect(d, (50, y, 62, y + bh), 5, fill=col)
        labs = wrap(d, lab, font(23, "bold"), 215)
        for j, ln in enumerate(labs):
            text(d, (84, y + bh / 2 + (j - (len(labs) - 1) / 2) * 28), ln, font(23, "bold"), col, "lm")
        size = 24
        lines = wrap(d, body, font(size), 800)
        while len(lines) * (size + 8) > bh - 14 and size > 17:
            size -= 1; lines = wrap(d, body, font(size), 800)
        assert len(lines) * (size + 8) <= bh - 6, (pid, lang, body)
        for j, ln in enumerate(lines):
            text(d, (320, y + bh / 2 + (j - (len(lines) - 1) / 2) * (size + 8)), ln, font(size), TEXT, "lm")
        if arrows and i < len(steps) - 1:
            cx, ay = 160, y + bh
            d.polygon([((cx - 12) * S, (ay + 5) * S), ((cx + 12) * S, (ay + 5) * S), (cx * S, (ay + 18) * S)], fill=DIM)
    save(im, pid, "flow", lang)




def run(data):
    for x in data:
        for l in LANGS:
            d = x["lang"][l]
            if l != "tr":
                bad = set("ığşİĞŞ") & set(repr(d))
                assert not bad, (x["module"], l, bad)
            flow(x["pid"], l, *d["fig"], arrows=x.get("arrows", True))
        path = os.path.join(BLOG, x["module"] + ".py")
        g = {"__file__": path}
        exec(open(path, encoding="utf-8").read(), g)
        counts = {l: len(g["POST"][l]["sections"]) for l in LANGS}
        assert MARK in open(path, encoding="utf-8").read() or counts == (x["n"] if isinstance(x["n"], dict) else dict.fromkeys(LANGS, x["n"])), (x["module"], counts)
        src = open(path, "rb").read().decode("utf-8")
        if MARK in src:
            continue
        nl = "\r\n" if "\r\n" in src else "\n"
        blk = {l: {k: v for k, v in x["lang"][l].items() if k != "fig"} for l in LANGS}
        lines = [MARK + " (22.12.2026): kisa cevap, tam hata metni, akis semasi, dogrulama komutu",
                 "_W5 = " + repr(blk),
                 "for _l, _d in _W5.items():",
                 ("    _c = POST[_l]; _s = _c['sections']; assert len(_s) == %r[_l], len(_s)" % x["n"]) if isinstance(x["n"], dict) else "    _c = POST[_l]; _s = _c['sections']; assert len(_s) == %d, len(_s)" % x["n"],
                 "    _c['tldr'] = _d['tldr']",
                 "    _s[%d]['fig'] = {'img': 'flow.{lang}.webp', 'alt': _d['alt'], 'cap': _d['cap']}" % x["at"]]
        if x.get("error"):
            lines.append("    _c['error'] = " + repr(x["error"]))
        if x.get("code"):
            lines.append("    assert not _s[%d].get('code'); _s[%d]['code'] = %r" % (x["code"][0], x["code"][0], x["code"][1]))
        lines.append("POST['updated'] = '2026-12-22'")
        open(path, "wb").write((src.rstrip("\r\n") + nl + nl + nl.join(lines) + nl).encode("utf-8"))
        print("eklendi:", x["module"])
