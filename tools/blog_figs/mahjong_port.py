# -*- coding: utf-8 -*-
"""Tilelings Dealer/Solver'in Python'a birebir tasinmasi (olcum icin). Kaynak: Tilelings/.../solitaire/{Dealer,Board,Solver}.kt, core/SplitMix64.kt, tiles/Tiles.kt."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
M = (1 << 64) - 1


class Rnd:
    def __init__(self, seed): self.s = seed & M

    def nl(self):
        self.s = (self.s + 0x9E3779B97F4A7C15) & M; z = self.s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & M; z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & M
        return z ^ (z >> 31)

    def ni(self, b): return (self.nl() >> 1) % b

    def shuffle(self, a):
        for i in range(len(a) - 1, 0, -1):
            j = self.ni(i + 1); a[i], a[j] = a[j], a[i]

    def fork(self): return Rnd(self.nl())


def layouts():
    out = []
    for line in open(os.path.join(ROOT, "Tilelings", "app", "src", "main", "assets", "layouts.txt"), encoding="utf-8"):
        if "|" not in line: continue
        name, rest = line.strip().split("|", 1)
        out.append((name, [tuple(map(int, p.split(","))) for p in rest.split(";") if p.strip()]))
    return out


class Geo:
    def __init__(self, s):
        n = self.n = len(s)
        self.above = [[] for _ in range(n)]; self.left = [[] for _ in range(n)]; self.right = [[] for _ in range(n)]; self.below = [[] for _ in range(n)]
        for i, (x, y, z) in enumerate(s):
            for j, (u, v, w) in enumerate(s):
                if i == j: continue
                if w == z + 1 and abs(u - x) < 2 and abs(v - y) < 2: self.above[i].append(j); self.below[j].append(i)
                if w == z and abs(v - y) < 2:
                    if u == x - 2: self.left[i].append(j)
                    elif u == x + 2: self.right[i].append(j)


class Occ:
    def __init__(self, g):
        self.g = g; self.gone = [False] * g.n
        self.a = [len(v) for v in g.above]; self.l = [len(v) for v in g.left]; self.r = [len(v) for v in g.right]; self.rem = g.n

    def free(self, i): return not self.gone[i] and self.a[i] == 0 and (self.l[i] == 0 or self.r[i] == 0)

    def flip(self, i, d):
        self.gone[i] = d < 0; self.rem += d
        for j in self.g.below[i]: self.a[j] += d
        for j in self.g.right[i]: self.l[j] += d
        for j in self.g.left[i]: self.r[j] += d

    def freelist(self): return [i for i in range(self.g.n) if self.free(i)]


def cls(f): return f if f <= 33 else (34 if f <= 37 else 35)


def find_order(occ, rnd, limit=4000):
    out = []; nodes = [0]

    def rec(rem):
        if rem == 0: return True
        nodes[0] += 1
        if nodes[0] > limit: return False
        fl = occ.freelist()
        if len(fl) < 2: return False
        tried = set(); tries = guard = 0
        mx = len(fl) * (len(fl) - 1) // 2 if len(fl) <= 6 else 12
        while tries < mx and guard < mx * 8:
            guard += 1
            x = fl[rnd.ni(len(fl))]; y = fl[rnd.ni(len(fl))]
            if x == y: continue
            k = (min(x, y), max(x, y))
            if k in tried: continue
            tried.add(k); tries += 1
            occ.flip(x, -1); occ.flip(y, -1)
            if rem - 2 == 0 or len(occ.freelist()) >= 2:
                out.extend((x, y))
                if rec(rem - 2): return True
                del out[-2:]
            occ.flip(y, 1); occ.flip(x, 1)
        return False

    ok = rec(occ.rem)
    if not ok: return None
    for i in reversed(out): occ.flip(i, 1)
    return out


def packages(pairs, rnd):
    c = list(range(36)); rnd.shuffle(c); full, single = pairs // 2, pairs % 2; out = []
    for i in range(full + single):
        k = c[i]; fs = [34, 35, 36, 37] if k == 34 else ([38, 39, 40, 41] if k == 35 else [k])
        rnd.shuffle(fs)
        p = [(k, k), (k, k)] if len(fs) == 1 else [(fs[0], fs[1]), (fs[2], fs[3])]
        out.append(p if i < full else p[:1])
    return out


def assign(n, order, diff, rnd):
    steps = n // 2; pk = packages(steps, rnd); tok = [None] * steps
    if diff == "HARD":
        early = list(range(steps // 2)); rnd.shuffle(early); late = list(range(steps // 2, steps)); rnd.shuffle(late)
        pl = list(pk); rnd.shuffle(pl)
        for p in pl:
            for idx, t in enumerate(p):
                pool = (early or late) if idx == 0 else (late or early)
                tok[pool.pop()] = t
    else:
        tok = [t for p in pk for t in p]; rnd.shuffle(tok)
    faces = [0] * n
    for s, (a, b) in enumerate(tok):
        flip = rnd.ni(2) == 0
        faces[order[2 * s]] = a if flip else b; faces[order[2 * s + 1]] = b if flip else a
    return faces


def count_moves(occ, faces):
    c = {}
    for i in occ.freelist(): c[cls(faces[i])] = c.get(cls(faces[i]), 0) + 1
    return sum(v * (v - 1) // 2 for v in c.values())


def branching(geo, order, faces):
    occ = Occ(geo); tot = 0
    for s in range(len(order) // 2):
        tot += count_moves(occ, faces); occ.flip(order[2 * s], -1); occ.flip(order[2 * s + 1], -1)
    return tot / (len(order) // 2)


def deal(geo, diff, seed):
    """6 aday; (secilen ortalama, yuzler, sira) dondurur."""
    rnd = Rnd(seed ^ (1 << 56)); res = []; att = 0
    while len(res) < 6 and att < 24:
        att += 1; sub = rnd.fork(); order = find_order(Occ(geo), sub)
        if order is None: continue
        faces = assign(geo.n, order, diff, sub)
        res.append((branching(geo, order, faces), faces, order))
    res.sort(key=lambda r: r[0])
    return res[-1] if diff == "EASY" else (res[0] if diff == "HARD" else res[len(res) // 2])


def solve(geo, faces, limit):
    occ = Occ(geo); dead = set(); nodes = [0]; aborted = [False]

    def dfs(mask):
        if occ.rem == 0: return True
        nodes[0] += 1
        if nodes[0] > limit: aborted[0] = True; return False
        if mask in dead: return False
        by = {}
        for i in occ.freelist(): by.setdefault(cls(faces[i]), []).append(i)
        moves = sorted((a, b) for v in by.values() for x, a in enumerate(v) for b in v[x + 1:])  # Kotlin: serbest liste sirasi
        sc = []
        for a, b in moves:
            occ.flip(a, -1); occ.flip(b, -1); sc.append((len(occ.freelist()), a, b)); occ.flip(b, 1); occ.flip(a, 1)
        sc.sort(key=lambda t: -t[0])
        for _, a, b in sc:
            occ.flip(a, -1); occ.flip(b, -1)
            if dfs(mask | (1 << a) | (1 << b)): return True
            occ.flip(b, 1); occ.flip(a, 1)
            if aborted[0]: return False
        dead.add(mask); return False

    return "solved" if dfs(0) else ("unknown" if aborted[0] else "dead")


def random_faces(n, rnd):
    f = [x for p in packages(n // 2, rnd) for t in p for x in t]; rnd.shuffle(f); return f
