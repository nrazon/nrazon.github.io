# -*- coding: utf-8 -*-
"""how-puzzle-levels-are-generated (K5) sekilleri. Grafik Nudgelings paketlerinden (park.txt, push.txt) okunur. Kullanim: py -3 -X utf8 tools/blog_figs/generated_levels.py"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from history_common import *
from PIL import Image

PID = "how-puzzle-levels-are-generated"
NUD = os.path.join(os.path.dirname(G), "Nudgelings")
PARK = [int(l.split()[1].split("/")[0]) for l in open(os.path.join(NUD, "app", "src", "main", "assets", "park.txt"), encoding="utf-8") if l.strip()]
PUSH = [int(l.split()[0]) for l in open(os.path.join(NUD, "app", "src", "main", "assets", "push.txt"), encoding="utf-8") if l.strip()]
assert len(PARK) == len(PUSH) == 200
TX = {
    "en": dict(t="The loop behind a level pack", s="Nothing enters the game without passing the solver", it=[("1. Generate", "Propose a layout, or play backwards from a solved board"), ("2. Solve", "Can it be finished? How many moves is the shortest way?"), ("3. Measure", "Compare with the target for this level number"), ("4. Climb", "Change one small thing. Keep it only if it got harder")], note="Then repeat, store the level, and replay the stored solution in a test.",
               ct="Shortest solution by level number", cs="The 200 + 200 levels in Nudgelings, read from the shipped packs", a="Sliding (moves)", b="Push (pushes)", x="Level"),
    "tr": dict(t="Bölüm paketinin arkasındaki döngü", s="Çözücüden geçmeyen hiçbir şey oyuna girmez", it=[("1. Üret", "Bir düzen öner ya da çözülmüş tahtadan geriye oyna"), ("2. Çöz", "Bitirilebilir mi? En kısa yol kaç hamle?"), ("3. Ölç", "Bu bölüm numarasının hedefiyle karşılaştır"), ("4. Tırman", "Küçük bir şeyi değiştir. Yalnız zorlaştıysa tut")], note="Sonra tekrarla, bölümü sakla ve bir testte saklı çözümü yeniden oynat.",
               ct="Bölüm numarasına göre en kısa çözüm", cs="Nudgelings'teki 200 + 200 bölüm, yayındaki paketlerden okundu", a="Sürgülü (hamle)", b="İtme (itiş)", x="Bölüm"),
    "es": dict(t="El ciclo detrás de un paquete de niveles", s="Nada entra en el juego sin pasar por el solucionador", it=[("1. Generar", "Proponer un diseño o jugar hacia atrás desde un tablero resuelto"), ("2. Resolver", "¿Se puede terminar? ¿Cuántas jugadas tiene el camino más corto?"), ("3. Medir", "Comparar con el objetivo de ese número de nivel"), ("4. Escalar", "Cambiar una cosa pequeña y conservarla solo si es más difícil")], note="Después repetir, guardar el nivel y reproducir la solución en una prueba.",
               ct="Solución más corta según el nivel", cs="Los 200 + 200 niveles de Nudgelings, leídos de los paquetes publicados", a="Deslizar (jugadas)", b="Empujar (empujes)", x="Nivel"),
    "pt": dict(t="O ciclo por trás de um pacote de fases", s="Nada entra no jogo sem passar pelo solucionador", it=[("1. Gerar", "Propor um desenho ou jogar de trás para a frente desde o tabuleiro resolvido"), ("2. Resolver", "Dá para terminar? Quantas jogadas tem o caminho mais curto?"), ("3. Medir", "Comparar com a meta desse número de fase"), ("4. Subir", "Mudar uma coisa pequena e manter só se ficou mais difícil")], note="Depois repetir, guardar a fase e reproduzir a solução num teste.",
               ct="Solução mais curta por fase", cs="As 200 + 200 fases de Nudgelings, lidas dos pacotes publicados", a="Deslizar (jogadas)", b="Empurrar (empurrões)", x="Fase"),
}


def fig_curve(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 30), t["ct"], font(32, "bold")); text(d, (60, 80), t["cs"], font(21), DIM)
    x0, x1, y0, y1 = 100, 1150, 590, 160
    top = 45
    for v in range(0, top + 1, 10):
        y = y0 - (y0 - y1) * v / top
        d.line([(x0 * S, y * S), (x1 * S, y * S)], fill=LINE, width=S)
        text(d, (x0 - 14, y), str(v), font(19), DIM, "rm")
    for lv in (1, 50, 100, 150, 200):
        x = x0 + (x1 - x0) * (lv - 1) / 199
        text(d, (x, y0 + 16), str(lv), font(19), DIM, "ma")
    for series, col in ((PARK, GRN), (PUSH, YEL)):
        assert max(series) <= top
        d.line([((x0 + (x1 - x0) * i / 199) * S, (y0 - (y0 - y1) * v / top) * S) for i, v in enumerate(series)], fill=col, width=3 * S, joint="curve")
    for i, (lab, col) in enumerate(((t["a"], GRN), (t["b"], YEL))):
        rrect(d, (120, 140 + i * 36, 148, 162 + i * 36), 5, fill=col)
        text(d, (160, 151 + i * 36), lab, font(21, "semi"), TEXT, "lm")
    text(d, (625, 640), t["x"], font(20), DIM, "mm")
    save(im, PID, "curve", lang)


if __name__ == "__main__":
    for lang, t in TX.items():
        steps(PID, "loop", lang, t["t"], t["s"], [(a, b, c) for (a, b), c in zip(t["it"], (BLU, GRN, YEL, RED))], t["note"])
        fig_curve(lang)
        src = os.path.join(NUD, "market_assets", "screenshots", lang, "04_push.png")
        im = Image.open(src).convert("RGB")
        im.resize((380, round(380 * im.height / im.width)), Image.LANCZOS).save(os.path.join(G, "blog", "img", PID, f"push.{lang}.webp"), "WEBP", quality=88, method=6)
    print("park", PARK[0], PARK[19], PARK[-1], max(PARK), "push", PUSH[0], PUSH[19], PUSH[-1], max(PUSH))
