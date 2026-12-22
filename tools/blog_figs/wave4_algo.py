# -*- coding: utf-8 -*-
"""Dalga 4: pentomino-dlx, mahjong-connect-two-turn-path-finding, ice-sliding, nonogram sekilleri.
Tahtalar tasima kodlariyla (connect_port, snowlings_port, Pentolings/tools/gen_dose.py) dogrulanir. Kullanim: py -3 -X utf8 tools/blog_figs/wave4_algo.py"""
import os
import sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from history_common import *
from PIL import Image
import connect_port as CP
import snowlings_port as SP
ROOT = os.path.dirname(G)
sys.path.insert(0, os.path.join(ROOT, "Pentolings", "tools"))
import gen_dose as GD

LANGS = ("en", "tr", "es", "pt")
PENTO, CONN, ICE, NONO = "pentomino-dlx", "mahjong-connect-two-turn-path-finding", "ice-sliding-puzzle-bfs-solver-and-level-generation", "nonogram-unique-solution-row-solver"


def shot(pid, lang, src, name, w=380):
    im = Image.open(src).convert("RGB")
    os.makedirs(os.path.join(G, "blog", "img", pid), exist_ok=True)
    im.resize((w, round(w * im.height / im.width)), Image.LANCZOS).save(os.path.join(G, "blog", "img", pid, f"{name}.{lang}.webp"), "WEBP", quality=88, method=6)


def head(d, t, s, width=1100):
    text(d, (50, 30), t, font(32, "bold")); text(d, (50, 80), s, font(20), DIM)
    assert d.textlength(s, font=font(20)) / S <= width, s


# ---------- pentomino ----------
P_TX = {
    "en": dict(t="Three rows that cover every column once", s="3×5 rectangle with P, U and V: 72 possible placements, 18 columns", a="Each chosen placement marks its piece column and five square columns", piece="piece"),
    "tr": dict(t="Her sütunu bir kez kaplayan üç satır", s="P, U ve V ile 3×5 dikdörtgen: 72 olası yerleşim, 18 sütun", a="Seçilen her yerleşim kendi parça sütununu ve beş kare sütununu işaretler", piece="parça"),
    "es": dict(t="Tres filas que cubren cada columna una vez", s="Rectángulo 3×5 con P, U y V: 72 colocaciones posibles, 18 columnas", a="Cada colocación elegida marca la columna de su pieza y cinco casillas", piece="pieza"),
    "pt": dict(t="Três linhas que cobrem cada coluna uma vez", s="Retângulo 3×5 com P, U e V: 72 posições possíveis, 18 colunas", a="Cada posição escolhida marca a coluna da peça e cinco casas", piece="peça"),
}
BOARD = ["VPPUU", "VPPPU", "VVVUU"]
PCOL = {"P": BLU, "U": YEL, "V": GRN}
SOL = GD.solve({(r, c) for r in range(3) for c in range(5)}, "PUV", limit=99)
assert len(SOL) == 4 and any(all(BOARD[r][c] == ch for ch, cs in s for r, c in cs) for s in SOL)


def fig_pento(lang):
    t = P_TX[lang]; im, d = canvas(); head(d, t["t"], t["s"])
    for r in range(3):
        for c in range(5):
            x, y = 50 + c * 78, 170 + r * 78
            rrect(d, (x, y, x + 74, y + 74), 10, fill=PCOL[BOARD[r][c]])
            text(d, (x + 37, y + 37), BOARD[r][c], font(28, "bold"), BG, "mm")
    x0, cw = 520, 34
    cols = ["P", "U", "V"] + [str(i) for i in range(1, 16)]
    for i, c in enumerate(cols):
        text(d, (x0 + i * cw + (14 if i >= 3 else 0) + 15, 180), c, font(17, "semi"), DIM, "mm")
    for k, ch in enumerate("PUV"):
        y = 205 + k * 70
        marks = {k} | {3 + r * 5 + c for r in range(3) for c in range(5) if BOARD[r][c] == ch}
        assert len(marks) == 6
        for i in range(18):
            x = x0 + i * cw + (14 if i >= 3 else 0)
            rrect(d, (x, y, x + 30, y + 50), 6, fill=PCOL[ch] if i in marks else None, outline=None if i in marks else LINE, width=2)
    for j, ln in enumerate(wrap(d, t["a"], font(21), 1080)):
        text(d, (600, 480 + j * 30), ln, font(21), TEXT, "ma")
    save(im, PENTO, "cover", lang)


