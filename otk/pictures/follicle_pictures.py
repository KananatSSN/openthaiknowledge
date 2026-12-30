"""Monthly hormones, helped fertilization, ovaries, a placenta and a hen's egg with its embryo.

Drawn with the illustration kit from ``otk.sets._support.follicle_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.follicle_diagrams import OVARIES

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _sperm(c, x, y, turn, k=1.0):
    c.line(place(smooth([(-9 * k, 0), (-26 * k, -6 * k), (-42 * k, 5 * k), (-60 * k, -3 * k)]), x, y, turn), 2.8 * k, "#1c4a7a")
    c.solid(place(ellipse(0, 0, 12 * k, 7.5 * k), x, y, turn), "#6aa8e8", depth=3, width=2, edge="#1c4a7a")


def _egg(c, x, y, r, nuclei=1):
    c.solid(ellipse(x, y, r, r), "#e8f0f8", depth=r * 0.12, shadow=2, width=2.6, edge="#7a94ac")
    c.solid(ellipse(x, y, r * 0.8, r * 0.8), "#f8d8a0", depth=r * 0.26, width=2.4, edge="#8a5a20")
    for k in range(nuclei):
        a = x + (0 if nuclei == 1 else (k * 2 - 1) * r * 0.2)
        c.solid(ellipse(a, y, r * 0.19, r * 0.19), "#9a7ad0" if k == 0 else "#6aa8e8", depth=r * 0.08, width=1.8, edge="#3a2070" if k == 0 else "#1c4a7a")


# ---- Q63: hormones of the month -------------------------------------------------------------------------------
def make_four_hormones_of_the_month(spec) -> Path:
    c = Canvas(1200, 800)
    c.solid(rounded(30, 30, 1170, 770, 24), "#fbfcfe", depth=0, width=2.4, edge="#c4ccd8")
    x0, x1, low, top = 130, 1110, 640, 120

    def at(day, level):
        return x0 + (x1 - x0) * day / 28, low - (low - top) * level / 100
    for a, b, tone, word in ((0, 5, "#fbe4e4", "bleeding"), (5, 14, "#eef6e4", "follicle grows"), (14, 28, "#fdf6dc", "yellow body")):
        c.shape(rounded(at(a, 0)[0] + 2, top - 14, at(b, 0)[0] - 2, low, 1), tone, depth=0)
        c.text((at(a, 0)[0] + at(b, 0)[0]) / 2, low - 24, word, 22, "#6a7484")
    for k in range(5):
        p = at(7 * k, 0)
        c.line([p, (p[0], low + 10)], 3, INK)
        c.text(p[0], low + 32, str(7 * k), 24)
    c.arrow([(x0, low), (x0, top - 40)], 5, INK, 22)
    c.arrow([(x0, low), (x1 + 34, low)], 5, INK, 22)
    c.text(x0 + 60, top - 50, "level", 25)
    c.text((x0 + x1) / 2, low + 76, "day of the cycle", 25)
    curves = {
        "progesterone": ("#e08a20", [(0, 8), (6, 7), (12, 8), (14, 14), (16, 34), (19, 60), (21, 66), (23.5, 60), (26, 34), (28, 8)]),
        "oestrogen": ("#c83a8a", [(0, 12), (4, 15), (8, 28), (11, 49), (13, 60), (14.4, 40), (16, 28), (19, 40), (21.5, 46), (24.5, 36), (28, 12)]),
        "fsh": ("#2a9a6a", [(0, 22), (4, 26), (8, 20), (12, 17), (13.4, 30), (14, 38), (14.7, 28), (16, 17), (22, 13), (28, 21)]),
        "lh": ("#3a5ac8", [(0, 11), (6, 14), (11, 17), (12.8, 34), (13.6, 78), (14, 95), (14.4, 78), (15.3, 34), (17, 18), (22, 13), (28, 11)]),
    }
    for tone, points in curves.values():
        c.line(smooth([at(*p) for p in points]), 8.4, tone)
    tips = {"lh": ((14.15, 90), (18, 96)), "fsh": ((2, 25), (2.6, 46)), "oestrogen": ((11, 49), (7.4, 66)), "progesterone": ((21, 66), (24, 86))}
    for k, part in enumerate(spec.parts):
        a, b = tips[part]
        c.label(*(at(*a), at(*b)), str(k + 1))
    return c.save(spec.asset_id)


# ---- Q64: helped fertilization ------------------------------------------------------------------------------------
def make_where_sperm_meets_egg_with_help(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fdf6f4")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "icsi":
            c.solid(rounded(px, py, px + 576, py + 391, 24), "#e4f0f8", depth=0, width=2, edge="#c3ced9")
            x, y = px + 300, py + 200
            c.solid([(px + 10, y - 26), (x - 118, y - 26), (x - 118, y + 26), (px + 10, y + 26)], "#d4e4ee", depth=8, width=2.8, edge="#5a7a90")
            c.solid([(px + 10, y - 9), (x - 118, y - 9), (x - 118, y + 9), (px + 10, y + 9)], "#f4fafc", depth=3, width=2, edge="#8aa4b8")
            _egg(c, x, y, 126)
            c.solid([(px + 566, y - 19), (x + 150, y - 12), (x + 24, y - 2), (x + 20, y + 5), (x + 150, y + 12), (px + 566, y + 19)], "#d4e4ee", depth=6, shadow=2, width=2.6, edge="#5a7a90")
            _sperm(c, x + 92, y, 180, 0.72)
            c.text(px + 82, y + 62, "holder", 22)
            c.text(px + 506, y + 56, "needle", 22)
            continue
        x, y = px + 288, py + 196
        # the womb with its two tubes
        for s in (-1, 1):
            tube = smooth([(x + s * 62, y - 92), (x + s * 118, y - 128), (x + s * 186, y - 116), (x + s * 226, y - 66), (x + s * 214, y - 28)])
            c.line(tube, 37, "#8a3a4a")
            c.line(tube, 30, "#f0a0a8")
            c.line(tube, 11, "#fbe0e0")
            for t in (40, 74, 106, 140):
                q = place([(27, 0)], *tube[-1], t)[0]
                c.line([tube[-1], q], 11, "#8a3a4a")
                c.line([tube[-1], q], 6, "#f0a0a8")
            c.solid(ellipse(x + s * 178, y + 12, 38, 27), "#fbe4c0", depth=8, shadow=2, width=2.8, edge="#8a5a34")
        c.solid(smooth([(x, y - 116), (x + 78, y - 108), (x + 88, y - 50), (x + 50, y + 34), (x + 34, y + 96), (x + 32, y + 168), (x - 32, y + 168), (x - 34, y + 96), (x - 50, y + 34), (x - 88, y - 50), (x - 78, y - 108)], True), "#e88a94", depth=17, shadow=4, width=3.4, edge="#8a3a4a")
        c.solid(smooth([(x, y - 76), (x + 46, y - 78), (x + 44, y - 40), (x + 14, y + 40), (x + 9, y + 166), (x - 9, y + 166), (x - 14, y + 40), (x - 44, y - 40), (x - 46, y - 78)], True), "#fbe0e0", depth=6, width=2.4, edge="#a84a5a")
        if part == "ai":
            c.line([(x, py + 384), (x, y - 6)], 11, "#2a5a7a")
            c.line([(x, py + 384), (x, y - 6)], 6, "#a8d8f0")
            for a, b, t in ((-20, -44, -120), (18, -48, -64), (0, -58, -90)):
                _sperm(c, x + a, y + b, t, 0.62)
        else:
            c.line([(px + 562, y - 150), (x + 222, y - 58)], 11, "#2a5a7a")
            c.line([(px + 562, y - 150), (x + 222, y - 58)], 6, "#a8d8f0")
            if part == "gift":
                _egg(c, x + 172, y - 119, 17)
                _egg(c, x + 206, y - 96, 17)
                for a, b, t in ((128, -128, 10), (144, -108, -20), (150, -138, 30)):
                    _sperm(c, x + a, y + b, t, 0.5)
            else:
                _egg(c, x + 180, y - 117, 25, 2)
        word = {"ai": "sperm go in here", "gift": "eggs and sperm", "zift": "zygote"}[part]
        c.text(px + (134 if part == "ai" else 462), py + 350, word, 22)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q65: ovaries ------------------------------------------------------------------------------------------------------
def make_ovaries_of_big_and_small_litters(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8f5fa")
    for part, (px, py) in zip(spec.parts, corners):
        ripe, yellow = OVARIES[part]
        x, y = px + 300, py + 200
        c.solid(smooth([(x - 218, y - 6), (x - 168, y - 112), (x - 40, y - 154), (x + 104, y - 140), (x + 208, y - 62), (x + 214, y + 50), (x + 122, y + 134), (x - 20, y + 154), (x - 156, y + 112)], True), "#f4c8b4", depth=17, shadow=5, width=3.4, edge="#8a4a3a")
        c.solid(smooth([(x - 140, y + 4), (x - 60, y - 34), (x + 60, y - 30), (x + 136, y + 8), (x + 60, y + 44), (x - 60, y + 42)], True), "#e8a490", depth=8, width=2, edge="#c0786a")
        for k in range(4):
            c.line(smooth([(x - 100 + 54 * k, y + 14), (x - 84 + 54 * k, y - 8), (x - 60 + 54 * k, y + 14)]), 5, "#c0404a")
        spots = [(-126, -58), (-14, -98), (112, -74), (128, 62), (-78, 92)]
        used = spots[:max(ripe, yellow)] if max(ripe, yellow) > 1 else [spots[1]]
        for a, b in used:
            if ripe:
                c.solid(ellipse(x + a, y + b, 49, 46), "#d88ab0", depth=5, width=2.8, edge="#6a2a4a")
                c.solid(ellipse(x + a, y + b, 38, 35), "#e4f0fb", depth=7, width=2.2, edge="#a85a80")
                c.solid(ellipse(x + a - 14, y + b + 8, 17, 17), "#d88ab0", depth=3, width=1.8, edge="#6a2a4a")
                c.solid(ellipse(x + a - 14, y + b + 8, 11, 11), "#f8d048", depth=4, width=2, edge="#8a5a10")
            else:
                c.solid([(x + a + (46 + 4 * (k % 2)) * math.cos(math.radians(20 * k)), y + b + (43 + 4 * (k % 2)) * math.sin(math.radians(20 * k))) for k in range(18)], "#f0b820", depth=9, width=2.8, edge="#7a4a08")
                c.solid(ellipse(x + a, y + b, 15, 14), "#c86a4a", depth=4, width=2, edge="#7a3a14")
        for a, b in ((-168, 6), (-150, 44), (58, 104), (30, 116), (172, -10), (-22, 116), (50, -112), (-78, -108), (186, 20)):
            if all(math.hypot(a - u, b - v) > 64 for u, v in used):
                c.solid(ellipse(x + a, y + b, 11, 11), "#d88ab0", depth=3, width=1.8, edge="#6a2a4a")
                c.solid(ellipse(x + a, y + b, 5, 5), "#f8d048", depth=1, width=1.2, edge="#8a5a10")
    c.solid(ellipse(250, 857, 16, 16), "#e4f0fb", depth=4, width=4, edge="#a85a80")
    c.text(362, 857, "ripe follicle", 25)
    c.solid(ellipse(530, 857, 9, 9), "#f8d048", depth=3, width=2, edge="#8a5a10")
    c.text(576, 857, "egg", 25)
    c.solid(ellipse(700, 857, 16, 16), "#f0b820", depth=5, width=2.4, edge="#7a4a08")
    c.text(908, 857, "yellow body after release", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q68: across the placenta ---------------------------------------------------------------------------------------------
def make_across_the_placenta(spec) -> Path:
    c = Canvas(1200, 960)
    c.solid(rounded(30, 30, 1170, 930, 24), "#fdf5f3", depth=0, width=2.4, edge="#dcc4bc")
    x, y = 560, 500
    c.solid(ellipse(x, y, 420, 392), "#d87a7a", depth=22, shadow=6, width=4, edge="#6a2424")
    c.solid(ellipse(x, y, 366, 338), "#f4c0b8", depth=8, width=2.6, edge="#a85a54")
    # mother's blood pool at the top
    pool = [(x + 352 * math.cos(math.radians(t)), y + 324 * math.sin(math.radians(t))) for t in range(208, 333, 4)] + [(x + 236 * math.cos(math.radians(t)), y + 214 * math.sin(math.radians(t))) for t in range(332, 207, -4)]
    c.solid(pool, "#c02c3a", depth=10, width=3, edge="#5a0f18")
    # chorion: base and fingers
    base = [(x + 252 * math.cos(math.radians(t)), y + 230 * math.sin(math.radians(t))) for t in range(208, 333, 4)] + [(x + 220 * math.cos(math.radians(t)), y + 198 * math.sin(math.radians(t))) for t in range(332, 207, -4)]
    for k in range(9):
        t = 215 + 13.8 * k
        r = math.radians(t)
        foot, tip = (x + 238 * math.cos(r), y + 216 * math.sin(r)), (x + 322 * math.cos(r), y + 296 * math.sin(r))
        for s in (-1, 1):
            mid = ((foot[0] + tip[0]) / 2, (foot[1] + tip[1]) / 2)
            twig = place([(26, 0)], *mid, t + s * 58)[0]
            c.line([mid, twig], 20, "#6a4a80")
            c.line([mid, twig], 14, "#e0c4ec")
        c.line([foot, tip], 27, "#6a4a80")
        c.line([foot, tip], 20, "#e0c4ec")
        c.line(smooth([foot, (tip[0] - 4, tip[1]), (tip[0] + 4, tip[1]), foot]), 3.6, "#3a6ac8")
    c.solid(base, "#e0c4ec", depth=6, width=3, edge="#6a4a80")
    # amniotic bag with the pup
    c.solid(ellipse(x, y + 84, 262, 226), "#cfe8f6", depth=16, width=4, edge="#3a7a9a")
    cord = smooth([(x + 30, y - 196), (x + 74, y - 128), (x + 20, y - 72), (x + 66, y - 8), (x + 36, y + 66)])
    c.line(cord, 31, "#7a5a6a")
    c.line(cord, 24, "#f0dce4")
    for off, tone in ((-5, "#c8303c"), (6, "#3a6ac8")):
        c.line([(a + off, b) for a, b in cord], 5, tone)
    px, py = x - 6, y + 122
    c.line(smooth([(px + 116, py + 34), (px + 154, py + 60), (px + 140, py + 98), (px + 104, py + 100)]), 13, "#6a4420")
    c.solid(smooth([(px - 62, py - 52), (px + 10, py - 70), (px + 92, py - 52), (px + 132, py + 8), (px + 112, py + 72), (px + 42, py + 88), (px - 20, py + 66), (px - 56, py + 14)], True), "#d8a468", depth=19, shadow=3, width=3.2, edge="#6a4420")
    for a, b, d, e in ((-14, 56, -44, 98), (18, 72, -4, 116), (70, 76, 40, 118), (96, 66, 74, 110)):
        c.line([(px + a, py + b), (px + d, py + e)], 22, "#6a4420")
        c.line([(px + a, py + b), (px + d, py + e)], 16, "#d8a468")
    c.solid(smooth([(px - 162, py + 42), (px - 146, py + 14), (px - 114, py), (px - 100, py - 42), (px - 58, py - 60), (px - 22, py - 36), (px - 18, py + 12), (px - 52, py + 44), (px - 102, py + 58), (px - 146, py + 62)], True), "#e0b078", depth=14, shadow=2, width=3.2, edge="#6a4420")
    c.solid(smooth([(px - 56, py - 50), (px - 22, py - 46), (px - 8, py + 4), (px - 28, py + 34), (px - 46, py - 2)], True), "#a8743c", depth=6, width=2.8, edge="#6a4420")
    c.solid(ellipse(px - 156, py + 36, 9, 8), "#2a1c14", depth=3, width=1.4, edge="#14100a")
    c.line(smooth([(px - 100, py + 2), (px - 90, py + 9), (px - 78, py + 3)]), 3.6, "#2a1c14")
    # the way of the waste
    for a, b in ((x + 40, y - 100), (x + 38, y - 164), (x + 30, y - 222), (x + 26, y - 268), (x + 62, y - 304), (x + 128, y - 300)):
        c.solid([(a - 10, b - 10), (a + 10, b - 10), (a + 10, b + 10), (a - 10, b + 10)], "#f8d840", depth=4, shadow=1, width=2.4, edge="#6a5208")
    c.arrow(smooth([(x + 176, y - 280), (x + 246, y - 240), (x + 300, y - 176)]), 9, "#f8d840", 28)
    c.solid([(1006, 836), (1028, 836), (1028, 858), (1006, 858)], "#f8d840", depth=4, width=2.4, edge="#6a5208")
    c.text(1088, 847, "urea", 26)
    r = math.radians(311.6)
    tips = {"villi": ((x + 300 * math.cos(r), y + 276 * math.sin(r)), (1040, 150)), "cord": ((x + 60, y - 14), (x + 330, y - 20)), "pool": ((x - 250, y - 222), (120, 130)), "bag": ((x - 180, y + 40), (90, 640))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q69: a hen's egg with its embryo ---------------------------------------------------------------------------------------
def make_inside_a_hen_egg_with_embryo(spec) -> Path:
    c = Canvas(1200, 900)
    c.solid(rounded(30, 30, 1170, 870, 24), "#f6f8f2", depth=0, width=2.4, edge="#ccd4c0")
    x, y = 590, 450

    def egg(grow):
        """An egg outline, blunt end to the right."""
        return smooth([(x - 430 - grow, y), (x - 350 - grow, y - 190 - grow * 0.8), (x - 120, y - 318 - grow), (x + 140, y - 322 - grow), (x + 330 + grow, y - 214 - grow * 0.8), (x + 400 + grow, y), (x + 330 + grow, y + 214 + grow * 0.8), (x + 140, y + 322 + grow), (x - 120, y + 318 + grow), (x - 350 - grow, y + 190 + grow * 0.8)], True)
    c.solid(egg(28), "#e8c8a0", depth=14, shadow=7, width=4, edge="#7a5a34")
    c.solid(egg(10), "#fbfdf8", depth=5, width=2.4, edge="#b89a74")
    c.solid(smooth([(x + 356, y - 190), (x + 402, y), (x + 356, y + 190), (x + 330, y)], True), "#ffffff", depth=5, width=2.6, edge="#a8b4bc")
    c.text(x + 366, y, "air", 23)
    inner = [(x - 20 + (a - x) * 0.86, y + (b - y) * 0.93) for a, b in egg(0)]
    c.solid(inner, "#f4e8f8", depth=7, width=7, edge="#8a4ab0")
    # allantois: a balloon from the hind end, spread under the chorion
    c.solid(smooth([(x + 76, y - 30), (x + 130, y - 70), (x + 112, y - 180), (x + 176, y - 250), (x + 262, y - 190), (x + 300, y - 40), (x + 286, y + 110), (x + 214, y + 190), (x + 160, y + 120), (x + 168, y + 10), (x + 110, y + 2)], True), "#bfe4c0", depth=13, shadow=2, width=4, edge="#2a7a3a")
    for k, (a, b) in enumerate(((214, -170), (246, -110), (212, -60), (254, -20), (220, 40), (252, 92), (208, 124))):
        c.solid(place([(-8, -8), (8, -8), (8, 8), (-8, 8)], x + a, y + b, 24 * k), "#f8d840", depth=3, width=2, edge="#6a5208")
    # yolk
    c.line(smooth([(x - 50, y + 30), (x - 60, y + 70), (x - 70, y + 110)]), 30, "#a86a08")
    c.line(smooth([(x - 50, y + 30), (x - 60, y + 70), (x - 70, y + 118)]), 22, "#f8b830")
    c.solid(ellipse(x - 80, y + 184, 190, 94), "#f8b830", depth=22, shadow=3, width=4, edge="#a86a08")
    for k in range(5):
        c.line(smooth([(x - 74, y + 100), (x - 170 + 46 * k, y + 142), (x - 214 + 66 * k, y + 196)]), 3.4, "#d8482a")
    # amnion with a chick embryo
    c.solid(ellipse(x - 92, y - 92, 214, 146), "#cfe8f6", depth=14, shadow=2, width=4.4, edge="#2a72a0")
    a, b = x - 92, y - 84
    c.solid(smooth([(a - 146, b - 6), (a - 128, b - 66), (a - 72, b - 88), (a - 22, b - 54), (a + 60, b - 62), (a + 126, b - 14), (a + 150, b + 34), (a + 92, b + 36), (a + 40, b + 54), (a - 20, b + 34), (a - 50, b + 8), (a - 100, b + 26)], True), "#f4c0a4", depth=16, shadow=2, width=3.4, edge="#8a4228")
    c.solid([(a - 142, b - 8), (a - 176, b + 10), (a - 126, b + 18)], "#f0b030", depth=4, width=2.6, edge="#7a4a08")
    c.solid(ellipse(a - 94, b - 32, 23, 23), "#ffffff", depth=5, width=3, edge="#1c2430")
    c.shape(ellipse(a - 96, b - 32, 14, 14), "#1c2430", depth=0)
    c.solid(smooth([(a + 10, b - 24), (a + 66, b - 28), (a + 96, b + 4), (a + 44, b + 14)], True), "#e8a080", depth=6, width=2.6, edge="#8a4228")
    c.line([(a + 58, b + 44), (a + 74, b + 72), (a + 56, b + 84)], 8, "#8a4228")
    c.solid(place([(-9, -9), (9, -9), (9, 9), (-9, 9)], 972, 822, 0), "#f8d840", depth=4, width=2.4, edge="#6a5208")
    c.text(1050, 822, "waste", 25)
    tips = {"amnion": ((x - 224, y - 204), (180, 100)), "chorion": ((x + 120, y - 296), (900, 80)), "yolk_sac": ((x - 190, y + 196), (120, 790)), "allantois": ((x + 268, y + 30), (1112, 650))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)
