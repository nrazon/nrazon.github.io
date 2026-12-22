# -*- coding: utf-8 -*-
"""Tilelings Connect yol bulucu + ureticisinin Python tasimasi (olcum icin). Kaynak: connect/{ConnectBoard,ConnectGenerator}.kt."""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mahjong_port import Rnd, cls

NONE, DOWN, UP, LEFT, RIGHT, VS, HS = range(7)


def find(occ, rows, cols, a, b):
    """Kose noktalari [(r,c),...] ya da None."""
    def filled(r, c): return 0 <= r < rows and 0 <= c < cols and occ[r * cols + c]

    def clear(r1, c1, r2, c2):
        if r1 == r2: return not any(filled(r1, c) for c in range(min(c1, c2) + 1, max(c1, c2)))
        return not any(filled(r, c1) for r in range(min(r1, r2) + 1, max(r1, r2)))

    if a == b: return None
    ar, ac = divmod(a, cols); br, bc = divmod(b, cols)
    if (ar == br or ac == bc) and clear(ar, ac, br, bc): return [(ar, ac), (br, bc)]
    for r, c in ((ar, bc), (br, ac)):
        # Kotlin clear() ayni satir/sutunda olmayan uclara false doner; kose iki ucla hizalidir
        if not filled(r, c) and clear(ar, ac, r, c) and clear(r, c, br, bc): return [(ar, ac), (r, c), (br, bc)]
    best, bl = None, 1 << 30
    for c in range(-1, cols + 1):
        if c in (ac, bc) or filled(ar, c) or filled(br, c): continue
        if clear(ar, ac, ar, c) and clear(ar, c, br, c) and clear(br, c, br, bc):
            ln = abs(c - ac) + abs(br - ar) + abs(bc - c)
            if ln < bl: best, bl = [(ar, ac), (ar, c), (br, c), (br, bc)], ln
    for r in range(-1, rows + 1):
        if r in (ar, br) or filled(r, ac) or filled(r, bc): continue
        if clear(ar, ac, r, ac) and clear(r, ac, r, bc) and clear(r, bc, br, bc):
            ln = abs(r - ar) + abs(bc - ac) + abs(br - r)
            if ln < bl: best, bl = [(ar, ac), (r, ac), (r, bc), (br, bc)], ln
    return best


def gravity(rows, cols, v, present):
    n = rows * cols; frm = [-1] * n
    if v == NONE: return [i if present[i] else -1 for i in range(n)]

    def lane(cells):
        k = 0
        for i in cells:
            if present[i]: frm[cells[k]] = i; k += 1
    if v in (DOWN, UP):
        for c in range(cols): lane([((rows - 1 - i) if v == DOWN else i) * cols + c for i in range(rows)])
    elif v in (LEFT, RIGHT):
        for r in range(rows): lane([r * cols + (i if v == LEFT else cols - 1 - i) for i in range(cols)])
    elif v == VS:
        m = rows // 2
        for c in range(cols): lane([(m - 1 - i) * cols + c for i in range(m)]); lane([(m + i) * cols + c for i in range(rows - m)])
    else:
        m = cols // 2
        for r in range(rows): lane([r * cols + m - 1 - i for i in range(m)]); lane([r * cols + m + i for i in range(cols - m)])
    return frm


def spec(i):
    """(rows, cols, classes, variant, seed)."""
    seed = 0xC0FFEE + i * 7919
    if i <= 20: return 6, 8, 10 + (i - 1) * 8 // 19, NONE, seed
    if i <= 50: return 7, 10, 18 + (i - 21) * 2 // 29, NONE if i % 3 == 0 else DOWN, seed
    if i <= 90: return 8, 12, 20 + (i - 51) * 2 // 39, [DOWN, LEFT, UP, RIGHT, NONE][i % 5], seed
    if i <= 130: return 8, 14, 24 + (i - 91) * 2 // 39, [VS, HS, DOWN, VS, HS, LEFT][i % 6], seed
    return 9, 16, 28 + (i - 131) * 2 // 19, 1 + i % 6, seed


def peel(rows, cols, v, rnd):
    n = rows * cols; ids = list(range(n)); order = []
    while len(order) < n:
        occ = [x >= 0 for x in ids]; tiles = [i for i in range(n) if occ[i]]; rnd.shuffle(tiles); pair = None
        for i in range(len(tiles)):
            for j in range(i + 1, len(tiles)):
                if find(occ, rows, cols, tiles[i], tiles[j]): pair = (tiles[i], tiles[j]); break
            if pair: break
        if not pair: return None
        order += [ids[pair[0]], ids[pair[1]]]; ids[pair[0]] = ids[pair[1]] = -1
        if v != NONE:
            frm = gravity(rows, cols, v, [x >= 0 for x in ids]); ids = [ids[f] if f >= 0 else -1 for f in frm]
    return order


def generate(i):
    """(rows, cols, variant, siniflar listesi (hucre basina), cozum sirasi)."""
    rows, cols, k, v, seed = spec(i); rnd = Rnd(seed ^ (1 << 56)); n = rows * cols
    for _ in range(40):
        sub = rnd.fork(); order = peel(rows, cols, v, sub)
        if order is None: continue
        cl = list(range(36)); sub.shuffle(cl); pc = [cl[p % k] for p in range(n // 2)]; sub.shuffle(pc)
        cells = [-1] * n
        for p in range(n // 2):
            for q in (0, 1):
                if pc[p] >= 34: sub.ni(4)
                else: sub.ni(1)
                cells[order[2 * p + q]] = pc[p]
        return rows, cols, v, cells, order
    raise RuntimeError(i)
