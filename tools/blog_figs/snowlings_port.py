# -*- coding: utf-8 -*-
"""Snowlings IceSlide ve Nonogram ureticilerinin Python tasimasi (olcum icin). Kaynak: Snowlings/shared/.../games/{IceSlide,Nonogram}.kt, Rng/seedOf."""
import os
import re
import numpy as np
from collections import deque
M = (1 << 64) - 1
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
KT = os.path.join(ROOT, "Snowlings", "shared", "src", "commonMain", "kotlin", "com", "snowlings", "nesimapps", "games", "Nonogram.kt")


def seed_of(*parts):
    h = 1469598103934665603
    for p in parts:
        for c in str(p):
            h = ((h ^ ord(c)) * 1099511628211) & M
    return h


class Rng:
    def __init__(self, seed):
        self.s = seed or 0x2545F4914F6CDD1D
        for _ in range(4): self.nl()

    def nl(self):
        x = self.s
        x ^= x >> 12; x = (x ^ (x << 25)) & M; x ^= x >> 27
        self.s = x
        return (x * 0x2545F4914F6CDD1D) & M

    def ni(self, n): return (self.nl() >> 1) % n

    def nf(self): return np.float32((self.nl() >> 40) & 0xFFFFFF) / np.float32(16777216)


# ---------- buz ----------
DIRS = (("U", 0, -1), ("D", 0, 1), ("L", -1, 0), ("R", 1, 0))
ARROW = {"^": 0, "v": 1, "<": 2, ">": 3}


def slide(l, s, d):
    """l=(w,h,cells); s=(x,y,broken). (durum, kazandi, hareket)."""
    w, h, cells = l; x, y, broken = s; cracks = [i for i, c in enumerate(cells) if c == "C"]; steps = 0; moved = False
    while True:
        _, dx, dy = DIRS[d]; nx, ny = x + dx, y + dy
        if not (0 <= nx < w and 0 <= ny < h): break
        c = cells[ny * w + nx]
        if c == "#" or (c == "C" and broken >> cracks.index(ny * w + nx) & 1): break
        if cells[y * w + x] == "C": broken |= 1 << cracks.index(y * w + x)
        x, y = nx, ny; moved = True; steps += 1
        if steps > w * h * 4: return s, False, False
        if c == "G": return (x, y, broken), True, True
        if c == "O": return (x, y, broken), False, True
        if c in ARROW: d = ARROW[c]
    return (x, y, broken), False, moved


def solve(l, start):
    """(cozum ya da None, gorulen durum sayisi, hamle -> ilk kez gorulen durumlar)."""
    s0 = (start[0], start[1], 0); seen = {s0}; q = deque([(s0, "")])
    while q:
        s, p = q.popleft()
        for d in range(4):
            r, won, moved = slide(l, s, d)
            if not moved: continue
            if won: return p + DIRS[d][0], len(seen), None
            if r not in seen: seen.add(r); q.append((r, p + DIRS[d][0]))
    return None, len(seen), None


def profile(difficulty):
    d = max(1, min(10, difficulty)); lo = 2 + d
    return 6 + (d + 1) // 3, lo, lo + 3, max(0, d - 2)


