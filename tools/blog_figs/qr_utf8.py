# -*- coding: utf-8 -*-
"""qr-code-turkish-characters-emoji-utf8 (K101) sekilleri: tek harfin iki yolu + ayni cumlenin L/M/Q/H kodlari (gercek uretecle). Kullanim: py -3 -X utf8 tools/blog_figs/qr_utf8.py"""
import json
import os
import subprocess
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

PID = "qr-code-turkish-characters-emoji-utf8"
SENT = "Merhaba Dünya! 😀 çğıöşü İ"
JS = ('import{pathToFileURL}from"url";const{make}=await import(pathToFileURL(process.argv[1]).href);'
      'console.log(JSON.stringify(["L","M","Q","H"].map(e=>make(process.argv[2],e))))')
QR = json.loads(subprocess.run(["node", "--input-type=module", "-e", JS, os.path.join(G, "devtools", "assets", "vendor", "qr.js"), SENT],
                               capture_output=True, text=True, encoding="utf-8", check=True).stdout)
RED, GRN, BLU = (240, 82, 82), (30, 190, 150), (110, 168, 255)
TX = {
    "en": dict(t1="One letter, two paths", s1="Default encoder keeps the lowest 8 bits; TextEncoder writes real UTF-8", h=["Letter", "Code (hex)", "Low byte only", "UTF-8 bytes"], ctl="control", bad="not valid UTF-8", us="underscore",
               t2="Same sentence, four correction levels", s2="25 characters, 36 UTF-8 bytes, drawn by the tool's own engine", v="version"),
    "tr": dict(t1="Tek harf, iki yol", s1="Varsayılan kodlayıcı en düşük 8 biti tutar; TextEncoder gerçek UTF-8 yazar", h=["Harf", "Kod (onaltılık)", "Yalnız alt bayt", "UTF-8 baytları"], ctl="denetim", bad="geçerli UTF-8 değil", us="alt çizgi",
               t2="Aynı cümle, dört düzeltme seviyesi", s2="25 karakter, 36 UTF-8 bayt, aracın kendi motoruyla çizildi", v="sürüm"),
    "es": dict(t1="Una letra, dos caminos", s1="El codificador por defecto guarda los 8 bits bajos; TextEncoder escribe UTF-8 real", h=["Letra", "Código (hex)", "Solo byte bajo", "Bytes UTF-8"], ctl="control", bad="UTF-8 no válido", us="guion bajo",
               t2="La misma frase, cuatro niveles de corrección", s2="25 caracteres, 36 bytes UTF-8, dibujado por el motor de la herramienta", v="versión"),
    "pt": dict(t1="Uma letra, dois caminhos", s1="O codificador padrão guarda os 8 bits baixos; o TextEncoder escreve UTF-8 real", h=["Letra", "Código (hex)", "Só o byte baixo", "Bytes UTF-8"], ctl="controle", bad="UTF-8 inválido", us="sublinhado",
               t2="A mesma frase, quatro níveis de correção", s2="25 caracteres, 36 bytes UTF-8, desenhado pelo motor da ferramenta", v="versão"),
}


def fig_paths(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 36), t["t1"], font(38, "bold")); text(d, (60, 92), t["s1"], font(22), DIM)
    xs = [60, 200, 420, 830]
    for x, h in zip(xs, t["h"]):
        text(d, (x, 160), h, font(22, "semi"), DIM, "lm")
    rows = [("ğ", "011F", f"1F  ({t['ctl']})"), ("ı", "0131", "31  =  '1'"), ("ş", "015F", f"5F  =  '_' ({t['us']})"), ("İ", "0130", "30  =  '0'"), ("ü", "00FC", f"FC  ({t['bad']})")]
    for i, (ch, code, cut) in enumerate(rows):
        y = 190 + i * 92
        rrect(d, (48, y, 1152, y + 80), 14, fill=PANEL, outline=LINE, width=1)
        text(d, (xs[0] + 24, y + 38), ch, font(44, "bold"), TEXT, "mm")
        text(d, (xs[1], y + 40), code, font(28, "semi"), DIM, "lm")
        text(d, (xs[2], y + 40), cut, font(28, "bold"), RED, "lm")
        text(d, (xs[3], y + 40), " ".join(f"{b:02X}" for b in ch.encode("utf-8")), font(30, "bold"), GRN, "lm")
    save(im, PID, "two-paths", lang)


def fig_levels(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 36), t["t2"], font(38, "bold")); text(d, (60, 92), t["s2"], font(22), DIM)
    for i, (lv, q) in enumerate(zip("LMQH", QR)):
        x = 48 + i * 280; size = 248; n = q["n"]; cell = size / (n + 8)
        rrect(d, (x, 160, x + size, 160 + size), 6, fill=(255, 255, 255))
        for r, row in enumerate(q["rows"]):
            for c, v in enumerate(row):
                if v:
                    x0 = x + (c + 4) * cell; y0 = 160 + (r + 4) * cell
                    d.rectangle([round(x0 * S), round(y0 * S), round((x0 + cell) * S) - 1, round((y0 + cell) * S) - 1], fill=(0, 0, 0))
        text(d, (x + size / 2, 450), lv, font(48, "bold"), BLU, "mm")
        text(d, (x + size / 2, 505), f"{t['v']} {q['version']}", font(26, "semi"), TEXT, "mm")
        text(d, (x + size / 2, 545), f"{n} × {n}", font(26), DIM, "mm")
    save(im, PID, "levels", lang)


for lg in TX:
    fig_paths(lg); fig_levels(lg)
print("tamam", [q["version"] for q in QR])
