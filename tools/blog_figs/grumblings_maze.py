# -*- coding: utf-8 -*-
"""grumblings-300-levels-solver-gate (K59) sekilleri. Kurallar Maze.kt'den Python'a tasindi; her calistirmada 300 bolumun kayitli cozumu
oynatilip en kisa oldugu BFS ile dogrulanir. Ekran goruntusu: Grumblings/market_assets/screenshots/<dil>/04_two_monsters.png (bolum 95).
Kullanim: py -3 -X utf8 tools/blog_figs/grumblings_maze.py"""
import collections
import os
import statistics
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

PID = "grumblings-300-levels-solver-gate"
APP = os.path.join(os.path.dirname(G), "Grumblings")
LINES = open(os.path.join(APP, "app", "src", "main", "assets", "levels.txt")).read().split()
D = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1), "W": None}


def parse(line):
    p = line.split(";"); c = lambda s: tuple(map(int, s.split(",")))
    return int(p[0]), c(p[1]), c(p[2]), p[3], [c(x) for x in p[4].split("|")], p[5], p[6], p[7]


def is_open(n, v, h, a, b):
    if not (0 <= b[0] < n and 0 <= b[1] < n):
        return False
    r = min(a, b)
    return (v if a[0] == b[0] else h)[r[0] * n + r[1]] == "0"


def monster_step(n, v, h, axes, hero, ms, i):
    """(yeni hucre, neden): 'pref' tercih ettigi eksen, 'level' o eksende fark yok, 'blocked' engel, 'stay' kipirdayamadi."""
    m = ms[i]

    def go(axis):
        k = 1 if axis == "H" else 0
        if hero[k] == m[k]:
            return None, "level"
        q = list(m); q[k] += 1 if hero[k] > m[k] else -1; q = tuple(q)
        if is_open(n, v, h, m, q) and q not in [x for j, x in enumerate(ms) if j != i]:
            return q, "pref"
        return None, "blocked"

    a, why = go(axes[i])
    if a:
        return a, "pref"
    b, _ = go("V" if axes[i] == "H" else "H")
    return (b, why) if b else (m, "stay")


def move(n, ex, axes, v, h, hero, ms, a):
    if D[a]:
        q = (hero[0] + D[a][0], hero[1] + D[a][1])
        if not is_open(n, v, h, hero, q):
            return None
        hero = q
    if hero == ex:
        return "WIN", hero, list(ms), []
    ms = list(ms); steps = []
    for _ in range(2):
        for i in range(len(ms)):
            old = ms[i]; ms[i], why = monster_step(n, v, h, axes, hero, ms, i)
            steps.append((i, old, ms[i], why))
            if ms[i] == hero:
                return "LOSE", hero, ms, steps
    return "GO", hero, ms, steps


def solve(n, hero, ex, axes, ms, v, h):
    s = (hero, tuple(ms)); seen = {s: ""}; q = collections.deque([s])
    while q:
        s = q.popleft()
        for a in "UDLRW":
            r = move(n, ex, axes, v, h, s[0], s[1], a)
            if not r or r[0] == "LOSE":
                continue
            if r[0] == "WIN":
                return seen[s] + a
            t = (r[1], tuple(r[2]))
            if t not in seen:
                seen[t] = seen[s] + a; q.append(t)


LV = [parse(x) for x in LINES]


def verify():
    for n, hero, ex, axes, ms, v, h, best in LV:
        pos, m = hero, ms
        for k, a in enumerate(best):
            out, pos, m, _ = move(n, ex, axes, v, h, pos, m, a)
            assert out == ("WIN" if k == len(best) - 1 else "GO")
        assert len(solve(n, hero, ex, axes, ms, v, h)) == len(best)
    assert len(LV) == 300 and not any(len(p[4]) == 2 and p[0] == 8 for p in LV)


