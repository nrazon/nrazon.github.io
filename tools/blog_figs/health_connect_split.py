# -*- coding: utf-8 -*-
"""health-connect-source-split (K82) sekilleri. Dayanak: Pathkins HealthConnectStepSource.kt (5 deneme, +1,5 sn) ve Days.kt. Sayilar UYDURMA ORNEKTIR (sekilde yazar).
Kullanim: py -3 -X utf8 tools/blog_figs/health_connect_split.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from history_common import *

PID = "health-connect-source-split"
TX = {
    "en": dict(t="One day, one source", s="An invented example: the same walk seen by three apps", src=["Watch app", "Phone counter", "Health app"], steps="steps", sum="Adding them: 19,900 (the same walk counted up to three times)", pick="The day = 8,400, the highest single source (or the one you chose)",
               h="A locked database: retry, then fail as a whole", hs="Only one read runs at a time", r=[("try 1", "Read a page. IOException: wait 1.5 s"), ("try 2", "Wait 3 s"), ("try 3", "Wait 4.5 s"), ("try 4", "Wait 6 s"), ("try 5", "Last try. If it fails, no partial total: the screen keeps the last good state")]),
    "tr": dict(t="Bir gün, tek kaynak", s="Uydurma bir örnek: aynı yürüyüşü üç uygulama görüyor", src=["Saat uygulaması", "Telefon sayacı", "Sağlık uygulaması"], steps="adım", sum="Toplansaydı: 19.900 (aynı yürüyüş üç kez sayılır)", pick="Günün sayısı = 8.400: en yüksek tek kaynak (ya da senin seçtiğin)",
               h="Kilitli veritabanı: yeniden dene, olmazsa tümden başarısız ol", hs="Aynı anda yalnız bir okuma çalışır", r=[("1. deneme", "Sayfayı oku. IOException: 1,5 sn bekle"), ("2. deneme", "3 sn bekle"), ("3. deneme", "4,5 sn bekle"), ("4. deneme", "6 sn bekle"), ("5. deneme", "Son deneme. Olmazsa yarım toplam yok: ekranda son doğru durum kalır")]),
    "es": dict(t="Un día, una sola fuente", s="Ejemplo inventado: tres aplicaciones ven la misma caminata", src=["App del reloj", "Contador del móvil", "App de salud"], steps="pasos", sum="Sumándolas: 19.900 (la misma caminata contada tres veces)", pick="El día = 8.400, la fuente más alta (o la que elegiste)",
               h="Base de datos bloqueada: reintentar y, si no, fallar entera", hs="Solo hay una lectura a la vez", r=[("intento 1", "Leer una página. IOException: esperar 1,5 s"), ("intento 2", "Esperar 3 s"), ("intento 3", "Esperar 4,5 s"), ("intento 4", "Esperar 6 s"), ("intento 5", "Último. Si falla no hay total parcial: la pantalla conserva el último estado bueno")]),
    "pt": dict(t="Um dia, uma só fonte", s="Exemplo inventado: três aplicativos veem a mesma caminhada", src=["App do relógio", "Contador do celular", "App de saúde"], steps="passos", sum="Somando: 19.900 (a mesma caminhada contada três vezes)", pick="O dia = 8.400, a fonte mais alta (ou a que você escolheu)",
               h="Banco bloqueado: tentar de novo e, se não der, falhar por inteiro", hs="Só uma leitura roda por vez", r=[("tentativa 1", "Ler uma página. IOException: esperar 1,5 s"), ("tentativa 2", "Esperar 3 s"), ("tentativa 3", "Esperar 4,5 s"), ("tentativa 4", "Esperar 6 s"), ("tentativa 5", "A última. Se falhar não há total parcial: a tela mantém o último estado bom")]),
}


def fig_sources(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 36), t["t"], font(36, "bold")); text(d, (60, 90), t["s"], font(22), DIM)
    vals = [8400, 6100, 5400]
    assert sum(vals) == 19900
    for i, (lab, v, col) in enumerate(zip(t["src"], vals, (GRN, BLU, YEL))):
        y = 160 + i * 100
        text(d, (60, y + 32), lab, font(25, "semi"), TEXT, "lm")
        rrect(d, (330, y, 330 + v / 8400 * 640, y + 64), 12, fill=col)
        num = f"{v:,}" if lang == "en" else f"{v:,}".replace(",", ".")
        text(d, (346, y + 32), f"{num} {t['steps']}", font(25, "bold"), (20, 24, 45), "lm")
        if i == 0:
            rrect(d, (322, y - 8, 978, y + 72), 16, outline=TEXT, width=3)
    text(d, (60, 500), t["pick"], font(27, "bold"), GRN)
    text(d, (60, 560), t["sum"], font(24), RED)
    for s, f in ((t["pick"], font(27, "bold")), (t["sum"], font(24))):
        assert d.textlength(s, font=f) / S <= 1100, s
    save(im, PID, "sources", lang)


if __name__ == "__main__":
    for lang, t in TX.items():
        fig_sources(lang)
        timeline(PID, "retry", lang, t["h"], t["hs"], [(a, b, c) for (a, b), c in zip(t["r"], (BLU, BLU, BLU, BLU, RED))])
