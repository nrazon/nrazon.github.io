# -*- coding: utf-8 -*-
"""cron-next-run-daylight-saving (K105) sekilleri: kaybolan ve tekrar eden saat. Kullanim: py -3 -X utf8 tools/blog_figs/cron_dst.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

PID = "cron-next-run-daylight-saving"
TX = {
    "en": dict(t1="Spring: the missing hour", s1="New York, 14 March 2027: clocks jump from 2:00 to 3:00", wall="Wall clock", gap="2:00 to 3:00 does not exist", job="Job at 2:30", wrong="My tool showed 1:30 (bug)", fix="Fixed: 3:30 (moved forward by the gap)",
               t2="Autumn: the repeated hour", s2="New York, 7 November 2027: clocks go back from 2:00 to 1:00", first="first 1:30", second="second 1:30", note="The tool lists a repeated time once, at its first occurrence"),
    "tr": dict(t1="İlkbahar: kaybolan saat", s1="New York, 14 Mart 2027: saat 2:00'dan 3:00'e atlar", wall="Duvar saati", gap="2:00 ile 3:00 arası yok", job="2:30'daki iş", wrong="Aracım 1:30 gösterdi (hata)", fix="Düzeltildi: 3:30 (boşluk kadar ileri alındı)",
               t2="Sonbahar: tekrarlanan saat", s2="New York, 7 Kasım 2027: saat 2:00'dan 1:00'e geri gider", first="birinci 1:30", second="ikinci 1:30", note="Araç tekrarlanan zamanı yalnız ilk görünüşünde, bir kez listeler"),
    "es": dict(t1="Primavera: la hora que falta", s1="Nueva York, 14 de marzo de 2027: el reloj salta de 2:00 a 3:00", wall="Reloj de pared", gap="de 2:00 a 3:00 no existe", job="Tarea a las 2:30", wrong="Mi herramienta mostró 1:30 (error)", fix="Corregido: 3:30 (adelantada el tamaño del salto)",
               t2="Otoño: la hora repetida", s2="Nueva York, 7 de noviembre de 2027: el reloj retrocede de 2:00 a 1:00", first="primera 1:30", second="segunda 1:30", note="La herramienta lista una hora repetida una sola vez, en su primera aparición"),
    "pt": dict(t1="Primavera: a hora que falta", s1="Nova York, 14 de março de 2027: o relógio salta de 2:00 para 3:00", wall="Relógio de parede", gap="de 2:00 a 3:00 não existe", job="Tarefa às 2:30", wrong="Minha ferramenta mostrou 1:30 (erro)", fix="Corrigido: 3:30 (adiantada pelo tamanho do salto)",
               t2="Outono: a hora repetida", s2="Nova York, 7 de novembro de 2027: o relógio volta de 2:00 para 1:00", first="primeira 1:30", second="segunda 1:30", note="A ferramenta lista uma hora repetida uma só vez, na primeira ocorrência"),
}
BLU, ORG, GRN, YEL, RED = (66, 133, 244), (255, 140, 66), (30, 190, 150), (255, 196, 60), (240, 82, 82)


def hours(d, labels, x0, y, w, hl=()):
    for i, lab in enumerate(labels):
        x = x0 + i * w
        rrect(d, (x + 3, y, x + w - 3, y + 70), 12, fill=PANEL, outline=hl[i] if i < len(hl) and hl[i] else LINE, width=3)
        text(d, (x + w / 2, y + 35), lab, font(30, "bold"), TEXT, "mm")


def fig_spring(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t1"], font(38, "bold")); text(d, (60, 92), t["s1"], font(24), DIM)
    text(d, (60, 190), t["wall"], font(26, "semi"), DIM, "lm")
    hours(d, ["1:00", "2:00", "3:00", "4:00"], 330, 160, 190, hl=(None, RED, None, None))
    d.rectangle([(330 + 190 + 6) * S, 160 * S, (330 + 190 + 184) * S, 230 * S], outline=RED, width=0)
    text(d, (330 + 285, 262), t["gap"], font(24, "semi"), RED, "mm")
    text(d, (60, 380), t["job"], font(28, "bold"), TEXT, "lm")
    rrect(d, (330, 340, 1140, 420), 16, fill=PANEL, outline=LINE, width=2)
    text(d, (350, 380), "2:30", font(34, "bold"), YEL, "lm")
    text(d, (460, 380), "→  1:30", font(32, "bold"), RED, "lm"); text(d, (640, 380), t["wrong"], font(24), RED, "lm")
    rrect(d, (330, 450, 1140, 530), 16, fill=PANEL, outline=GRN, width=3)
    text(d, (350, 490), "2:30", font(34, "bold"), YEL, "lm"); text(d, (460, 490), "→  3:30", font(32, "bold"), GRN, "lm"); text(d, (330, 570), t["fix"], font(26, "semi"), GRN, "lm")
    save(im, PID, "spring", lang)


def fig_autumn(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t2"], font(38, "bold")); text(d, (60, 92), t["s2"], font(24), DIM)
    text(d, (60, 220), t["wall"], font(26, "semi"), DIM, "lm")
    hours(d, ["0:30", "1:00", "1:30", "1:00", "1:30", "2:00", "3:00"], 330, 190, 115, hl=(None, BLU, BLU, ORG, ORG, None, None))
    text(d, (330 + 115 * 2.5, 300), t["first"], font(26, "bold"), BLU, "mm"); text(d, (330 + 115 * 4.5, 300), t["second"], font(26, "bold"), ORG, "mm")
    d.line([((330 + 115 * 3) * S, 170 * S), ((330 + 115 * 3) * S, 270 * S)], fill=DIM, width=2 * S)
    text(d, (60, 440), "UTC", font(26, "semi"), DIM, "lm")
    hours(d, ["4:30", "5:00", "5:30", "6:00", "6:30", "7:00", "8:00"], 330, 410, 115, hl=(None, BLU, BLU, ORG, ORG, None, None))
    rrect(d, (60, 540, 1140, 610), 16, fill=PANEL, outline=GRN, width=3)
    text(d, (600, 575), t["note"], font(26, "bold"), GRN, "mm")
    save(im, PID, "autumn", lang)


for lg in TX:
    fig_spring(lg); fig_autumn(lg)
print("tamam")