HERO, MA, MB, WALL, CELL_A, CELL_B = (255, 214, 64), (255, 122, 80), (96, 150, 245), (214, 96, 130), (52, 60, 102), (45, 52, 90)
TX = {
    "en": dict(t="One turn, step by step (level 95)", s="You move once, then the two monsters take turns: A, B, A, B",
               p=["Start", "1. You step right", "2. A, first step", "3. B, first step", "4. A, second step", "5. B, second step"],
               why=["A chases sideways first, B up or down first", "Then every monster gets two steps", "Already in your column, so it goes down",
                    "Wall below, so it goes left", "Already in your column, so it goes down", "No wall below now, so it goes down"],
               h="Solution length of all 300 levels", hs="Shortest number of moves to escape; waiting counts as a move", one="1 monster (180 levels)", two="2 monsters (120 levels)", x="moves", med="median 16"),
    "tr": dict(t="Bir tur, adım adım (95. bölüm)", s="Sen bir kez oynarsın, sonra iki canavar sırayla: A, B, A, B",
               p=["Başlangıç", "1. Sağa adım atarsın", "2. A, ilk adım", "3. B, ilk adım", "4. A, ikinci adım", "5. B, ikinci adım"],
               why=["A önce yana, B önce yukarı-aşağı kovalar", "Sonra her canavar iki adım atar", "Seninle aynı sütunda, o yüzden aşağı iner",
                    "Altında duvar var, o yüzden sola gider", "Seninle aynı sütunda, o yüzden aşağı iner", "Artık altı açık, o yüzden aşağı iner"],
               h="300 bölümün çözüm uzunluğu", hs="Kaçmak için en az hamle sayısı; beklemek de hamledir", one="1 canavar (180 bölüm)", two="2 canavar (120 bölüm)", x="hamle", med="ortanca 16"),
    "es": dict(t="Un turno, paso a paso (nivel 95)", s="Tú mueves una vez y luego los dos monstruos se alternan: A, B, A, B",
               p=["Inicio", "1. Das un paso a la derecha", "2. A, primer paso", "3. B, primer paso", "4. A, segundo paso", "5. B, segundo paso"],
               why=["A persigue primero de lado, B en vertical", "Después cada monstruo da dos pasos", "Ya está en tu columna, así que baja",
                    "Hay muro debajo, así que va a la izquierda", "Ya está en tu columna, así que baja", "Ya no hay muro debajo, así que baja"],
               h="Longitud de la solución de los 300 niveles", hs="Mínimo de jugadas para escapar; esperar cuenta como jugada", one="1 monstruo (180 niveles)", two="2 monstruos (120 niveles)", x="jugadas", med="mediana 16"),
    "pt": dict(t="Um turno, passo a passo (nível 95)", s="Você joga uma vez e depois os dois monstros se alternam: A, B, A, B",
               p=["Início", "1. Você anda para a direita", "2. A, primeiro passo", "3. B, primeiro passo", "4. A, segundo passo", "5. B, segundo passo"],
               why=["A persegue primeiro de lado, B na vertical", "Depois cada monstro dá dois passos", "Já está na sua coluna, então desce",
                    "Há parede embaixo, então vai à esquerda", "Já está na sua coluna, então desce", "Agora não há parede embaixo, então desce"],
               h="Tamanho da solução dos 300 níveis", hs="Mínimo de jogadas para escapar; esperar conta como jogada", one="1 monstro (180 níveis)", two="2 monstros (120 níveis)", x="jogadas", med="mediana 16"),
}


def board(d, x0, y0, u, n, ex, v, h, hero, ms, trail=None):
    for r in range(n):
        for c in range(n):
            rrect(d, (x0 + c * u, y0 + r * u, x0 + (c + 1) * u, y0 + (r + 1) * u), 0, fill=CELL_A if (r + c) % 2 else CELL_B)
    rrect(d, (x0 + ex[1] * u + 6, y0 + ex[0] * u + 4, x0 + (ex[1] + 1) * u - 6, y0 + (ex[0] + 1) * u - 2), 8, fill=(255, 196, 60))
    line = lambda a, b: d.line([a[0] * S, a[1] * S, b[0] * S, b[1] * S], fill=WALL, width=5 * S)
    for r in range(n):
        for c in range(n):
            if c < n - 1 and v[r * n + c] == "1":
                line((x0 + (c + 1) * u, y0 + r * u), (x0 + (c + 1) * u, y0 + (r + 1) * u))
            if r < n - 1 and h[r * n + c] == "1":
                line((x0 + c * u, y0 + (r + 1) * u), (x0 + (c + 1) * u, y0 + (r + 1) * u))
    rrect(d, (x0, y0, x0 + n * u, y0 + n * u), 3, outline=WALL, width=5)
    mid = lambda p: (x0 + p[1] * u + u / 2, y0 + p[0] * u + u / 2)

    def disc(p, col, label):
        cx, cy = mid(p); r = u * 0.34
        d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], fill=col)
        if label:
            text(d, (cx, cy), label, font(u * 0.42, "bold"), (20, 24, 45), "mm")

    if trail:
        (a, b, col) = trail
        cx, cy = mid(a); r = u * 0.34
        d.ellipse([(cx - r) * S, (cy - r) * S, (cx + r) * S, (cy + r) * S], outline=col, width=2 * S)
        line2 = [mid(a)[0] * S, mid(a)[1] * S, mid(b)[0] * S, mid(b)[1] * S]
        d.line(line2, fill=col, width=4 * S)
    disc(hero, HERO, "")
    disc(ms[0], MA, "A"); disc(ms[1], MB, "B")


