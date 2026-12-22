# -*- coding: utf-8 -*-
"""browser-developer-tools-no-server (K106) sekilleri: veri akisi + Markdown dis gorsel onayi. Kullanim: py -3 -X utf8 tools/blog_figs/browser_tools.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

PID = "browser-developer-tools-no-server"
RED, GRN, BLU = (240, 82, 82), (30, 190, 150), (110, 168, 255)
TX = {
    "en": dict(t1="Where your text goes", s1="Everything happens inside the browser tab", a="Your text", b="JavaScript in your tab", bs="Web Worker for big JSON", c="Result", d="Web host", ds="sends the page files once", no="your text is not sent", files="page files", t2="The one opt-in exception: images in Markdown", s2="External images are blocked until you choose to load them", p="Markdown with a remote image", q="Placeholder with the host name", r="You press Load image", u="The image server sees your IP and the URL", dflt="default: nothing is requested"),
    "tr": dict(t1="Metniniz nereye gidiyor", s1="Her şey tarayıcı sekmesinin içinde olur", a="Metniniz", b="Sekmedeki JavaScript", bs="büyük JSON için Web Worker", c="Sonuç", d="Web sunucusu", ds="sayfa dosyalarını bir kez yollar", no="metniniz gönderilmez", files="sayfa dosyaları", t2="İsteğe bağlı tek istisna: Markdown görselleri", s2="Dış görseller siz yüklemeyi seçene kadar engellidir", p="Uzak görselli Markdown", q="Sunucu adlı yer tutucu", r="Görseli yükle'ye basarsınız", u="Görsel sunucusu IP'nizi ve adresi görür", dflt="varsayılan: hiçbir istek yok"),
    "es": dict(t1="A dónde va tu texto", s1="Todo ocurre dentro de la pestaña del navegador", a="Tu texto", b="JavaScript en tu pestaña", bs="Web Worker para JSON grandes", c="Resultado", d="Alojamiento web", ds="envía los archivos de la página", no="tu texto no se envía", files="archivos de la página", t2="La única excepción voluntaria: imágenes en Markdown", s2="Las imágenes externas se bloquean hasta que decides cargarlas", p="Markdown con imagen remota", q="Marcador con el nombre del servidor", r="Pulsas Cargar imagen", u="El servidor ve tu IP y la URL", dflt="por defecto: no se pide nada"),
    "pt": dict(t1="Para onde vai o seu texto", s1="Tudo acontece dentro da aba do navegador", a="Seu texto", b="JavaScript na sua aba", bs="Web Worker para JSON grande", c="Resultado", d="Hospedagem web", ds="envia os arquivos da página", no="seu texto não é enviado", files="arquivos da página", t2="A única exceção opcional: imagens no Markdown", s2="Imagens externas ficam bloqueadas até você escolher carregar", p="Markdown com imagem remota", q="Marcador com o nome do servidor", r="Você toca em Carregar imagem", u="O servidor vê seu IP e a URL", dflt="padrão: nada é pedido"),
}


def box(d, b, title, sub=None, col=LINE):
    rrect(d, b, 16, fill=PANEL, outline=col, width=3)
    cx = (b[0] + b[2]) / 2
    lines = wrap(d, title, font(24, "bold"), b[2] - b[0] - 30)
    slines = wrap(d, sub, font(19), b[2] - b[0] - 30) if sub else []
    y = (b[1] + b[3]) / 2 - (len(lines) * 32 + len(slines) * 26) / 2 + 16
    for ln in lines:
        text(d, (cx, y), ln, font(24, "bold"), TEXT, "mm"); y += 32
    for ln in slines:
        text(d, (cx, y), ln, font(19), DIM, "mm"); y += 26


def arrow(d, a, b, col=DIM):
    d.line([(a[0] * S, a[1] * S), (b[0] * S, b[1] * S)], fill=col, width=4 * S)
    dx, dy = b[0] - a[0], b[1] - a[1]
    ln = (dx * dx + dy * dy) ** .5; ux, uy = dx / ln, dy / ln
    d.polygon([((b[0]) * S, (b[1]) * S), ((b[0] - 18 * ux - 10 * uy) * S, (b[1] - 18 * uy + 10 * ux) * S), ((b[0] - 18 * ux + 10 * uy) * S, (b[1] - 18 * uy - 10 * ux) * S)], fill=col)


def fig_flow(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 36), t["t1"], font(38, "bold")); text(d, (60, 92), t["s1"], font(22), DIM)
    rrect(d, (40, 140, 1160, 420), 24, outline=GRN, width=3)
    box(d, (70, 220, 320, 340), t["a"])
    box(d, (450, 200, 750, 360), t["b"], t["bs"], GRN)
    box(d, (880, 220, 1130, 340), t["c"])
    arrow(d, (326, 280), (444, 280), GRN); arrow(d, (756, 280), (874, 280), GRN)
    box(d, (450, 520, 750, 640), t["d"], t["ds"])
    arrow(d, (660, 514), (660, 366))
    text(d, (680, 470), t["files"], font(20), DIM, "lm")
    d.line([(540 * S, 366 * S), (540 * S, 514 * S)], fill=RED, width=4 * S)
    for a, b in (((520, 420), (560, 460)), ((560, 420), (520, 460))):
        d.line([(a[0] * S, a[1] * S), (b[0] * S, b[1] * S)], fill=RED, width=6 * S)
    text(d, (505, 440), t["no"], font(22, "semi"), RED, "rm")
    save(im, PID, "data-flow", lang)


def fig_images(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 36), t["t2"], font(34, "bold")); text(d, (60, 92), t["s2"], font(22), DIM)
    xs = [50, 340, 630, 920]; w = 230
    for i, (x, s, c) in enumerate(zip(xs, [t["p"], t["q"], t["r"], t["u"]], [LINE, GRN, LINE, RED])):
        box(d, (x, 250, x + w, 430), s, None, c)
        if i < 3:
            arrow(d, (x + w + 6, 340), (xs[i + 1] - 6, 340))
    text(d, (xs[1] + w / 2, 470), t["dflt"], font(22, "semi"), GRN, "mm")
    save(im, PID, "images", lang)


for lg in TX:
    fig_flow(lg); fig_images(lg)
print("tamam")
