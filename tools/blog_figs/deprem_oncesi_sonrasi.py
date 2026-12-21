# -*- coding: utf-8 -*-
"""earthquake-preparedness-what-to-do (K3) sekilleri: Cok-Kapan-Tutun + once/sirasinda/sonra. Kullanim: py -3 -X utf8 tools/blog_figs/deprem_oncesi_sonrasi.py
Icerik YALNIZ yazidaki AFAD ozetinden alinir; yeni tavsiye eklenmez."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

PID = "earthquake-preparedness-what-to-do"
TX = {
    "en": dict(t1="Drop, Cover and Hold On", s1="The movement AFAD teaches for shaking", st=[("1", "Drop", "Get down on your knees"), ("2", "Cover", "Protect your head and neck"), ("3", "Hold on", "Hold something stable, away from windows")], src="Source: AFAD public guidance (afad.gov.tr)",
               t2="Before, during and after", s2="The short checklist from the article", cols=[("Before", ["Know your hazard and gathering area", "Family plan, practice it", "Fix heavy furniture", "Disaster bag: home, work, school"]), ("During", ["Drop, Cover, Hold On", "Do not run to the stairs", "No elevator, no balcony", "No match or lighter"]), ("After", ["Check around, close gas, water, electricity", "Take your bag, go to the gathering area", "Messages instead of calls", "Emergency: call 112"])]),
    "tr": dict(t1="Çök-Kapan-Tutun", s1="AFAD'ın sarsıntı için öğrettiği hareket", st=[("1", "Çök", "Dizlerinin üstüne çök"), ("2", "Kapan", "Başını ve boynunu koru"), ("3", "Tutun", "Sağlam bir şeye tutun, pencerelerden uzak")], src="Kaynak: AFAD'ın herkese açık rehberi (afad.gov.tr)",
               t2="Öncesi, sırası ve sonrası", s2="Yazıdaki kısa kontrol listesi", cols=[("Öncesi", ["Riskini ve toplanma alanını bil", "Aile planı yap, uygula", "Ağır eşyaları sabitle", "Afet çantası: ev, iş, okul"]), ("Sırası", ["Çök-Kapan-Tutun", "Merdivene koşma", "Asansör yok, balkon yok", "Kibrit ve çakmak yok"]), ("Sonrası", ["Çevreyi kontrol et; gaz, su, elektriği kapat", "Çantanı al, toplanma alanına git", "Arama yerine mesaj", "Acil durumda 112"])]),
    "es": dict(t1="Agacharse, Cubrirse y Sujetarse", s1="El movimiento que AFAD enseña para las sacudidas", st=[("1", "Agacharse", "Ponte de rodillas"), ("2", "Cubrirse", "Protege la cabeza y el cuello"), ("3", "Sujetarse", "Agárrate a algo estable, lejos de las ventanas")], src="Fuente: guía pública de AFAD (afad.gov.tr)",
               t2="Antes, durante y después", s2="La lista de control breve del artículo", cols=[("Antes", ["Conoce tu riesgo y tu zona de reunión", "Plan familiar, practícalo", "Fija los muebles pesados", "Mochila: casa, trabajo, escuela"]), ("Durante", ["Agacharse, Cubrirse, Sujetarse", "No corras a las escaleras", "Sin ascensor, sin balcón", "Sin cerillas ni encendedor"]), ("Después", ["Mira alrededor, cierra gas, agua y luz", "Toma la mochila, ve a la zona de reunión", "Mensajes en vez de llamadas", "Emergencia: llama al 112"])]),
    "pt": dict(t1="Abaixar, Cobrir e Segurar", s1="O movimento que a AFAD ensina para os tremores", st=[("1", "Abaixar", "Fique de joelhos"), ("2", "Cobrir", "Proteja a cabeça e o pescoço"), ("3", "Segurar", "Segure algo estável, longe das janelas")], src="Fonte: orientação pública da AFAD (afad.gov.tr)",
               t2="Antes, durante e depois", s2="A lista de verificação rápida do artigo", cols=[("Antes", ["Conheça seu risco e o ponto de reunião", "Plano familiar, pratique-o", "Fixe os móveis pesados", "Mochila: casa, trabalho, escola"]), ("Durante", ["Abaixar, Cobrir, Segurar", "Não corra para as escadas", "Sem elevador, sem sacada", "Sem fósforo nem isqueiro"]), ("Depois", ["Olhe ao redor, feche gás, água e luz", "Pegue a mochila, vá ao ponto de reunião", "Mensagens em vez de ligações", "Emergência: ligue 112"])]),
}
COL = [(66, 133, 244), (255, 140, 66), (30, 190, 150)]


def pict(d, kind, cx, cy, c):
    u = S
    def circ(x, y, r, fill=None, outline=None, w=0):
        d.ellipse([(x - r) * u, (y - r) * u, (x + r) * u, (y + r) * u], fill=fill, outline=outline, width=w * u)
    if kind == 0:  # drop: person kneeling + down arrow
        circ(cx - 30, cy - 40, 16, fill=c); d.rounded_rectangle([(cx - 48) * u, (cy - 20) * u, (cx - 12) * u, (cy + 25) * u], radius=10 * u, fill=c)
        d.line([((cx + 40) * u, (cy - 50) * u), ((cx + 40) * u, (cy + 25) * u)], fill=c, width=7 * u)
        d.polygon([((cx + 22) * u, (cy + 10) * u), ((cx + 58) * u, (cy + 10) * u), ((cx + 40) * u, (cy + 40) * u)], fill=c)
    elif kind == 1:  # cover: head with hands arc
        circ(cx, cy + 5, 22, fill=c)
        d.arc([(cx - 48) * u, (cy - 45) * u, (cx + 48) * u, (cy + 35) * u], 180, 360, fill=c, width=9 * u)
        d.line([((cx - 48) * u, (cy - 5) * u), ((cx - 40) * u, (cy + 25) * u)], fill=c, width=9 * u); d.line([((cx + 48) * u, (cy - 5) * u), ((cx + 40) * u, (cy + 25) * u)], fill=c, width=9 * u)
    else:  # hold on: table + person under
        d.rounded_rectangle([(cx - 55) * u, (cy - 30) * u, (cx + 55) * u, (cy - 14) * u], radius=6 * u, fill=c)
        d.rectangle([(cx - 50) * u, (cy - 14) * u, (cx - 40) * u, (cy + 40) * u], fill=c); d.rectangle([(cx + 40) * u, (cy - 14) * u, (cx + 50) * u, (cy + 40) * u], fill=c)
        circ(cx, cy + 5, 14, fill=c); d.rounded_rectangle([(cx - 14) * u, (cy + 18) * u, (cx + 14) * u, (cy + 42) * u], radius=8 * u, fill=c)


def fig_dch(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t1"], font(38, "bold")); text(d, (60, 92), t["s1"], font(24), DIM)
    w = 340
    for i, (n, name, sub) in enumerate(t["st"]):
        x = 60 + i * (w + 30); c = COL[i]
        rrect(d, (x, 150, x + w, 560), 22, fill=PANEL, outline=c, width=3)
        text(d, (x + 30, 190), n, font(40, "bold"), c, "lm"); text(d, (x + w / 2, 200), name, font(38, "bold"), TEXT, "mm")
        pict(d, i, x + w / 2, 340, c)
        for k, ln in enumerate(wrap(d, sub, font(25), w - 50)): text(d, (x + w / 2, 460 + k * 32), ln, font(25), DIM, "mm")
    text(d, (60, 610), t["src"], font(22), DIM, "lm")
    save(im, PID, "dch", lang)


def fig_cols(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t2"], font(38, "bold")); text(d, (60, 92), t["s2"], font(24), DIM)
    w = 350
    for i, (head, items) in enumerate(t["cols"]):
        x = 60 + i * (w + 15); c = COL[i]
        rrect(d, (x, 150, x + w, 600), 22, fill=PANEL, outline=c, width=3)
        text(d, (x + w / 2, 195), head, font(36, "bold"), c, "mm")
        yy = 255
        for it in items:
            ls = wrap(d, it, font(23, "semi"), w - 70)
            d.ellipse([(x + 24) * S, (yy + 6) * S, (x + 36) * S, (yy + 18) * S], fill=c)
            for k, ln in enumerate(ls): text(d, (x + 50, yy + 12 + k * 29), ln, font(23, "semi"), TEXT, "lm")
            yy += 29 * len(ls) + 36
    save(im, PID, "cols", lang)


for lg in TX:
    fig_dch(lg); fig_cols(lg)
print("tamam")