def fig_turn(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (40, 26), t["t"], font(32, "bold")); text(d, (40, 70), t["s"], font(21), DIM)
    n, hero, ex, axes, ms, v, h, best = LV[94]
    assert (n, hero, ms, axes, best[0]) == (6, (4, 1), [(1, 2), (1, 4)], "HV", "R")
    out, h2, m2, steps = move(n, ex, axes, v, h, hero, ms, "R")
    assert out == "GO" and [s[3] for s in steps] == ["level", "blocked", "level", "pref"], steps
    states = [(hero, list(ms), None), (h2, list(ms), (hero, h2, HERO))]
    cur = list(ms)
    for i, old, new, _ in steps:
        cur = list(cur); cur[i] = new
        states.append((h2, cur, (old, new, MA if i == 0 else MB)))
    u, pw, ph = 30, 373, 284
    for k, (hp, mp, tr) in enumerate(states):
        r, c = divmod(k, 3); x = 30 + c * (pw + 10); y = 102 + r * (ph + 4)
        rrect(d, (x, y, x + pw, y + ph), 14, fill=PANEL, outline=LINE, width=2)
        text(d, (x + pw / 2, y + 20), t["p"][k], font(21, "bold"), TEXT, "mm")
        board(d, x + (pw - n * u) / 2, y + 40, u, n, ex, v, h, hp, mp, tr)
        f = font(17)
        assert d.textlength(t["why"][k], font=f) / S <= pw - 16, t["why"][k]
        text(d, (x + pw / 2, y + 40 + n * u + 24), t["why"][k], f, DIM, "mm")
    save(im, PID, "turn", lang)


def fig_lengths(lang):
    t = TX[lang]; im, d = canvas()
    text(d, (60, 36), t["h"], font(36, "bold")); text(d, (60, 86), t["hs"], font(23), DIM)
    one = collections.Counter(len(p[7]) for p in LV if len(p[4]) == 1)
    two = collections.Counter(len(p[7]) for p in LV if len(p[4]) == 2)
    assert statistics.median(len(p[7]) for p in LV) == 16
    lo, hi = 4, 37; top = max(one[k] + two[k] for k in range(lo, hi + 1))
    x0, x1, base, height = 70, 1150, 590, 420
    step = (x1 - x0) / (hi - lo + 1)
    for k in range(lo, hi + 1):
        x = x0 + (k - lo) * step; y = base
        for cnt, col in ((one[k], MA), (two[k], MB)):
            if cnt:
                hh = cnt / top * height
                rrect(d, (x + 3, y - hh, x + step - 3, y), 3, fill=col); y -= hh
        if one[k] + two[k]:
            text(d, (x + step / 2, y - 12), str(one[k] + two[k]), font(14), DIM, "mm")
        if k % 3 == 1:
            text(d, (x + step / 2, base + 20), str(k), font(19), DIM, "mm")
    text(d, (x1, base + 52), t["x"], font(19), DIM, "rm")
    mx = x0 + (16 - lo + 1) * step
    d.line([mx * S, 150 * S, mx * S, base * S], fill=TEXT, width=2 * S)
    text(d, (mx + 10, 160), t["med"], font(20, "semi"))
    for i, (lab, col) in enumerate(((t["one"], MA), (t["two"], MB))):
        rrect(d, (780, 180 + i * 40, 804, 204 + i * 40), 5, fill=col)
        text(d, (816, 192 + i * 40), lab, font(21), TEXT, "lm")
    save(im, PID, "lengths", lang)


def shot(lang):
    """Magaza ekran goruntusunden tahta bolumu (gezinme cubugu ve saat disarida)."""
    im = Image.open(os.path.join(APP, "market_assets", "screenshots", lang, "04_two_monsters.png")).convert("RGB")
    assert im.size == (1080, 1920)
    out = os.path.join(G, "blog", "img", PID)
    im.crop((0, 150, 1080, 1510)).resize((440, 554), Image.LANCZOS).save(os.path.join(out, f"level95.{lang}.webp"), "WEBP", quality=88, method=6)


if __name__ == "__main__":
    verify()
    for lang in TX:
        fig_turn(lang); fig_lengths(lang); shot(lang)
    print("ok")
