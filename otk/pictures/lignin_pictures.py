"""Water-pipe walls, leaves losing water, early embryos, growing up and food chains.

Drawn with the illustration kit from ``otk.sets._support.lignin_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.lignin_diagrams import LEAVES

from .carpel_pictures import LEAF_EDGE, leaf
from .illustration import Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

ARROW = "#3a4a60"


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q61: pipe walls ----------------------------------------------------------------------------------------
def make_four_pipe_walls_under_suction(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8f8f4")
    lignin, soft, water = "#c8504a", "#bcd4a0", "#8ac8ec"
    for part, (px, py) in zip(spec.parts, corners):
        x, top, low = px + 290, py + 60, py + 350

        def side(s, far):
            if part == "bare":
                return smooth([(x + s * far, top), (x + s * (far - 8), top + 60), (x + s * (far - 62), top + 145), (x + s * (far - 8), low - 60), (x + s * far, low)])
            return [(x + s * far, top + (low - top) * k / 20) for k in range(21)]
        wall = [*side(-1, 104), *reversed(side(1, 104))]
        c.solid(wall, lignin if part in ("full", "bubble") else soft, depth=8, shadow=4, width=3.2, edge="#4a1410" if part in ("full", "bubble") else "#4a6a2a")
        room = [*side(-1, 76), *reversed(side(1, 76))]
        c.solid(room, water, depth=9, width=2.4, edge="#2a6a94")
        if part == "rings":
            for k in range(6):
                b = top + 26 + 47 * k
                ring = smooth([(x - 90, b), (x - 40, b + 19), (x + 40, b + 19), (x + 90, b)])
                c.line(ring, 20, "#4a1410")
                c.line(ring, 14, lignin)
        elif part != "bare":
            for s in (-1, 1):
                for k in range(5):
                    b = top + 38 + 53 * k
                    c.solid(rounded(x + s * 90 - 15, b - 7, x + s * 90 + 15, b + 7, 5), water, depth=2, width=1.8, edge="#4a1410")
            if part == "bubble":
                c.solid(smooth([(x, top + 70), (x + 62, top + 96), (x + 68, top + 150), (x + 58, top + 204), (x, top + 226), (x - 58, top + 204), (x - 68, top + 150), (x - 62, top + 96)], True), "#fbfdfe", depth=12, width=2.8, edge="#4a7a94")
                c.text(x, top + 148, "air", 26)
        if part != "bubble":
            for b in ((low - 24, low - 96), (top + 96, top + 22)):
                c.arrow([(x, b[0]), (x, b[1])], 8, "#1c5a94", 27)
        else:
            c.arrow([(x, low - 8), (x, low - 52)], 8, "#1c5a94", 25)
        for b in (top + 145,) if part != "bare" else ():
            for s in (-1, 1):
                c.arrow([(x + s * 176, b), (x + s * 122, b)], 6, "#8a94a4", 20)
        if part == "bare":
            for s in (-1, 1):
                c.arrow([(x + s * 176, top + 145), (x + s * 62, top + 145)], 9, "#8a94a4", 28)
        c.text(px + 78, py + 208, "pull", 22, "#5a6474")
    for a, tone, word, off in ((330, lignin, "lignin", 76), (550, soft, "soft wall", 98), (806, water, "water", 74)):
        c.solid(rounded(a - 19, 842, a + 19, 872, 7), tone, depth=4, width=2.4, edge=_dark(tone))
        c.text(a + off, 857, word, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q62: leaves losing water -----------------------------------------------------------------------------------
def make_leaves_losing_water(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#dff0fa")
    for part, (px, py) in zip(spec.parts, corners):
        _, pore, way, _ = LEAVES[part]
        sky = {"gale": "#d4ecfb", "still": "#e8eef0", "night": "#26344e", "drops": "#dcd8ea"}[part]
        c.solid(rounded(px + 1, py + 1, px + 575, py + 390, 23), sky, depth=0, width=2, edge="#c3ced9")
        ink = "#f4f8fc" if part == "night" else ARROW
        if part in ("gale", "still"):
            for k in range(12):
                t = math.radians(30 * k)
                c.line([(px + 500 + 40 * math.cos(t), py + 66 + 40 * math.sin(t)), (px + 500 + 52 * math.cos(t), py + 66 + 52 * math.sin(t))], 5, "#e8a820")
            c.solid(ellipse(px + 500, py + 66, 31, 31), "#f8cc40", depth=9, width=2.8, edge="#a87010")
        elif part == "night":
            c.solid([(px + 500 + 34 * math.cos(math.radians(t)), py + 70 + 34 * math.sin(math.radians(t))) for t in range(50, 291, 8)] + [(px + 517 + 31 * math.cos(math.radians(t)), py + 61 + 31 * math.sin(math.radians(t))) for t in range(270, 69, -8)], "#f8ecb0", depth=5, width=2.4, edge="#a8984a")
            for a, b in ((330, 50), (410, 100), (250, 90), (180, 44)):
                c.solid(ellipse(px + a, py + b, 3.4, 3.4), "#ffffff", depth=0, width=0.6, edge="#ffffff")
        if part in ("still", "drops"):
            for b in (330, 352, 372) if part == "still" else (36, 60, 84):
                c.line(smooth([(px + 220, py + b), (px + 270, py + b - 7), (px + 330, py + b + 5), (px + 480 - (90 if part == "drops" else 104), py + b)]), 9, "#ffffff", alpha=0.75)
        # the leaf
        c.solid(smooth([(px + 26, py + 236), (px + 90, py + 152), (px + 190, py + 128), (px + 290, py + 170), (px + 344, py + 226), (px + 270, py + 286), (px + 170, py + 306), (px + 80, py + 286)], True), "#6ab04a" if part != "night" else "#3a7a4a", depth=12, shadow=4, width=3.2, edge=LEAF_EDGE)
        c.line([(px + 8, py + 240), (px + 330, py + 226)], 6, "#c8e8a0")
        for k in range(5):
            for s in (-1, 1):
                a = px + 80 + 48 * k
                c.line(smooth([(a, py + 236 - 2 * k), (a + 14, py + 234 + s * 26), (a + 40, py + 232 + s * 46)]), 2.8, "#c8e8a0")
        # the pore, close up
        x, y = px + 462, py + 236
        c.line([(px + 270, py + 268), (x - 70, y + 58)], 2.4, "#8a96a4")
        c.line([(px + 270, py + 262), (x - 74, y - 46)], 2.4, "#8a96a4")
        c.solid(ellipse(x, y, 90, 90), "#e8f6d8", depth=4, shadow=3, width=4, edge="#6a7684")
        gap = 21 if pore == "open" else 2
        for s in (-1, 1):
            c.solid(smooth([(x + s * 3, y - 62), (x + s * (gap + 26), y - 46), (x + s * (gap + 36), y), (x + s * (gap + 26), y + 46), (x + s * 3, y + 62), (x + s * gap, y + 26), (x + s * gap, y - 26)], True), "#7ac05a", depth=8, width=3, edge=LEAF_EDGE)
            for b in (-26, 0, 26):
                c.solid(ellipse(x + s * (gap + 20), y + b, 6, 7), "#2f7a2a", depth=2, width=1.4, edge="#123c10")
        if pore == "open":
            c.shape(smooth([(x, y - 58), (x + 19, y - 24), (x + 19, y + 24), (x, y + 58), (x - 19, y + 24), (x - 19, y - 24)], True), "#1c3a1c", depth=0)
        if part == "gale":
            for k in range(3):
                c.arrow(smooth([(px + 92 + 16 * k, py + 48 + 26 * k), (px + 170, py + 38 + 26 * k), (px + 260, py + 58 + 26 * k), (px + 384 - 12 * k, py + 48 + 26 * k)]), 6, "#7aa4bc", 21)
        if way == "vapour":
            n = {"gale": 26, "still": 9, "night": 1}[part]
            for k in range(n):
                a = px + 76 + 230 * ((k + 0.5) / n)
                b = py + 320 + 48 * ((k * 0.618) % 1)
                if part == "still":
                    b = py + 310 + 12 * ((k * 0.618) % 1)
                c.solid(ellipse(a, b, 6, 6), "#5ab0e4", depth=3, width=1.8, edge="#12486a")
        else:
            for a, b in ((48, 270), (96, 304), (164, 322), (232, 312), (292, 284), (348, 238)):
                c.solid(smooth([(px + a, py + b - 17), (px + a + 12, py + b + 4), (px + a, py + b + 15), (px + a - 12, py + b + 4)], True), "#6ac0f0", depth=6, shadow=1, width=2.4, edge="#12486a")
        c.text(x, y + 118, "pore " + pore, 22, ink)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q66: early embryos --------------------------------------------------------------------------------------------
def make_early_embryo_stages(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#eef4fa")
    outer, middle, inner = "#6aa8e0", "#e0605a", "#f0c840"
    for part, (px, py) in zip(spec.parts, corners):
        x, y = px + 292, py + (204 if part != "fold_in" else 192)
        if part == "split":
            r = 66
            for a, cells in ((-186, 1), (0, 4), (186, 16)):
                cx = x + a
                c.solid(ellipse(cx, y, r + 9, r + 9), "#f4f8fc", depth=3, shadow=3, width=2.6, edge="#8aa4bc")
                if cells == 1:
                    c.solid(ellipse(cx, y, r, r), "#f8d8a8", depth=12, width=2.8, edge="#8a5a20")
                    c.solid(ellipse(cx, y, 15, 15), "#8a6ab0", depth=4, width=1.8, edge="#3a2456")
                    continue
                spots = [(s * 31, q * 31) for s in (-1, 1) for q in (-1, 1)] if cells == 4 else [(50 * math.cos(math.radians(36 * k)), 50 * math.sin(math.radians(36 * k))) for k in range(10)] + [(25 * math.cos(math.radians(72 * k)), 25 * math.sin(math.radians(72 * k))) for k in range(5)] + [(0, 0)]
                q = 32 if cells == 4 else 16.4
                for u, v in spots:
                    c.solid(ellipse(cx + u, y + v, q, q), "#f8d8a8", depth=q * 0.35, width=2.2, edge="#8a5a20")
                    c.solid(ellipse(cx + u, y + v, q * 0.3, q * 0.3), "#8a6ab0", depth=2, width=1.4, edge="#3a2456")
            for a in (-93, 93):
                c.arrow([(x + a - 17, y), (x + a + 17, y)], 7, ARROW, 21)
        elif part == "fold_in":
            def ring(r, tone, n, size, start=0.0, stop=360.0):
                for k in range(n):
                    t = math.radians(start + (stop - start) * k / (n - 1 if stop - start < 360 else n))
                    c.solid(ellipse(x + r * math.cos(t), y - 4 + r * math.sin(t), size, size), tone, depth=5, width=2.2, edge=_dark(tone))
            ring(138, outer, 24, 19, 112, 428)
            pocket = smooth([(x - 26, y + 142), (x - 34, y + 60), (x - 62, y - 10), (x - 32, y - 62), (x + 32, y - 62), (x + 62, y - 10), (x + 34, y + 60), (x + 26, y + 142)])
            for k in range(2, len(pocket), 5):
                c.solid(ellipse(*pocket[k], 16, 16), inner, depth=5, width=2.2, edge=_dark(inner))
            for s in (-1, 1):
                for a, b in ((84, 62), (100, 26), (74, 92)):
                    c.solid(ellipse(x + s * a, y + b, 14, 14), middle, depth=4, width=2, edge=_dark(middle))
                c.arrow(smooth([(x + s * 74, y + 172), (x + s * 26, y + 178), (x + s * 5, y + 128)]), 6, ARROW, 21)
        elif part == "tube":
            c.solid(ellipse(x, y + 22, 176, 134), outer, depth=12, shadow=4, width=3.2, edge=_dark(outer))
            c.solid(ellipse(x, y + 24, 158, 116), "#fbfdfe", depth=5, width=2.2, edge=_dark(outer))
            for s in (-1, 1):
                c.solid(smooth([(x + s * 38, y - 44), (x + s * 98, y - 44), (x + s * 132, y + 14), (x + s * 112, y + 74), (x + s * 76, y + 40), (x + s * 62, y - 4)], True), middle, depth=8, width=2.6, edge=_dark(middle))
            c.solid(ellipse(x, y - 46, 33, 38), "#4a6ac8", depth=9, width=3, edge="#142a6a")
            c.solid(ellipse(x, y - 46, 11, 18), "#fbfdfe", depth=2, width=2, edge="#142a6a")
            c.solid(ellipse(x, y + 12, 15, 15), "#c85a9a", depth=5, width=2.4, edge="#5a1440")
            c.solid(ellipse(x, y + 78, 54, 38), inner, depth=8, width=2.8, edge=_dark(inner))
            c.solid(ellipse(x, y + 78, 31, 18), "#fbf6e4", depth=3, width=2, edge=_dark(inner))
        else:
            body = smooth([(x - 176, y - 22), (x - 146, y - 74), (x - 84, y - 84), (x - 26, y - 52), (x + 60, y - 46), (x + 144, y - 24), (x + 206, y + 6), (x + 142, y + 18), (x + 66, y + 34), (x - 20, y + 66), (x - 88, y + 56), (x - 122, y + 24), (x - 164, y + 12)], True)
            c.solid(body, "#f4c8a8", depth=16, shadow=5, width=3.4, edge="#8a4a2a")
            c.line(smooth([(x - 126, y - 62), (x - 60, y - 66), (x, y - 38), (x + 80, y - 30), (x + 176, y - 2)]), 9, "#4a6ac8")
            for k in range(9):
                a, b = x - 6 + 19 * k, y - 17 + 3.2 * k
                c.solid(place(rounded(-7, -14, 7, 14, 4), a, b, 14), middle, depth=3, width=2, edge=_dark(middle))
            c.solid(ellipse(x - 132, y - 32, 18, 18), "#fbfdfe", depth=4, width=2.8, edge="#1c2430")
            c.shape(ellipse(x - 134, y - 32, 8, 8), "#1c2430", depth=0)
            c.solid(ellipse(x - 54, y + 36, 21, 19), "#d8303c", depth=6, width=2.4, edge="#5a0a14")
            for k in range(3):
                c.line(smooth([(x - 98 + 15 * k, y - 8), (x - 93 + 15 * k, y + 5), (x - 98 + 15 * k, y + 18)]), 4, "#a85a3a")
            c.text(x - 130, y + 122, "head", 24)
            c.text(x + 178, y + 60, "tail", 24)
    for a, tone, word, off in ((290, outer, "outer layer", 106), (550, middle, "middle layer", 114), (830, inner, "inner layer", 104)):
        c.solid(ellipse(a, 857, 14, 14), tone, depth=4, width=2.2, edge=_dark(tone))
        c.text(a + off, 857, word, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q67: from small to grown ------------------------------------------------------------------------------------------
def _silverfish(c, x, y, k):
    for s in (-1, 1):
        c.line(smooth([(x + s * 6 * k, y - 48 * k), (x + s * 20 * k, y - 74 * k), (x + s * 28 * k, y - 94 * k)]), 3, "#5a6474")
        c.line(smooth([(x + s * 5 * k, y + 62 * k), (x + s * 13 * k, y + 84 * k), (x + s * 26 * k, y + 104 * k)]), 3, "#5a6474")
        for b in (-32, -14, 4):
            c.line([(x + s * 17 * k, y + b * k), (x + s * 38 * k, y + (b + 13) * k)], 3.4, "#5a6474")
    c.line([(x, y + 64 * k), (x, y + 112 * k)], 3, "#5a6474")
    c.solid(smooth([(x, y - 56 * k), (x + 19 * k, y - 46 * k), (x + 24 * k, y - 18 * k), (x + 16 * k, y + 30 * k), (x + 5 * k, y + 70 * k), (x - 5 * k, y + 70 * k), (x - 16 * k, y + 30 * k), (x - 24 * k, y - 18 * k), (x - 19 * k, y - 46 * k)], True), "#b8c4d0", depth=7 * k, shadow=2, width=2.6, edge="#3a4654")
    for j in range(8):
        w = (22, 23, 21, 18, 16, 13, 10, 8)[j] * k
        c.line(smooth([(x - w, y + (-26 + 12 * j) * k), (x, y + (-21 + 12 * j) * k), (x + w, y + (-26 + 12 * j) * k)]), 2, "#5a6474")


def _bug(c, x, y, k, wings):
    for s in (-1, 1):
        c.line(smooth([(x + s * 18 * k, y - 42 * k), (x + s * 46 * k, y - 62 * k), (x + s * 34 * k, y - 92 * k)]), 9 * k, "#5a3a14")
        for b, d in ((-6, 22), (16, 58)):
            c.line([(x + s * 26 * k, y + b * k), (x + s * 56 * k, y + (b + 6) * k), (x + s * 66 * k, y + (b + d) * k)], 6 * k, "#5a3a14")
    c.solid(smooth([(x, y - 70 * k), (x + 26 * k, y - 48 * k), (x + 40 * k, y), (x + 28 * k, y + 56 * k), (x, y + 80 * k), (x - 28 * k, y + 56 * k), (x - 40 * k, y), (x - 26 * k, y - 48 * k)], True), "#b8843c", depth=10 * k, shadow=2, width=2.8, edge="#4a2c0c")
    for s in (-1, 1):
        c.solid(ellipse(x + s * 13 * k, y - 57 * k, 7 * k, 6 * k), "#1c1410", depth=2, width=1.2, edge="#1c1410")
    c.line([(x - 30 * k, y - 34 * k), (x + 30 * k, y - 34 * k)], 2.6, "#4a2c0c")
    if wings == 2:
        for s in (-1, 1):
            c.solid(smooth([(x + s * 2 * k, y - 28 * k), (x + s * 33 * k, y - 26 * k), (x + s * 38 * k, y + 10 * k), (x + s * 14 * k, y + 74 * k), (x - s * 6 * k, y + 60 * k)], True), "#8a5a20", depth=6, width=2.4, edge="#3a2008")
    else:
        for j in range(6):
            c.line([(x - (36 - 4 * j) * k, y + (-6 + 13 * j) * k), (x + (36 - 4 * j) * k, y + (-6 + 13 * j) * k)], 2, "#7a5214")
        if wings:
            for s in (-1, 1):
                c.solid(smooth([(x + s * 4 * k, y - 28 * k), (x + s * 32 * k, y - 26 * k), (x + s * 27 * k, y + 14 * k), (x + s * 12 * k, y + 6 * k)], True), "#8a5a20", depth=4, width=2.2, edge="#3a2008")


def make_small_to_grown_in_four_animals(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f9f2")
    for part, (px, py) in zip(spec.parts, corners):
        y = py + 204
        xs = (px + 122, px + 288, px + 464)
        if part == "same":
            for x, k in zip(xs, (0.5, 0.82, 1.14)):
                _silverfish(c, x, y - 18, k)
        elif part == "part":
            for x, k, w in zip(xs, (0.56, 0.84, 1.16), (0, 1, 2)):
                _bug(c, x, y + 4, k, w)
        elif part == "full":
            x = xs[0]
            c.solid(smooth([(x - 26, y - 52), (x + 22, y - 48), (x + 44, y - 4), (x + 22, y + 44), (x - 28, y + 48), (x - 30, y + 24), (x + 2, y + 16), (x + 10, y - 4), (x, y - 20), (x - 30, y - 24)], True), "#fbf4dc", depth=9, shadow=2, width=2.8, edge="#a8904a")
            for t in (-64, -32, 0, 32, 64):
                a = math.radians(t)
                c.line([(x - 6 + 20 * math.cos(a), y - 2 + 22 * math.sin(a)), (x - 6 + 45 * math.cos(a), y - 2 + 46 * math.sin(a))], 2.2, "#c8b070")
            x = xs[1]
            c.solid([(x + 60 * math.cos(math.radians(60 * j + 30)) * 0.92, y + 92 * math.sin(math.radians(60 * j + 30))) for j in range(6)], "#f0c050", depth=6, shadow=2, width=3.2, edge="#8a5a10")
            c.solid(smooth([(x, y - 66), (x + 24, y - 48), (x + 20, y - 26), (x + 28, y), (x + 21, y + 40), (x, y + 64), (x - 21, y + 40), (x - 28, y), (x - 20, y - 26), (x - 24, y - 48)], True), "#fdf8e8", depth=8, width=2.8, edge="#a8904a")
            for s in (-1, 1):
                c.solid(ellipse(x + s * 13, y - 47, 6, 9), "#a86a6a", depth=2, width=1.6, edge="#5a2a2a")
                c.line(smooth([(x + s * 18, y - 20), (x + s * 8, y + 4), (x + s * 13, y + 30)]), 2.6, "#a8904a")
            x = xs[2]
            for s in (-1, 1):
                for t, far in ((-24, 92), (16, 68)):
                    c.solid(place(smooth([(0, 0), (far * 0.5, -19), (far, -4), (far * 0.6, 17)], True), x, y - 16, t if s > 0 else 180 - t), "#e4f2fa", depth=4, shadow=1, width=2.4, edge="#5a7a90")
                for b in (-22, -8, 8):
                    c.line([(x + s * 14, y + b), (x + s * 34, y + b + 24)], 4, "#3a2410")
                c.line(smooth([(x + s * 7, y - 56), (x + s * 20, y - 76), (x + s * 32, y - 72)]), 3.4, "#3a2410")
            c.solid(smooth([(x, y - 6), (x + 28, y + 10), (x + 30, y + 44), (x, y + 88), (x - 30, y + 44), (x - 28, y + 10)], True), "#f0b430", depth=9, width=2.8, edge="#3a2410")
            for b, w in ((20, 28), (40, 28), (60, 20)):
                c.line(smooth([(x - w, y + b), (x, y + b + 6), (x + w, y + b)]), 9, "#3a2410")
            c.solid(ellipse(x, y - 16, 25, 22), "#c8842c", depth=8, width=2.6, edge="#3a2410")
            c.solid(ellipse(x, y - 48, 21, 17), "#5a3a14", depth=6, width=2.6, edge="#241408")
        else:
            for x, legs, tail, k in ((xs[0] - 26, 0, 0.8, 0.86), (xs[1] - 10, 1, 0.6, 0.95)):
                c.solid(smooth([(x + 18 * k, y - 15 * k), (x + 60 * k, y - 25 * k * tail), (x + 34 * k + 66 * tail, y + 2), (x + 60 * k, y + 25 * k * tail), (x + 18 * k, y + 15 * k)], True), "#7a9a5a", depth=4, width=2.4, edge="#243c14")
                if legs:
                    for s in (-1, 1):
                        c.line([(x + 16, y + s * 24), (x + 34, y + s * 50), (x + 8, y + s * 60), (x + 24, y + s * 74)], 8, "#243c14")
                        c.line([(x + 16, y + s * 24), (x + 34, y + s * 50), (x + 8, y + s * 60), (x + 24, y + s * 74)], 4, "#7a9a5a")
                        c.line([(x - 20, y + s * 24), (x - 32, y + s * 44)], 6, "#243c14")
                c.solid(ellipse(x - 8 * k, y, 44 * k, 34 * k), "#7a9a5a", depth=11, shadow=2, width=2.8, edge="#243c14")
                for s in (-1, 1):
                    c.solid(ellipse(x - 34 * k, y + s * 15 * k, 6 * k, 6 * k), "#14181e", depth=2, width=1.2, edge="#14181e")
                if not legs:
                    for s in (-1, 1):
                        for j in range(3):
                            c.line([(x - 12 + 8 * j, y + s * 28), (x - 8 + 10 * j, y + s * 46)], 3, "#d8606a")
            x = xs[2]
            for s in (-1, 1):
                c.solid(smooth([(x + s * 26, y + 16), (x + s * 74, y + 8), (x + s * 84, y + 42), (x + s * 50, y + 60), (x + s * 26, y + 54)], True), "#5aa04a", depth=6, width=2.6, edge="#1c4a14")
                c.line([(x + s * 56, y + 58), (x + s * 88, y + 70)], 8, "#1c4a14")
                c.line([(x + s * 24, y + 50), (x + s * 34, y + 74)], 10, "#1c4a14")
            c.solid(smooth([(x, y - 56), (x + 44, y - 42), (x + 54, y - 2), (x + 40, y + 54), (x, y + 68), (x - 40, y + 54), (x - 54, y - 2), (x - 44, y - 42)], True), "#6ab85a", depth=13, shadow=2, width=2.8, edge="#1c4a14")
            for s in (-1, 1):
                c.solid(ellipse(x + s * 29, y - 52, 17, 17), "#fbf4c8", depth=4, width=2.6, edge="#1c4a14")
                c.shape(ellipse(x + s * 29, y - 52, 7, 9), "#14181e", depth=0)
            c.line(smooth([(x - 34, y - 8), (x, y + 4), (x + 34, y - 8)]), 3.6, "#1c4a14")
        for a in (px + 200, px + 370):
            c.arrow([(a - 11, py + 348), (a + 21, py + 348)], 6, ARROW, 19)
        c.text(px + 122, py + 348, "young", 22)
        c.text(px + 288, py + 348, "older", 22)
        c.text(px + 464, py + 348, "adult", 22)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q70: food chains -----------------------------------------------------------------------------------------------------
def _hen(c, x, y, k=1.0):
    for a in (-6, 14):
        c.line([(x + a * k, y + 38 * k), (x + a * k, y + 66 * k), (x + (a - 13) * k, y + 70 * k)], 4.4 * k, "#c8801c")
    c.solid(smooth([(x + 40 * k, y - 8 * k), (x + 78 * k, y - 50 * k), (x + 84 * k, y - 14 * k), (x + 62 * k, y + 22 * k)], True), "#7a3a1c", depth=6, width=2.6, edge="#3a1808")
    c.solid(smooth([(x - 40 * k, y - 62 * k), (x - 24 * k, y - 58 * k), (x - 14 * k, y - 20 * k), (x + 34 * k, y - 16 * k), (x + 62 * k, y + 6 * k), (x + 40 * k, y + 38 * k), (x, y + 46 * k), (x - 36 * k, y + 26 * k), (x - 46 * k, y - 14 * k), (x - 54 * k, y - 44 * k)], True), "#c8703a", depth=11, shadow=2, width=2.8, edge="#4a200a")
    c.solid(smooth([(x - 2 * k, y - 4 * k), (x + 42 * k, y + 2 * k), (x + 26 * k, y + 26 * k), (x + 2 * k, y + 20 * k)], True), "#a8522a", depth=5, width=2.2, edge="#4a200a")
    c.solid(smooth([(x - 54 * k, y - 60 * k), (x - 50 * k, y - 78 * k), (x - 42 * k, y - 68 * k), (x - 36 * k, y - 80 * k), (x - 30 * k, y - 66 * k), (x - 24 * k, y - 58 * k), (x - 40 * k, y - 54 * k)], True), "#d8303c", depth=3, width=2.2, edge="#5a0a14")
    c.solid([(x - 52 * k, y - 52 * k), (x - 72 * k, y - 43 * k), (x - 52 * k, y - 37 * k)], "#f0b030", depth=3, width=2.2, edge="#7a4a08")
    c.solid(ellipse(x - 41 * k, y - 48 * k, 4 * k, 4 * k), "#14181e", depth=1, width=1, edge="#14181e")


def make_four_food_chains_to_sort(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f4f8ee")
    for part, (px, py) in zip(spec.parts, corners):
        xs, y = (px + 112, px + 292, px + 468), py + 196
        for k, x in enumerate(xs):
            c.solid(ellipse(x, y, 82, 92), "#ffffff" if part != "water" else "#dcf0f8", depth=3, shadow=3, width=3, edge="#a8b8a0" if part != "water" else "#7ab0c8")
        for a, b in ((xs[0], xs[1]), (xs[1], xs[2])):
            c.arrow([(a + 73, y - 112), (b - 60, y - 112)], 8, ARROW, 25)
        a, b, d = xs
        if part == "litter":
            for u, v, t, tone in ((-52, 40, -20, "#a8622a"), (6, 46, 12, "#8a4a1c"), (-34, 6, 24, "#c8843c"), (18, 14, -34, "#a8622a"), (-20, -30, -8, "#c87a3a"), (-44, 62, 6, "#7a4218")):
                leaf(c, a + u, y + v, 60, 32, t, tone, "#3a1c08")
            path = smooth([(b - 58, y + 36), (b - 30, y - 12), (b, y + 18), (b + 24, y - 32), (b + 56, y - 10)])
            c.line(path, 23, "#6a2a24")
            c.line(path, 17, "#e08a80")
            for k in range(3, len(path) - 2, 4):
                (u, v), (p, q) = path[k], path[k + 1]
                t = math.degrees(math.atan2(q - v, p - u))
                c.line(place([(0, -8), (0, 8)], u, v, t), 2, "#a84a42")
            c.line(path[-14:-8], 19, "#c86a60")
            _hen(c, d - 2, y + 4, 0.86)
            words = ("dead leaves", "earthworm", "hen")
        elif part == "grass":
            for k in range(11):
                u = -46 + 9.2 * k
                far = 78 + 18 * math.sin(2.1 * k)
                lean = (k - 5) * 5
                c.solid(smooth([(a + u - 5, y + 62), (a + u + lean * 0.4 - 4, y + 62 - far * 0.55), (a + u + lean, y + 62 - far), (a + u + lean * 0.4 + 6, y + 62 - far * 0.5), (a + u + 5, y + 62)], True), "#6ab84a", depth=3, width=2, edge=LEAF_EDGE)
            c.line([(a - 58, y + 63), (a + 58, y + 63)], 7, "#7a5232")
            c.solid(smooth([(b - 62, y - 8), (b - 40, y - 26), (b + 10, y - 20), (b + 66, y + 4), (b + 8, y + 16), (b - 46, y + 14)], True), "#7ac04a", depth=8, shadow=2, width=2.6, edge="#1c4a10")
            c.solid(smooth([(b - 30, y - 20), (b + 30, y - 22), (b + 72, y - 2), (b + 24, y - 2)], True), "#a8d86a", depth=4, width=2.2, edge="#1c4a10")
            c.line([(b + 4, y + 6), (b + 36, y - 48), (b + 58, y + 44)], 8, "#1c4a10")
            c.line([(b + 4, y + 6), (b + 36, y - 48), (b + 58, y + 44)], 4, "#7ac04a")
            for u in (-36, -14):
                c.line([(b + u, y + 12), (b + u - 10, y + 28), (b + u - 4, y + 44)], 4, "#1c4a10")
            c.line(smooth([(b - 54, y - 18), (b - 64, y - 44), (b - 56, y - 62)]), 3, "#1c4a10")
            c.solid(ellipse(b - 48, y - 10, 7, 9), "#3a2a14", depth=2, width=1.4, edge="#14100a")
            c.line(smooth([(d + 48, y + 24), (d + 74, y + 30), (d + 66, y + 52), (d + 30, y + 58)]), 6, "#4a3a34")
            c.solid(smooth([(d - 74, y + 22), (d - 52, y - 4), (d - 22, y - 22), (d + 26, y - 28), (d + 58, y + 4), (d + 50, y + 34), (d, y + 40), (d - 44, y + 36)], True), "#a89a90", depth=11, shadow=2, width=2.8, edge="#3a302a")
            c.solid(ellipse(d - 28, y - 22, 14, 15), "#d8b0a8", depth=4, width=2.4, edge="#3a302a")
            c.solid(ellipse(d - 50, y + 6, 4.6, 4.6), "#14181e", depth=1, width=1, edge="#14181e")
            for u in (-28, 26):
                c.line([(d + u, y + 36), (d + u - 10, y + 47)], 6, "#3a302a")
            for q in (14, 22, 30):
                c.line([(d - 62, y + 22), (d - 80, y + q)], 1.6, "#3a302a")
            words = ("living grass", "grasshopper", "rat")
        elif part == "water":
            for k in range(15):
                u, v = 58 * math.sqrt((k + 0.5) / 15) * math.cos(2.4 * k), 66 * math.sqrt((k + 0.5) / 15) * math.sin(2.4 * k)
                if k % 3:
                    c.solid(ellipse(a + u, y + v, 10, 10), "#6ac04a", depth=4, width=2, edge="#1c5a14")
                else:
                    c.solid(place(ellipse(0, 0, 17, 6), a + u, y + v, 40 * k), "#4aa86a", depth=3, width=2, edge="#0f4a24")
            for s in (-1, 1):
                c.line(smooth([(b - 22, y - 34), (b - 22 + s * 26, y - 58), (b - 22 + s * 48, y - 60)]), 4.4, "#7a5a2a")
            c.solid(smooth([(b - 30, y - 46), (b + 10, y - 40), (b + 44, y), (b + 34, y + 40), (b + 58, y + 68), (b + 14, y + 56), (b - 24, y + 36), (b - 34, y)], True), "#f0dca8", depth=9, shadow=2, width=2.8, edge="#7a5a2a")
            c.solid(ellipse(b - 24, y - 30, 8, 8), "#14181e", depth=2, width=1.4, edge="#14181e")
            c.line(smooth([(b - 6, y - 18), (b + 6, y + 4), (b, y + 34)]), 7, "#6aa83a")
            for u, v in ((20, -4), (26, 12), (18, 24)):
                c.solid(ellipse(b + u, y + v, 6, 6), "#d8a85a", depth=2, width=1.4, edge="#7a5a2a")
            c.solid(smooth([(d + 38, y), (d + 76, y - 30), (d + 66, y), (d + 76, y + 30)], True), "#6a9ac8", depth=5, width=2.6, edge="#1c3a5a")
            c.solid(smooth([(d - 72, y + 2), (d - 40, y - 26), (d + 6, y - 28), (d + 50, y - 4), (d + 6, y + 24), (d - 40, y + 24)], True), "#8abce0", depth=10, shadow=2, width=2.8, edge="#1c3a5a")
            c.solid(smooth([(d - 14, y - 26), (d + 8, y - 48), (d + 22, y - 22)], True), "#6a9ac8", depth=3, width=2.2, edge="#1c3a5a")
            c.solid(ellipse(d - 48, y - 5, 6, 6), "#ffffff", depth=1, width=2, edge="#14181e")
            c.shape(ellipse(d - 48, y - 5, 3, 3), "#14181e", depth=0)
            words = ("living algae", "water flea", "small fish")
        else:
            _hen(c, a - 2, y + 4, 0.86)
            for s in (-1, 1):
                for v, w in ((-28, -40), (-16, -14), (-2, 14)):
                    c.line([(b + s * 14, y + v), (b + s * 42, y + w), (b + s * 50, y + w + 13)], 5, "#4a2c14")
                c.line([(b + s * 7, y - 54), (b + s * 20, y - 70)], 4, "#4a2c14")
            c.solid(ellipse(b, y + 24, 29, 42), "#c89a6a", depth=9, shadow=2, width=2.8, edge="#4a2c14")
            for v in (0, 14, 28, 42):
                c.line([(b - 25, y + v + 4), (b + 25, y + v + 4)], 2, "#7a5230")
            c.solid(ellipse(b, y - 20, 19, 17), "#b8845a", depth=5, width=2.4, edge="#4a2c14")
            c.solid(ellipse(b, y - 46, 15, 13), "#b8845a", depth=4, width=2.4, edge="#4a2c14")
            for k in range(12):
                u, v = 56 * math.sqrt((k + 0.5) / 12) * math.cos(2.4 * k), 64 * math.sqrt((k + 0.5) / 12) * math.sin(2.4 * k)
                c.solid(place(rounded(-14, -6, 14, 6, 6), d + u, y + v, 50 * k), "#9a7ad0", depth=4, width=2, edge="#3a2070")
            words = ("hen", "louse", "germs")
        for x, word in zip(xs, words):
            c.text(x, py + 326, word, 22)
    _letters(c, corners)
    return c.save(spec.asset_id)
