# -*- coding: utf-8 -*-
"""where-earthquake-data-comes-from (K14) sekilleri: veri hatti + bir depremin adimlari. Kullanim: py -3 -X utf8 tools/blog_figs/deprem_veri_kaynaklari.py
Icerik yalniz yazidaki bilgilerden alinir."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

PID = "where-earthquake-data-comes-from"
TX = {
    "en": dict(t1="From the ground to your list", s1="Every earthquake list starts at a seismological network", n=[("Seismometers", "stations spread across a region"), ("Processing center", "software and analysts find time, place, depth, magnitude"), ("Agency list", "AFAD, Kandilli, USGS, EMSC publish the result"), ("Your app", "reads the public list and shows it")], note="An app does not measure earthquakes; it only displays what agencies publish",
               t2="One earthquake, step by step", s2="Why two lists can differ for a while", s=[("Minutes", "First automatic estimate", "or not published yet"), ("Hours", "Reviewed location and magnitude", "the entry may be refreshed"), ("Later", "Aftershocks appear as separate lines", "a day later the list can differ from the first one")]),
    "tr": dict(t1="Yerden listene", s1="Her deprem listesi bir sismolojik ağda başlar", n=[("Sismometreler", "bir bölgeye yayılmış istasyonlar"), ("İşleme merkezi", "yazılım ve analistler zamanı, yeri, derinliği, büyüklüğü bulur"), ("Kurum listesi", "AFAD, Kandilli, USGS, EMSC sonucu yayımlar"), ("Uygulaman", "herkese açık listeyi okuyup gösterir")], note="Bir uygulama depremi ölçmez; yalnız kurumların yayımladığını gösterir",
               t2="Tek bir deprem, adım adım", s2="İki liste neden bir süre farklı olabilir", s=[("Dakikalar", "İlk otomatik tahmin", "ya da henüz yayımlanmamış"), ("Saatler", "İncelenmiş yer ve büyüklük", "kayıt yenilenebilir"), ("Sonra", "Artçılar ayrı satırlar olarak görünür", "bir gün sonra liste ilk gördüğünden farklı olabilir")]),
    "es": dict(t1="Del suelo a tu lista", s1="Toda lista de terremotos empieza en una red sismológica", n=[("Sismómetros", "estaciones repartidas por una región"), ("Centro de proceso", "software y analistas hallan hora, lugar, profundidad, magnitud"), ("Lista del organismo", "AFAD, Kandilli, USGS, EMSC publican el resultado"), ("Tu app", "lee la lista pública y la muestra")], note="Una app no mide terremotos; solo muestra lo que publican los organismos",
               t2="Un terremoto, paso a paso", s2="Por qué dos listas pueden diferir un tiempo", s=[("Minutos", "Primera estimación automática", "o aún sin publicar"), ("Horas", "Ubicación y magnitud revisadas", "el registro puede actualizarse"), ("Después", "Las réplicas aparecen como líneas separadas", "un día después la lista puede diferir de la primera")]),
    "pt": dict(t1="Do solo à sua lista", s1="Toda lista de terremotos começa em uma rede sismológica", n=[("Sismômetros", "estações espalhadas por uma região"), ("Centro de processamento", "software e analistas acham hora, local, profundidade, magnitude"), ("Lista do órgão", "AFAD, Kandilli, USGS, EMSC publicam o resultado"), ("Seu app", "lê a lista pública e a mostra")], note="Um app não mede terremotos; apenas mostra o que os órgãos publicam",
               t2="Um terremoto, passo a passo", s2="Por que duas listas podem diferir por um tempo", s=[("Minutos", "Primeira estimativa automática", "ou ainda não publicado"), ("Horas", "Local e magnitude revisados", "o registro pode ser atualizado"), ("Depois", "As réplicas aparecem como linhas separadas", "um dia depois a lista pode diferir da primeira")]),
}
COL = [(66, 133, 244), (255, 140, 66), (30, 190, 150), (150, 120, 235)]


def fig_flow(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t1"], font(38, "bold")); text(d, (60, 92), t["s1"], font(24), DIM)
    w = 250; gap = 26
    for i, (h, sub) in enumerate(t["n"]):
        x = 60 + i * (w + gap); c = COL[i]
        rrect(d, (x, 170, x + w, 470), 20, fill=PANEL, outline=c, width=3)
        text(d, (x + w / 2, 215), str(i + 1), font(40, "bold"), c, "mm")
        for k, ln in enumerate(wrap(d, h, font(28, "bold"), w - 30)): text(d, (x + w / 2, 275 + k * 34), ln, font(28, "bold"), TEXT, "mm")
        for k, ln in enumerate(wrap(d, sub, font(21), w - 36)): text(d, (x + w / 2, 350 + k * 28), ln, font(21), DIM, "mm")
        if i < 3:
            d.polygon([((x + w + 4) * S, 310 * S), ((x + w + gap - 4) * S, 320 * S), ((x + w + 4) * S, 330 * S)], fill=DIM)
    rrect(d, (60, 520, 1140, 590), 16, fill=PANEL, outline=COL[2], width=3)
    ls = wrap(d, t["note"], font(25, "semi"), 1040)
    for k, ln in enumerate(ls): text(d, (600, 555 - 15 * (len(ls) - 1) + k * 30), ln, font(25, "semi"), COL[2], "mm")
    save(im, PID, "flow", lang)


def fig_steps(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 40), t["t2"], font(38, "bold")); text(d, (60, 92), t["s2"], font(24), DIM)
    d.line([(100 * S, 230 * S), (1100 * S, 230 * S)], fill=LINE, width=5 * S)
    xs = [220, 600, 980]
    for i, (x, (when, h, sub)) in enumerate(zip(xs, t["s"])):
        c = COL[i]
        d.ellipse([(x - 16) * S, (230 - 16) * S, (x + 16) * S, (230 + 16) * S], fill=c)
        text(d, (x, 170), when, font(32, "bold"), c, "mm")
        rrect(d, (x - 170, 290, x + 170, 520), 18, fill=PANEL, outline=c, width=3)
        for k, ln in enumerate(wrap(d, h, font(26, "bold"), 300)): text(d, (x, 335 + k * 33), ln, font(26, "bold"), TEXT, "mm")
        for k, ln in enumerate(wrap(d, sub, font(22), 300)): text(d, (x, 440 + k * 28), ln, font(22), DIM, "mm")
    save(im, PID, "steps", lang)


for lg in TX:
    fig_flow(lg); fig_steps(lg)
print("tamam")