def gen_ice(level_id, difficulty):
    n, lo, hi, specials = profile(difficulty); attempt = 0; best = None
    while True:
        rng = Rng(seed_of("ice", level_id, attempt)); attempt += 1
        g = ["."] * (n * n)
        frac = np.float32(0.16) + np.float32(0.012) * np.float32(max(1, min(10, difficulty)))
        for _ in range(int(np.float32(n * n) * frac)): g[rng.ni(n * n)] = "#"

        def free():
            for _ in range(200):
                i = rng.ni(n * n)
                if g[i] == ".": return i
            return -1
        si = free()
        if si < 0: continue
        g[si] = "S"; gi = free()
        if gi < 0: continue
        g[gi] = "G"; cracks = 0
        for _ in range(specials):
            i = free()
            if i < 0: continue
            k = rng.ni(3 if difficulty >= 5 else 2)
            if k == 0: g[i] = "O"
            elif k == 1:
                if cracks < 4: g[i] = "C"; cracks += 1
                else: g[i] = "O"
            else: g[i] = "^v<>"[rng.ni(4)]
        g[si] = "."; start = (si % n, si // n); l = (n, n, "".join(g))
        sol, states, _ = solve(l, start); m = len(sol) if sol else 0
        if m == 0: continue
        out = dict(n=n, cells="".join(g), start=start, min=m, states=states, attempts=attempt, inrange=lo <= m <= hi, sol=sol)
        if out["inrange"]: return out
        if best is None or abs(m - lo) < abs(best["min"] - lo): best = out
        if attempt > 400:
            best["attempts"] = attempt
            return best


def free_ice(n): return gen_ice(3000 + n * 7, max(1, min(10, 1 + n * 9 // 60)))


# ---------- nonogram ----------
def clue(line):
    out = []; c = 0
    for v in line:
        if v: c += 1
        elif c: out.append(c); c = 0
    if c: out.append(c)
    return out


def solve_line(known, blocks):
    n = len(known); k = len(blocks); memo = {}

    def fits(i, ln):
        if i + ln > n or 2 in known[i:i + ln]: return False
        if i > 0 and known[i - 1] == 1: return False
        return not (i + ln < n and known[i + ln] == 1)

    def places(i, j):
        p = i
        while p <= n - blocks[j]:
            if p > i and known[p - 1] == 1: break
            yield p
            p += 1

    def can(i, j):
        if j == k: return 1 not in known[i:]
        if (i, j) not in memo: memo[i, j] = any(fits(p, blocks[j]) and can(p + blocks[j] + 1, j + 1) for p in places(i, j))
        return memo[i, j]

    if not can(0, 0): return None
    cf = [False] * n; ce = [False] * n

    def walk(i, j, filled):
        if j == k:
            for t in range(n):
                if t in filled: cf[t] = True
                else: ce[t] = True
            return
        for p in places(i, j):
            if fits(p, blocks[j]) and can(p + blocks[j] + 1, j + 1): walk(p + blocks[j] + 1, j + 1, filled | set(range(p, p + blocks[j])))
    walk(0, 0, set())
    return [1 if cf[t] and not ce[t] else (2 if ce[t] and not cf[t] else known[t]) for t in range(n)]


def line_solvable(g):
    n = len(g); rows = [clue(r) for r in g]; cols = [clue([g[r][c] for r in range(n)]) for c in range(n)]
    s = [[0] * n for _ in range(n)]; changed = True; passes = 0
    while changed:
        changed = False; passes += 1
        for r in range(n):
            res = solve_line(s[r], rows[r])
            if res is None: return False
            if res != s[r]: s[r] = res; changed = True
        for c in range(n):
            col = [s[r][c] for r in range(n)]; res = solve_line(col, cols[c])
            if res is None: return False
            if res != col:
                changed = True
                for r in range(n): s[r][c] = res[r]
    return all(all(v for v in r) for r in s)


def gen_nono(level_id, n):
    a = 0
    while True:
        rng = Rng(seed_of("nono", level_id, n, a)); four = a < 300; a += 1
        g = [[False] * n for _ in range(n)]
        density = np.float32(0.5) + rng.nf() * np.float32(0.14); half = (n + 1) // 2
        for r in range(half):
            for c in range(half):
                v = bool(rng.nf() < density); g[r][c] = g[r][n - 1 - c] = v
                if four: g[n - 1 - r][c] = g[n - 1 - r][n - 1 - c] = v
        if not four:
            for r in range(half, n):
                for c in range(half):
                    v = bool(rng.nf() < density); g[r][c] = g[r][n - 1 - c] = v
        if any(not any(r) for r in g) or any(not any(g[r][c] for r in range(n)) for c in range(n)): continue
        if line_solvable(g): return g, a, four


def pictures():
    """(elle cizilen 10x10, 5x5 ogretici) listeleri: (ad, izgara)."""
    s = open(KT, encoding="utf-8").read()
    out = [(nm, [[c == "#" for c in r] for r in re.findall(r'"([.#]+)"', body)]) for nm, body in re.findall(r'pic\("(\w+)", listOf\((.*?)\)\)', s)]
    return [p for p in out if len(p[1]) == 10], [p for p in out if len(p[1]) == 5]
