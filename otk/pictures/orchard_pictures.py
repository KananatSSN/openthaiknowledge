"""Where ovaries sit, how plants share flowers, a mango cut open and food for four embryos.

Drawn with the illustration kit from ``otk.sets._support.orchard_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.orchard_diagrams import SHARES, STORES

from .illustration import Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


GREEN, LEAF_EDGE = "#7ab85a", "#2a5a1f"


def _stamen(c, x0, y0, x1, y1):
    c.line(smooth([(x0, y0), ((x0 + x1) / 2 + (x1 - x0) * 0.16, (y0 + y1) / 2), (x1, y1)]), 4, "#b89a3a")
    c.solid(ellipse(x1, y1 - 5, 8, 12), "#f0c02a", depth=4, shadow=1, width=2.2, edge="#7a5208")


def _pistil(c, x, y, k=1.0, tone="#8ac86a", long=90):
    """An ovary standing on (x, y) with its stalk and sticky top."""
    c.line([(x, y - 44 * k), (x, y - (44 + long) * k)], 7 * k, "#3f6a2a")
    c.solid(ellipse(x, y - (48 + long) * k, 12 * k, 7 * k), "#d9d05a", depth=3, width=2.2, edge="#5a5a14")
    c.solid(smooth([(x - 21 * k, y), (x - 29 * k, y - 26 * k), (x - 11 * k, y - 54 * k), (x + 11 * k, y - 54 * k), (x + 29 * k, y - 26 * k), (x + 21 * k, y)], True), tone, depth=9 * k, shadow=1, width=2.8, edge=LEAF_EDGE)
    for s in (-1, 1):
        c.solid(ellipse(x + 8 * s * k, y - 23 * k, 6 * k, 8 * k), "#fbf4d0", depth=2, width=1.6, edge="#6a5a1a")


# ---- Q22: where the ovary sits ------------------------------------------------------------------
def make_ovary_above_or_below(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7faf5")
    pink, rim = "#f0a0b8", "#8a3454"
    for part, (px, py) in zip(spec.parts, corners):
        x = px + 318
        low = {"below": 356, "above": 356, "cup": 366, "lotus": 366}[part]
        join = 270 if part == "lotus" else 300
        c.line([(x, py + low), (x, py + join)], 17, LEAF_EDGE)
        c.line([(x, py + low), (x, py + join)], 11, GREEN)
        base = {"below": 190, "above": 286, "cup": 186, "lotus": 262}[part]

        def petals(y, reach, lift):
            for s in (-1, 1):
                c.solid(smooth([(x + 26 * s, y), (x + reach * 0.62 * s, y - lift * 0.26), (x + reach * s, y - lift), (x + reach * 0.75 * s, y - lift * 0.86), (x + 34 * s, y - 24)], True), pink, depth=12, shadow=3, width=3, edge=rim)
                c.solid(smooth([(x + 22 * s, y + 8), (x + reach * 0.5 * s, y + 6), (x + reach * 0.74 * s, y - 25), (x + reach * 0.44 * s, y - 10)], True), GREEN, depth=6, shadow=1, width=2.6, edge=LEAF_EDGE)
        if part == "below":
            petals(py + base, 206, 128)
            for dx in (-88, -54, 54, 88):
                _stamen(c, x + dx * 0.28, py + base - 8, x + dx, py + 76)
            c.line([(x, py + 200), (x, py + 66)], 7, "#3f6a2a")
            c.solid(ellipse(x, py + 62, 13, 8), "#d9d05a", depth=3, width=2.2, edge="#5a5a14")
            c.solid(smooth([(x - 44, py + 186), (x - 60, py + 238), (x - 40, py + 300), (x, py + 316), (x + 40, py + 300), (x + 60, py + 238), (x + 44, py + 186)], True), GREEN, depth=17, shadow=3, width=3.2, edge=LEAF_EDGE)
            c.solid(ellipse(x, py + 250, 40, 45), "#d8eebc", depth=7, width=2.4, edge=LEAF_EDGE)
            for a, b in ((-17, -20), (17, -20), (-20, 5), (20, 5), (-13, 28), (13, 28)):
                c.solid(ellipse(x + a, py + 250 + b, 8, 10), "#fbf4d0", depth=3, width=1.8, edge="#6a5a1a")
        elif part == "above":
            petals(py + base, 206, 128)
            c.solid(smooth([(x - 36, py + 270), (x, py + 262), (x + 36, py + 270), (x + 17, py + 312), (x - 17, py + 312)], True), GREEN, depth=8, width=3, edge=LEAF_EDGE)
            for dx in (-92, -60, 60, 92):
                _stamen(c, x + dx * 0.34, py + 268, x + dx, py + 152)
            _pistil(c, x, py + 270, 1.34, "#8ac86a", 82)
        elif part == "cup":
            petals(py + base, 218, 100)
            c.solid(smooth([(x - 97, py + 176), (x - 104, py + 236), (x - 60, py + 306), (x, py + 322), (x + 60, py + 306), (x + 104, py + 236), (x + 97, py + 176)]) + smooth([(x + 72, py + 180), (x + 78, py + 236), (x + 42, py + 286), (x, py + 298), (x - 42, py + 286), (x - 78, py + 236), (x - 72, py + 180)]), GREEN, depth=11, shadow=3, width=3, edge=LEAF_EDGE)
            for dx in (-124, -96, 96, 124):
                _stamen(c, x + (84 if dx > 0 else -84), py + 176, x + dx, py + 92)
            for dx in (-44, -22, 0, 22, 44):
                _pistil(c, x + dx, py + 296 - abs(dx) * 0.3, 0.5, "#8ac86a", 170 + abs(dx) * 0.4)
        else:
            petals(py + base, 224, 150)
            for dx in (-128, -100, 100, 128):
                _stamen(c, x + dx * 0.3, py + 258, x + dx, py + 152)
            c.solid(smooth([(x - 82, py + 150), (x - 70, py + 200), (x - 26, py + 276), (x + 26, py + 276), (x + 70, py + 200), (x + 82, py + 150)]) + [(x + 82, py + 146), (x - 82, py + 146)], "#d8d86a", depth=16, shadow=3, width=3.2, edge="#5a5a14")
            for k in range(9):
                dx = -64 + 16 * k
                c.solid(ellipse(x + dx, py + 172 + (k % 2) * 23, 8, 12), GREEN, depth=4, width=2.2, edge=LEAF_EDGE)
                c.line([(x + dx, py + 160 + (k % 2) * 23), (x + dx, py + 142)], 3.4, "#3f6a2a")
                c.solid(ellipse(x + dx, py + 139, 5, 4), "#f0e06a", depth=1, width=1.6, edge="#5a5a14")
    c.solid(smooth([(172, 870), (164, 857), (170, 843), (182, 843), (188, 857), (180, 870)], True), "#8ac86a", depth=4, width=2.2, edge=LEAF_EDGE)
    c.text(244, 857, "ovary", 25)
    c.line([(360, 873), (366, 852)], 3.4, "#b89a3a")
    c.solid(ellipse(367, 846, 6, 9), "#f0c02a", depth=3, width=2, edge="#7a5208")
    c.text(442, 857, "stamen", 25)
    c.solid(ellipse(580, 857, 21, 11), pink, depth=4, width=2.2, edge=rim)
    c.text(652, 857, "petal", 25)
    c.solid(ellipse(772, 857, 8, 10), "#fbf4d0", depth=2, width=1.8, edge="#6a5a1a")
    c.text(836, 857, "ovule", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q23: how two plants of one kind share their flowers ------------------------------------------------
def make_who_has_which_flowers(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f5f9fb")

    def bloom(x, y, kind, k=1.0):
        for j in range(5):
            c.solid(place(ellipse(24, 0, 20, 14), x, y, 72 * j - 90, k), "#fbeef4", depth=6 * k, shadow=1, width=2, edge="#9a6a80")
        if kind != "f":
            for j in range(5):
                a = math.radians(72 * j - 54)
                r = 19 if kind == "b" else 14
                c.line([(x, y), (x + r * k * math.cos(a), y + r * k * math.sin(a))], 2.6, "#a87a1a")
                c.solid(ellipse(x + r * k * math.cos(a), y + r * k * math.sin(a), 6 * k, 6 * k), "#f0b81a", depth=2, width=1.6, edge="#7a4a08")
        if kind != "m":
            r = 14 if kind == "f" else 10
            c.solid(ellipse(x, y, r * k, r * k), "#4a9a3a", depth=4, width=2, edge="#1a4a14")
            c.solid(ellipse(x, y, 4 * k, 4 * k), "#d8f0b0", depth=1, width=1.2, edge="#1a4a14")
    for part, (px, py) in zip(spec.parts, corners):
        c.solid(rounded(px + 82, py + 336, px + 556, py + 366, 12), "#c8a878", depth=7, width=2.4, edge="#6a4a20")
        for x, flowers in zip((px + 196, px + 442), SHARES[part]):
            c.solid([(x - 14, py + 344), (x - 9, py + 210), (x + 9, py + 210), (x + 14, py + 344)], "#a8784a", depth=6, shadow=2, width=2.8, edge="#4a2a10")
            c.solid(smooth([(x - 96, py + 214), (x - 107, py + 140), (x - 66, py + 66), (x, py + 40), (x + 66, py + 66), (x + 107, py + 140), (x + 96, py + 214), (x + 40, py + 250), (x - 40, py + 250)], True), "#8ac46a", depth=22, shadow=4, width=3.2, edge="#2f5f1f")
            for k in range(13):
                a, b = -76 + 152 * (k * 0.618 % 1), 78 + 146 * (k * 0.7549 % 1)
                c.solid(place(smooth([(-14, 0), (0, -7), (14, 0), (0, 7)], True), x + a * 0.96, py + b, 47 * k), "#6aa84e", depth=2, width=1.4, edge="#3f7a2a")
            for (a, b), kind in zip(((0, 96), (-49, 186), (49, 186)), flowers):
                bloom(x + a, py + b, kind)
    c.solid(ellipse(216, 857, 10, 10), "#f0b81a", depth=3, width=2, edge="#7a4a08")
    c.text(350, 857, "stamen (male)", 25)
    c.solid(ellipse(600, 857, 13, 13), "#4a9a3a", depth=4, width=2, edge="#1a4a14")
    c.solid(ellipse(600, 857, 4, 4), "#d8f0b0", depth=1, width=1.2, edge="#1a4a14")
    c.text(744, 857, "pistil (female)", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q24: a mango cut open ------------------------------------------------------------------------------------
def make_mango_cut_open(spec) -> Path:
    c = Canvas(1200, 800)
    out = smooth([(330, 260), (420, 150), (590, 110), (760, 150), (880, 260), (930, 410), (880, 560), (750, 660), (580, 690), (420, 640), (320, 520), (290, 390)], True)
    cx, cy = 606, 402

    def inner(k):
        return [(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in out]
    c.line(smooth([(420, 160), (380, 110), (330, 80)]), 19, "#5a3a1a")
    c.line(smooth([(420, 160), (380, 110), (330, 80)]), 13, "#a8784a")
    c.solid(out, "#5a9a3a", depth=22, shadow=9, width=4.6, edge="#1f4a14")
    c.solid(inner(0.952), "#f8c23a", depth=18, width=2.6, edge="#b87a10")
    for k in range(64):
        a = math.tau * k / 64
        r = 1 + 0.10 * (k % 3)
        x0, y0 = cx + 196 * r * math.cos(a), cy + 150 * r * math.sin(a)
        x1, y1 = cx + 250 * r * math.cos(a + 0.02), cy + 206 * r * math.sin(a + 0.02)
        c.line([(x0, y0), (x1, y1)], 1.8, "#e8a01e")
    c.solid(smooth([(424, 400), (450, 306), (560, 264), (690, 280), (780, 352), (790, 440), (716, 516), (580, 536), (462, 494)], True), "#c89a5a", depth=17, shadow=4, width=4, edge="#5a3410")
    for k in range(40):
        a = math.tau * k / 40
        c.line([(cx + 172 * math.cos(a), cy + 124 * math.sin(a)), (cx + 188 * math.cos(a + 0.06), cy + 137 * math.sin(a + 0.06))], 3, "#8a5a24")
    c.solid(smooth([(462, 400), (482, 332), (570, 298), (680, 312), (748, 366), (752, 430), (694, 486), (580, 502), (492, 470)], True), "#8a4a1f", depth=5, width=3, edge="#3f1c08")
    c.solid(smooth([(480, 400), (498, 344), (576, 314), (674, 328), (732, 374), (735, 424), (684, 472), (582, 486), (506, 458)], True), "#f6ecd0", depth=11, width=2.6, edge="#7a6a3a")
    c.line(smooth([(500, 404), (590, 390), (664, 406), (716, 394)]), 3, "#a89a6a")
    c.solid(smooth([(500, 388), (516, 372), (540, 384), (530, 406), (508, 408)], True), "#b8d88a", depth=5, width=2.4, edge="#3f5a1f")
    tips = {"skin": ((892, 316), (1080, 180)), "flesh": ((360, 470), (150, 560)), "stone": ((774, 470), (1080, 620)), "coat": ((474, 372), (170, 250))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q25: food for four embryos --------------------------------------------------------------------------------------
def make_stores_for_the_embryo(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fafaf4")
    store, edge = "#f4e0a0", "#8a6a1f"
    young, young_edge = "#6ab84a", "#1f4a14"
    for part, (px, py) in zip(spec.parts, corners):
        x, y = px + 246, py + 206
        if part == "pine":
            c.solid(smooth([(x - 20, y + 44), (x + 60, y + 30), (x + 162, y + 60), (x + 134, y + 116), (x + 30, y + 118)], True), "#e8d4b4", depth=5, shadow=3, width=2.6, edge="#7a5a30")
            c.solid(smooth([(x, y - 164), (x + 72, y - 100), (x + 88, y + 10), (x + 52, y + 116), (x, y + 150), (x - 52, y + 116), (x - 88, y + 10), (x - 72, y - 100)], True), "#a8743a", depth=13, shadow=4, width=3.6, edge="#4a2a0c")
            c.solid(smooth([(x, y - 136), (x + 54, y - 84), (x + 68, y + 10), (x + 40, y + 98), (x, y + 126), (x - 40, y + 98), (x - 68, y + 10), (x - 54, y - 84)], True), store, depth=11, width=2.4, edge=edge)
            c.line([(x, y - 96), (x, y + 46)], 17, young_edge)
            c.line([(x, y - 96), (x, y + 46)], 11, young)
            for a in (-26, -13, 0, 13, 26):
                c.line([(x, y + 40), (x + a, y + 100)], 9, young_edge)
                c.line([(x, y + 40), (x + a, y + 100)], 5, young)
        elif part == "grain":
            c.solid(smooth([(x, y - 164), (x + 88, y - 134), (x + 114, y - 30), (x + 70, y + 96), (x, y + 158), (x - 70, y + 96), (x - 114, y - 30), (x - 88, y - 134)], True), "#d89a3a", depth=13, shadow=4, width=3.6, edge="#6a3f08")
            c.solid(smooth([(x, y - 146), (x + 74, y - 118), (x + 97, y - 30), (x + 58, y + 84), (x, y + 138), (x - 58, y + 84), (x - 97, y - 30), (x - 74, y - 118)], True), store, depth=11, width=2.4, edge=edge)
            c.solid(smooth([(x - 26, y - 20), (x + 22, y - 6), (x + 36, y + 56), (x + 6, y + 122), (x - 34, y + 80), (x - 44, y + 20)], True), "#d8ecb8", depth=7, width=2.4, edge=young_edge)
            c.solid(smooth([(x - 10, y + 8), (x + 9, y + 26), (x + 5, y + 72), (x - 4, y + 100), (x - 17, y + 72), (x - 21, y + 30)], True), young, depth=6, width=2.4, edge=young_edge)
        elif part == "bean":
            body = [(-150, 10), (-126, -84), (-36, -130), (60, -116), (134, -46), (138, 50), (84, 110), (20, 92), (-20, 60), (-62, 92), (-120, 82)]
            c.solid(place(smooth(body, True), x, y), "#c8604a", depth=13, shadow=4, width=3.6, edge="#5a1a10")
            c.solid(place(smooth([(a * 0.9, b * 0.89) for a, b in body], True), x, y), "#d8ecb0", depth=12, width=2.4, edge=young_edge)
            c.solid(smooth([(x - 46, y + 48), (x - 24, y + 14), (x + 12, y + 14), (x + 32, y + 48), (x + 20, y + 76), (x + 4, y + 50), (x - 18, y + 46)], True), young, depth=6, shadow=1, width=2.6, edge=young_edge)
            for s in (-1, 1):
                c.solid(place(smooth([(0, 0), (15, -26), (0, -56), (-15, -26)], True), x - 22, y + 20, -30 + 28 * s), young, depth=5, width=2.4, edge=young_edge)
        else:
            c.solid(smooth([(x, y - 96), (x + 62, y - 148), (x + 142, y - 90), (x + 126, y + 18), (x + 46, y + 116), (x, y + 138), (x - 46, y + 116), (x - 126, y + 18), (x - 142, y - 90), (x - 62, y - 148)], True), "#a8d47a", depth=17, shadow=4, width=3.4, edge=young_edge)
            for k in range(26):
                a, b = -96 + 192 * (k * 0.618 % 1), -76 + 140 * (k * 0.7549 % 1)
                c.solid(ellipse(x + a, y + b * 0.8, 7, 7), "#8abc5a", depth=1, width=1.2, edge="#4a7a2f")
            for k in range(-3, 4):
                c.line(smooth([(x + 13 * k, y + 112), (x + 17 * k, y + 140), (x + 14 * k, y + 166)]), 3, "#8a6a3a")
            c.solid(ellipse(x, y - 34, 41, 46), "#e8f6cc", depth=7, width=2.6, edge=young_edge)
            c.solid(smooth([(x, y - 66), (x + 24, y - 34), (x, y - 2), (x - 24, y - 34)], True), young, depth=6, width=2.4, edge=young_edge)
        # chromosome sets in the store
        n = STORES[part][1]
        c.solid(rounded(px + 436, py + 116, px + 556, py + 296, 14), "#ffffff", depth=4, shadow=2, width=2.4, edge=edge)
        tones = ("#c8424a", "#3f7fd0", "#3f9a4a")
        for j in range(n):
            gx = px + 496 + 33 * (j - (n - 1) / 2)
            for gy, long in ((py + 168, 29), (py + 242, 18)):
                c.line([(gx, gy - long), (gx, gy + long)], 14, _dark(tones[j]))
                c.line([(gx, gy - long), (gx, gy + long)], 8.4, tones[j])
        c.text(px + 496, py + 326, "n" if n == 1 else f"{n}n", 29)
    c.solid(ellipse(100, 857, 15, 15), young, depth=5, width=2.4, edge=young_edge)
    c.text(180, 857, "embryo", 25)
    c.solid(rounded(320, 843, 364, 871, 5), "#ffffff", depth=2, width=2.4, edge=edge)
    for j in (0, 1):
        c.line([(334 + 15 * j, 848), (334 + 15 * j, 866)], 6, ("#c8424a", "#3f7fd0")[j])
    c.text(712, 857, "chromosome sets in one cell of the food store", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