# ---------- connect ----------
C_TX = {
    "en": dict(t="The four shapes the path finder tries", s="Green tiles are the pair, grey tiles block. The dashed area is the empty frame around the board", p=["Straight line: 0 turns", "L shape: 1 turn", "Z shape: 2 turns", "U shape through the frame: 2 turns"]),
    "tr": dict(t="Yol bulucunun denediği dört şekil", s="Yeşil taşlar çift, gri taşlar engel. Kesik alan tahtayı çevreleyen boş çerçeve", p=["Düz çizgi: 0 dönüş", "L şekli: 1 dönüş", "Z şekli: 2 dönüş", "Çerçeveden U şekli: 2 dönüş"]),
    "es": dict(t="Las cuatro formas que prueba el buscador", s="Las fichas verdes son la pareja, las grises bloquean. La zona punteada es el marco vacío", p=["Línea recta: 0 giros", "Forma de L: 1 giro", "Forma de Z: 2 giros", "Forma de U por el marco: 2 giros"]),
    "pt": dict(t="As quatro formas que o buscador testa", s="As peças verdes são o par, as cinzas bloqueiam. A área tracejada é a moldura vazia", p=["Linha reta: 0 curvas", "Forma de L: 1 curva", "Forma de Z: 2 curvas", "Forma de U pela moldura: 2 curvas"]),
}
# (A, B, engeller, beklenen kose sayisi) 3x4 tahtada (satir, sutun)
CASES = [((1, 0), (1, 3), [(0, 1), (2, 2)], 2), ((0, 0), (2, 3), [(1, 0), (1, 2)], 3), ((0, 0), (2, 3), [(0, 3), (2, 0), (1, 0), (1, 3)], 4), ((0, 0), (0, 3), [(0, 1), (1, 0), (1, 3)], 4)]


