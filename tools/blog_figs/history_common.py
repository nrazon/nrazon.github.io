# -*- coding: utf-8 -*-
"""Tarih yazilari icin ortak sekiller: dikey zaman cizelgesi (kanit turu renkli) ve yan yana adim/kart dizisi."""
from common import *

RED, GRN, BLU, YEL = (240, 82, 82), (30, 190, 150), (110, 168, 255), (255, 196, 60)


def timeline(pid, name, lang, title, sub, items, legend=None):
    """items: (tarih, aciklama, renk)"""
    im, d = canvas()
    text(d, (60, 36), title, font(36, "bold")); text(d, (60, 90), sub, font(21), DIM)
    top, bottom = 140, 610 if legend else 640
    step = (bottom - top) / len(items)
    d.line([(330 * S, (top + step / 2) * S), (330 * S, (bottom - step / 2) * S)], fill=LINE, width=4 * S)
    for i, (date, label, col) in enumerate(items):
        y = top + step * (i + .5)
        d.ellipse([318 * S, (y - 12) * S, 342 * S, (y + 12) * S], fill=col)
        text(d, (300, y), date, font(24, "bold"), col, "rm")
        lines = wrap(d, label, font(23), 770)
        for k, ln in enumerate(lines):
            text(d, (370, y - (len(lines) - 1) * 15 + k * 30), ln, font(23), TEXT, "lm")
    if legend:
        x = 60
        for col, s in legend:
            d.ellipse([x * S, 636 * S, (x + 18) * S, 654 * S], fill=col)
            text(d, (x + 28, 645), s, font(20), DIM, "lm")
            x += 60 + d.textlength(s, font=font(20)) / S
    save(im, pid, name, lang)


def steps(pid, name, lang, title, sub, items, note=None, arrows=True):
    """items: (baslik, alt_metin, renk); soldan saga oklu kartlar"""
    im, d = canvas()
    text(d, (60, 36), title, font(36, "bold")); text(d, (60, 90), sub, font(21), DIM)
    n = len(items); gap = 40; w = (1120 - gap * (n - 1)) / n
    for i, (head, body, col) in enumerate(items):
        x = 40 + i * (w + gap)
        rrect(d, (x, 180, x + w, 500), 16, fill=PANEL, outline=col, width=3)
        hl = wrap(d, head, font(26, "bold"), w - 24); y = 222
        for ln in hl:
            text(d, (x + w / 2, y), ln, font(26, "bold"), col, "mm"); y += 34
        y += 24
        for ln in wrap(d, body, font(21), w - 28):
            text(d, (x + w / 2, y), ln, font(21), TEXT, "mm"); y += 30
        if arrows and i < n - 1:
            ax = x + w + 6
            d.line([(ax * S, 340 * S), ((ax + gap - 14) * S, 340 * S)], fill=DIM, width=4 * S)
            d.polygon([((ax + gap - 22) * S, 328 * S), ((ax + gap - 8) * S, 340 * S), ((ax + gap - 22) * S, 352 * S)], fill=DIM)
    if note:
        for k, ln in enumerate(wrap(d, note, font(23, "semi"), 1080)):
            text(d, (600, 560 + k * 34), ln, font(23, "semi"), DIM, "mm")
    save(im, pid, name, lang)