def fig_conn(lang):
    t = C_TX[lang]; im, d = canvas(); head(d, t["t"], t["s"])
    R, C, cs = 3, 4, 50
    for k, (a, b, blk, n) in enumerate(CASES):
        ox, oy = 110 + (k % 2) * 580, 130 + (k // 2) * 275
        occ = [False] * (R * C)
        for r, c in [a, b] + blk:
            occ[r * C + c] = True
        path = CP.find(occ, R, C, a[0] * C + a[1], b[0] * C + b[1])
        assert path and len(path) == n, (k, path)
        if k == 3:
            assert min(r for r, c in path) == -1
        for r in range(-1, R + 1):
            for c in range(-1, C + 1):
                x, y = ox + (c + 1) * cs, oy + (r + 1) * cs * 0.82
                inside = 0 <= r < R and 0 <= c < C
                fill = GRN if (r, c) in (a, b) else (DIM if (r, c) in blk else None)
                if inside:
                    rrect(d, (x + 3, y + 3, x + cs - 3, y + cs * 0.82 - 3), 6, fill=fill, outline=LINE, width=2)
                else:
                    for q in range(0, int(cs - 8), 10):
                        d.line([((x + 4 + q) * S, (y + 4) * S), ((x + 9 + q) * S, (y + 4) * S)], fill=LINE, width=S)
        pts = [((ox + (c + 1.5) * cs) * S, (oy + (r + 1.5) * cs * 0.82) * S) for r, c in path]
        d.line(pts, fill=YEL, width=5 * S, joint="curve")
        text(d, (ox + 3 * cs, oy + 5 * cs * 0.82 + 8), t["p"][k], font(20, "semi"), TEXT, "ma")
    save(im, CONN, "shapes", lang)


# ---------- buz ----------
I_TX = {
    "en": dict(t="Breadth-first search, layer by layer", s="4×3 board: the gift is found in layer 3, so the minimum is 3 moves, e.g. right, down, right", l=["Start", "After 1 move", "After 2 moves", "After 3 moves"], n="new states", w="Gift reached"),
    "tr": dict(t="Genişlik öncelikli arama, katman katman", s="4×3 tahta: hediye 3. katmanda bulunur, en az 3 hamle, örneğin sağ, aşağı, sağ", l=["Başlangıç", "1 hamle sonra", "2 hamle sonra", "3 hamle sonra"], n="yeni durum", w="Hediyeye ulaşıldı"),
    "es": dict(t="Búsqueda en anchura, capa por capa", s="Tablero 4×3: el regalo aparece en la capa 3, mínimo 3 jugadas, p. ej. derecha, abajo, derecha", l=["Inicio", "Tras 1 jugada", "Tras 2 jugadas", "Tras 3 jugadas"], n="estados nuevos", w="Regalo alcanzado"),
    "pt": dict(t="Busca em largura, camada por camada", s="Tabuleiro 4×3: o presente aparece na camada 3, mínimo de 3 jogadas, p. ex. direita, baixo, direita", l=["Início", "Após 1 jogada", "Após 2 jogadas", "Após 3 jogadas"], n="estados novos", w="Presente alcançado"),
}
ICEB = (4, 3, "...#....#..G")
assert len(SP.solve(ICEB, (0, 0))[0]) == 3  # sag, asagi, sag da asagi, sag, asagi da 3 hamle


def layers():
    seen = {(0, 0, 0)}; cur = [(0, 0, 0)]; out = [list(cur)]
    for depth in range(3):
        nxt = []; won = False
        for s in cur:
            for k in range(4):
                r, w, m = SP.slide(ICEB, s, k)
                if not m: continue
                won |= w
                if r not in seen: seen.add(r); nxt.append(r)
        out.append(nxt); cur = nxt
    assert won
    return out


def fig_ice(lang):
    t = I_TX[lang]; im, d = canvas(); head(d, t["t"], t["s"])
    ls = layers(); old = set()
    for k, lay in enumerate(ls):
        x0 = 50 + k * 285; text(d, (x0 + 122, 140), t["l"][k], font(21, "semi"), TEXT, "ma")
        for r in range(3):
            for c in range(4):
                x, y = x0 + c * 61, 185 + r * 61
                ch = ICEB[2][r * 4 + c]
                rrect(d, (x, y, x + 57, y + 57), 8, fill=DIM if ch == "#" else PANEL, outline=LINE, width=2)
                if ch == "G":
                    rrect(d, (x + 14, y + 14, x + 43, y + 43), 5, fill=RED)
                if (c, r, 0) in lay:
                    d.ellipse([(x + 12) * S, (y + 12) * S, (x + 45) * S, (y + 45) * S], fill=GRN if not (ch == "G") else YEL)
                elif (c, r, 0) in old:
                    d.ellipse([(x + 22) * S, (y + 22) * S, (x + 35) * S, (y + 35) * S], fill=LINE)
        old |= set(lay)
        label = t["w"] if k == 3 else f"{len(lay)} {t['n']}" if k else ""
        text(d, (x0 + 122, 385), label, font(19), YEL if k == 3 else DIM, "ma")
    save(im, ICE, "bfs", lang)


# ---------- nonogram ----------
N_TX = {
    "en": dict(t="The overlap: clue 7 on a line of 10", s="Squares filled in both extreme positions are certain", a="Block pushed all the way left", b="Block pushed all the way right", c="In both: certainly filled",
               pt="A generated level: free-play picture 11", ps="10×10, four-fold mirrored, solved by line logic alone"),
    "tr": dict(t="Örtüşme: 10'luk satırda 7 ipucu", s="İki uç konumda da dolu olan kareler kesindir", a="Blok en sola dayalı", b="Blok en sağa dayalı", c="İkisinde de: kesin dolu",
               pt="Üretilmiş bir bölüm: serbest oyunun 11. resmi", ps="10×10, dört yöne aynalı, yalnız satır mantığıyla çözülür"),
    "es": dict(t="El solapamiento: pista 7 en una línea de 10", s="Las casillas llenas en las dos posiciones extremas son seguras", a="Bloque pegado a la izquierda", b="Bloque pegado a la derecha", c="En ambos: seguro llenas",
               pt="Un nivel generado: dibujo 11 del juego libre", ps="10×10, con simetría cuádruple, se resuelve solo con lógica de línea"),
    "pt": dict(t="A sobreposição: pista 7 numa linha de 10", s="Casas cheias nas duas posições extremas são certas", a="Bloco encostado à esquerda", b="Bloco encostado à direita", c="Nas duas: cheias com certeza",
               pt="Uma fase gerada: figura 11 do jogo livre", ps="10×10, com simetria quádrupla, resolvida só com lógica de linha"),
}


def fig_overlap(lang):
    t = N_TX[lang]; im, d = canvas(); head(d, t["t"], t["s"])
    sol = SP.solve_line([0] * 10, [7]); assert [i for i, v in enumerate(sol) if v == 1] == [3, 4, 5, 6]
    for k, (lab, filled, col) in enumerate(((t["a"], range(0, 7), BLU), (t["b"], range(3, 10), YEL), (t["c"], range(3, 7), GRN))):
        y = 170 + k * 130
        for j, ln in enumerate(wrap(d, lab, font(22, "semi"), 330)):
            text(d, (50, y + 20 + j * 30), ln, font(22, "semi"), TEXT)
        for i in range(10):
            x = 420 + i * 72
            rrect(d, (x, y, x + 66, y + 80), 10, fill=col if i in filled else None, outline=LINE, width=2)
            if k == 0:
                text(d, (x + 33, y - 18), str(i + 1), font(17), DIM, "mm")
    save(im, NONO, "overlap", lang)


PIC = SP.gen_nono(10, 10)[0]


def fig_picture(lang):
    t = N_TX[lang]; im, d = canvas(); head(d, t["pt"], t["ps"])
    cs, x0, y0 = 44, 500, 200
    for r in range(10):
        text(d, (x0 - 14, y0 + r * cs + cs / 2), "  ".join(map(str, SP.clue(PIC[r]))), font(19, "semi"), TEXT, "rm")
        for c in range(10):
            x, y = x0 + c * cs, y0 + r * cs
            rrect(d, (x + 2, y + 2, x + cs - 2, y + cs - 2), 6, fill=BLU if PIC[r][c] else None, outline=LINE, width=2)
    for c in range(10):
        cl = SP.clue([PIC[r][c] for r in range(10)])
        for k, v in enumerate(cl):
            text(d, (x0 + c * cs + cs / 2, y0 - 14 - (len(cl) - 1 - k) * 22), str(v), font(19, "semi"), TEXT, "mm")
    assert max(len(SP.clue([PIC[r][c] for r in range(10)])) for c in range(10)) <= 3
    save(im, NONO, "picture", lang)


if __name__ == "__main__":
    for lang in LANGS:
        fig_pento(lang); fig_conn(lang); fig_ice(lang); fig_overlap(lang); fig_picture(lang)
        shot(PENTO, lang, os.path.join(ROOT, "Pentolings", "market_assets", "screenshots", lang, "02_fit.png"), "fit")
        shot(CONN, lang, os.path.join(ROOT, "Tilelings", "market_assets", "screenshots", lang, "03_connect.png"), "connect", 400)
        shot(ICE, lang, os.path.join(ROOT, "Snowlings", "market_assets", "screenshots", lang, "2.png"), "slide")
