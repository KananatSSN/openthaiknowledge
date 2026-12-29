"""Germ layers, nitrogen in the soil, climates of biomes, bird parents and Mendel's crosses.

Drawn with the illustration kit from ``otk.sets._support.seedbed_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .meadow_pictures import _bird
from .process_pictures import _letters, _panels

GREEN, GREEN_EDGE = "#8cc26e", "#2f6a2a"


# ---- Q71: where tissues come from -------------------------------------------
def make_germ_origins(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#faf8fb")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 200
        if part == "lens":                                 # eye cut through, the lens coloured
            c.solid(ellipse(cx + 22, cy, 168, 160), "#f4f1ee", depth=18, shadow=4, width=3.2, edge="#7a6a64")
            c.solid(ellipse(cx + 26, cy, 146, 138), "#eef5fa", depth=0, width=6, edge="#d9857a")
            c.solid(smooth([(cx - 118, cy - 76), (cx - 172, cy - 46), (cx - 190, cy), (cx - 172, cy + 46), (cx - 118, cy + 76)], False), "#e3f1f8", depth=0, width=4, edge="#6a94ad")
            for s in (-1, 1):
                c.line([(cx - 110, cy + s * 88), (cx - 92, cy + s * 34)], 14, "#7a5a3a")
            c.solid(ellipse(cx - 74, cy, 36, 64), "#f2c84a", depth=16, width=3.6, edge="#8a6414")
            c.solid([(cx + 182, cy - 20), (cx + 250, cy + 2), (cx + 250, cy + 42), (cx + 182, cy + 22)], "#f0d9a0", depth=8, width=2.8, edge="#8a6a34")
        elif part == "glia":                               # one cell wrapping three axons
            for k, y in enumerate((cy - 122, cy + 14, cy + 134)):
                c.solid(rounded(px + 82, y - 11, px + 560, y + 11, 10), "#f6e3a8", depth=5, width=2.4, edge="#8a6a24")
                for x in (px + 150, px + 330, px + 480):
                    if not (k == 1 and x == px + 330):
                        c.solid(rounded(x - 56, y - 25, x + 56, y + 25, 21), "#b9a2dc", depth=10, width=2.6, edge="#4a2f7a")
            for pts in ([(cx + 20, cy - 48), (cx + 6, cy - 80), (cx + 18, cy - 100)], [(cx + 20, cy - 48), (cx - 50, cy - 60), (cx - 120, cy - 96)], [(cx + 60, cy - 50), (cx + 120, cy - 54), (cx + 164, cy - 12)], [(cx - 20, cy - 40), (cx - 90, cy - 40), (cx - 150, cy - 12)], [(cx + 30, cy - 44), (cx + 60, cy + 50), (cx + 30, cy + 112)]):
                c.line(smooth(pts), 13, "#4a2f7a")
                c.line(smooth(pts), 8, "#b9a2dc")
            c.solid(blob(cx + 20, cy - 46, 50, 38, 0.1, 4, 9), "#b9a2dc", depth=15, shadow=2, width=3, edge="#4a2f7a")
            c.solid(ellipse(cx + 20, cy - 46, 20, 17), "#5a3f9a", depth=5, width=1.8)
        elif part == "mast_cell":                          # grains of histamine leaving the cell
            c.solid(blob(cx, cy, 142, 128, 0.05, 3, 13), "#f5cfd6", depth=26, shadow=4, width=3.4, edge="#8a3a5a")
            c.solid(ellipse(cx, cy, 48, 43), "#8a6fc0", depth=14, width=2.8, edge="#4a2f7a")
            for k in range(26):
                a, r = k * 2.4, 66 + 58 * ((k * 0.7549) % 1)
                c.solid(ellipse(cx + r * math.cos(a), cy + r * 0.88 * math.sin(a), 11, 11), "#c0407a", depth=4, width=1.6, edge="#5a1438")
            for k in range(12):
                a = k * math.pi / 6 + 0.2
                r = 166 + 18 * (k % 2)
                x, y = cx + r * 1.14 * math.cos(a), cy + r * 0.92 * math.sin(a)
                c.solid(ellipse(x, y, 8, 8), "#c0407a", depth=3, width=1.4, edge="#5a1438")
        else:                                              # grape-like sacs at the end of an airway
            tube = smooth([(cx - 190, cy - 150), (cx - 120, cy - 104), (cx - 60, cy - 56)])
            for x, y, r in ((-34, -112, 54), (52, -124, 56), (128, -78, 56), (158, 6, 58), (112, 90, 60), (18, 122, 58), (-64, 74, 58), (-94, -8, 52), (32, -14, 74)):
                c.solid(ellipse(cx + x, cy + y, r, r), "#f5a89c", depth=16, shadow=2, width=3, edge="#8a4a4a")
                c.solid(ellipse(cx + x, cy + y, r - 12, r - 12), "#fdeae4", depth=0, width=1.8, edge="#b9685f")
            c.line(tube, 47, "#8a4a4a")
            c.line(tube, 38, "#f5c4b8")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q76: nitrogen under a bean ---------------------------------------------
def make_nodule_and_soil(spec) -> Path:
    c = Canvas(1240, 880)
    c.solid(rounded(12, 12, 1228, 868, 30), "#dff0f8", depth=0, width=2.2, edge="#c3ced9")
    ground = 372
    c.solid(rounded(13.5, 640, 1226.5, 866.5, 28), "#9a7a5a", depth=0, width=0.1, edge="#9a7a5a")
    c.solid([(13.5, ground), (1226.5, ground), (1226.5, 710), (13.5, 710)], "#c9a070", depth=0, width=0.1, edge="#c9a070")
    c.line([(14, ground), (1226, ground)], 4, "#6a4a24")
    # the bean and its roots
    x = 330
    for pts, w in (([(x, ground), (x + 4, 470), (x - 6, 590), (x + 2, 672)], 12), ([(x + 2, 430), (x + 74, 486), (x + 112, 580)], 8), ([(x + 1, 450), (x - 66, 510), (x - 100, 604)], 8), ([(x, 540), (x + 50, 600), (x + 62, 664)], 7)):
        c.line(smooth(pts), w + 5, "#7a5a2a")
        c.line(smooth(pts), w, "#f3e2b0")
    for u, v in ((x + 84, 508), (x + 106, 556), (x - 74, 524), (x - 94, 574), (x + 18, 520), (x - 20, 604), (x + 62, 624)):
        c.solid(ellipse(u, v, 19, 17), "#e08a8a", depth=8, width=2.4, edge="#7a2a34")
    c.line(smooth([(x, ground), (x + 6, 260), (x - 2, 130)]), 13, GREEN_EDGE)
    c.line(smooth([(x, ground), (x + 6, 260), (x - 2, 130)]), 8, GREEN)
    for y, s in ((300, 1), (262, -1), (206, 1), (170, -1)):
        for t in (-34, 0, 34):
            c.line([(x, y), (x + s * 40, y - 12)], 5, GREEN_EDGE)
            c.solid(place([(0, 0), *smooth([(0, 0), (34, -23), (74, 0)])[1:], *smooth([(74, 0), (34, 23), (0, 0)])[1:-1]], x + s * 40, y - 12, (0 if s > 0 else 180) + t), GREEN, depth=8, shadow=1, width=2.4, edge=GREEN_EDGE)
    # fallen leaves
    for u, v, a, tone in ((640, 366, 10, "#b9782a"), (690, 356, -20, "#a55a24"), (738, 368, 24, "#c9923a"), (666, 344, 160, "#8a5a2a")):
        c.solid(place([(-36, 0), *smooth([(-36, 0), (0, -19), (38, 0)])[1:], *smooth([(38, 0), (0, 19), (-36, 0)])[1:-1]], u, v, a), tone, depth=6, shadow=1, width=2.2, edge="#4a2f14")

    def tag(u, v, words, half, tone):
        c.solid(rounded(u - half, v - 29, u + half, v + 29, 20), "#ffffff", depth=5, shadow=2, width=3.2, edge=tone)
        c.text(u, v, words, 32, mix(tone, "#101418", 0.25))
    tag(620, 90, "N₂", 56, "#2f6fc0")
    tag(650, 560, "NH₄⁺", 72, "#8a4fb0")
    tag(1030, 560, "NO₃⁻", 72, "#c0602a")
    routes = {"fixing": [(566, 104), (516, 220), (510, 400), (452, 520)], "rotting": [(688, 392), (680, 450), (662, 522)], "nitrifying": [(730, 560), (840, 540), (950, 560)], "denitrifying": [(1050, 522), (1080, 380), (980, 170), (684, 92)]}
    germs = {"rotting": (724, 452, "#7a8a3a"), "nitrifying": (842, 606, "#3f8f8a"), "denitrifying": (1132, 452, "#8a3a3a")}
    for part, pts in routes.items():
        c.arrow(smooth(pts), 9, INK, 28)
        if part in germs:
            u, v, tone = germs[part]
            for dx, dy, a in ((-18, -10, 24), (18, 2, -30), (-6, 20, 70)):
                c.solid(place(rounded(-17, -8, 17, 8, 8), u + dx, v + dy, a), tone, depth=5, width=2)
    c.arrow(smooth([(576, 572), (500, 600), (420, 604)]), 5, "#8a4fb0", 18)
    spots = {"fixing": ((512, 340), (560, 270)), "rotting": ((679, 454), (590, 454)), "nitrifying": ((840, 541), (860, 460)), "denitrifying": ((1053, 270), (1150, 230))}
    for i, part in enumerate(spec.parts):
        c.label(*spots[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q77: climates ----------------------------------------------------------
def make_climate_regions(spec) -> Path:
    from otk.sets._support.seedbed_diagrams import CLIMATES
    c = Canvas(1240, 880)
    c.solid(rounded(12, 12, 1228, 868, 30), "#fbfcfd", depth=0, width=2.2, edge="#c3ced9")
    x0, x1, y0, y1 = 170, 1150, 96, 730

    def at(warm, rain):
        return x0 + (x1 - x0) * rain / 450, y1 - (y1 - y0) * (warm + 15) / 50
    for rain in range(0, 451, 100):
        c.line([at(-15, rain), at(35, rain)], 2, "#e3e9ed")
        c.text(at(0, rain)[0], 766, str(rain), 27)
    for warm in range(-15, 36, 10):
        c.line([at(warm, 0), at(warm, 450)], 2, "#e3e9ed")
        c.text(130, at(warm, 0)[1], str(warm).replace("-", "−"), 27)
    regions = (
        ("#d9b98a", "#8a6a2a", [(4, 60), (8, 34), (17, 28), (27, 32), (29, 60), (26, 92), (16, 92), (8, 84)]),
        ("#a9cfc4", "#3a7a6a", [(-5, 34), (-6, 80), (0, 160), (5, 190), (6, 130), (3, 60), (-1, 34)]),
        ("#c4c0de", "#5a4f94", [(-13, 10), (-12, 40), (-6, 66), (-3, 58), (-5, 22), (-9, 8)]),
        ("#f2d27a", "#a5781a", [(11, 6), (13, 28), (24, 30), (30, 24), (29, 6), (20, 3)]),
        ("#9ccf7f", "#2f7a34", [(5, 80), (4, 130), (7, 210), (13, 236), (19, 190), (18, 110), (12, 74)]),
        ("#5fb07a", "#1f5f3a", [(22, 200), (21, 260), (23, 420), (27, 442), (30, 400), (30, 260), (28, 196)]),
    )
    for tone, edge, pts in regions:
        c.solid(smooth([at(*p) for p in pts], True), tone, depth=16, shadow=2, width=3.4, edge=edge)
    c.line([(x0, y0 - 14), (x0, y1), (x1 + 14, y1)], 4.6, INK)
    c.text(660, 820, "rain in a year (cm)", 30)
    c.text(390, 52, "mean temperature of the year (°C)", 30)
    badge = {"tundra": (170, 6), "desert": (150, -80), "temperate_forest": (40, 160), "rainforest": (60, 150)}
    for i, part in enumerate(spec.parts):
        x, y = at(*CLIMATES[part])
        c.label((x, y), (x + badge[part][0], y + badge[part][1]), str(i + 1))
    return c.save(spec.asset_id)


def _nest(c, x, y, chicks, size=1.0):
    for k in range(chicks):
        u = x + (k - (chicks - 1) / 2) * 44 * size
        c.solid(ellipse(u, y - 30 * size, 19 * size, 24 * size), "#f2cf8a", depth=6, width=2, edge="#7a5414")
        c.solid([(u - 12 * size, y - 50 * size), (u, y - 78 * size), (u + 12 * size, y - 50 * size), (u, y - 43 * size)], "#e8602a", depth=3, width=1.8, edge="#7a2a0a")
        for s in (-1, 1):
            c.solid(ellipse(u + s * 8 * size, y - 34 * size, 2.6 * size, 2.6 * size), "#1f2933", depth=0, width=0.8)
    wide = max(76, 26 + 24 * chicks) * size
    c.solid([(x - wide, y - 18 * size), *smooth([(x - wide, y - 18 * size), (x - wide * 0.72, y + 26 * size), (x, y + 40 * size), (x + wide * 0.72, y + 26 * size), (x + wide, y - 18 * size)])[1:]], "#a5783a", depth=12, shadow=2, width=2.6, edge="#4a2f14")
    for k in range(7):
        a = -wide * 0.8 + wide * 1.6 * k / 6
        c.line([(x + a, y - 12 * size), (x + a * 0.55 + 14 * size, y + 22 * size)], 2.2, "#5a3a14")


# ---- Q79: four answers to one why -------------------------------------------
def make_why_birds_care(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f4f9f2")
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 312
        if part == "hormone":                              # molecules in the blood of a parent
            _bird(c, px + 190, py + 200, 1.35)
            c.solid(rounded(px + 372, py + 60, px + 552, py + 332, 40), "#f7c4bd", depth=0, shadow=3, width=3.4, edge="#a53a3a")
            for k in range(8):
                x, y = px + 406 + 56 * (k % 3), py + 104 + 62 * (k // 3) + 18 * (k % 3 % 2)
                c.solid(ellipse(x, y, 21, 16), "#d9584a", depth=7, width=2, edge="#7a1f1c")
            for k in range(11):
                x, y = px + 396 + 132 * ((k * 0.618) % 1), py + 84 + 226 * ((k * 0.7549) % 1)
                c.solid([(x, y - 10), (x + 10, y), (x, y + 10), (x - 10, y)], "#8a4fb0", depth=3, width=1.6)
            c.line([(px + 214, py + 208), (px + 372, py + 90)], 2.4, "#7d8b99")
            c.line([(px + 214, py + 214), (px + 372, py + 304)], 2.4, "#7d8b99")
        elif part == "learning":                           # first brood and third brood of one bird
            for y, count in ((py + 118, 1), (py + 296, 4)):
                _bird(c, px + 180, y, 0.86)
                for k in range(count):
                    c.solid(place(smooth([(-19, 0), (-6, -8), (8, 6), (20, -2)]) + smooth([(20, 5), (8, 13), (-6, 0), (-19, 7)]), px + 316, y - 44 + 25 * k, 0), "#7fae3a", depth=3, width=1.6, edge="#3a5a14")
                _nest(c, px + 460, y + 14, 3, 0.86)
            c.arrow([(px + 180, py + 186), (px + 180, py + 224)], 8, INK, 22)
            c.text(px + 206, py + 32, "1st year", 25)
            c.text(px + 276, py + 212, "3rd year", 25)
        elif part == "survival":                           # two parents rear more than one can
            for x, parents, chicks in ((px + 164, 1, 1), (px + 428, 2, 4)):
                for k in range(parents):
                    u = x + (0 if parents == 1 else (-65 if k == 0 else 65))
                    _bird(c, u, py + 118, 0.53, "#c98a4a" if k == 0 else "#8f9fb0", 1 if k == 0 else -1)
                _nest(c, x, py + 290, chicks, 0.92)
                c.arrow([(x, py + 176), (x, py + 212)], 7, INK, 20)
            c.line([(px + 270, py + 70), (px + 270, py + 350)], 2.6, "#b9c4cc")
        else:                                              # the habit marked on a family tree
            tips = [px + 126 + 124 * k for k in range(4)]
            y = py + 146
            root = (cx, py + 366)
            for a, b, yy in ((tips[2], tips[3], py + 220), (tips[1], (tips[2] + tips[3]) / 2, py + 276), (tips[0], (tips[1] + (tips[2] + tips[3]) / 2) / 2, py + 330)):
                top_b = {tips[3]: y}.get(b, yy - (56 if yy < py + 300 else 54))
                c.line([(a, y), (a, yy), (b, yy), (b, top_b)], 6, INK)
            c.line([((tips[0] + (tips[1] + (tips[2] + tips[3]) / 2) / 2) / 2, py + 330), ((tips[0] + (tips[1] + (tips[2] + tips[3]) / 2) / 2) / 2, root[1])], 6, INK)
            for k, x in enumerate(tips):
                _bird(c, x, py + 92, 0.46, ("#b9b9b9", "#8f9fb0", "#c98a4a", "#d9a53a")[k])
                if k:
                    for s in (-9, 9):
                        c.solid(ellipse(x + s, py + 142, 9, 9), "#c0202a" if s < 0 else "#2f6fc0", depth=3, width=1.6)
            node = (tips[1] + (tips[2] + tips[3]) / 2) / 2
            for s in (-9, 9):
                c.solid(ellipse(node + s, py + 303, 11, 11), "#c0202a" if s < 0 else "#2f6fc0", depth=3, width=1.8)
    _letters(c, corners)
    return c.save(spec.asset_id)


def _pea(c, x, y, size, purple=True, anthers=True, opened=True):
    tone, edge = ("#b06fc8", "#5a2a74") if purple else ("#fbfbf6", "#8a94a0")

    def p(points):
        return place(points, x, y, 0, size)
    c.line(p(smooth([(0, 40), (6, 84), (0, 128)])), 9 * size, GREEN_EDGE)
    c.solid(p(smooth([(0, 34), (-70, 14), (-104, -44), (-76, -98), (-20, -100), (0, -76), (20, -100), (76, -98), (104, -44), (70, 14)], True)), tone, depth=16 * size, shadow=3, width=3, edge=edge)
    for s in (-1, 1):
        c.solid(p(smooth([(0, 34), (s * 44, 20), (s * 58, -22), (s * 34, -46), (s * 8, -20)], True)), mix(tone, "#ffffff" if purple else "#d9dee3", 0.35), depth=9 * size, width=2.4, edge=edge)
    if opened:
        c.line(p(smooth([(0, 26), (0, -8), (4, -36)])), 7 * size, "#6fa04a")
        c.solid(p(ellipse(4, -40, 8, 7)), "#d9e88a", depth=2, width=1.6, edge="#4a6a1c")
        if anthers:
            for d in (-26, -14, 18, 30):
                c.line(p(smooth([(0, 24), (d * 0.8, 0), (d, -20)])), 3 * size, "#e8e2c0")
                c.solid(p(ellipse(d, -25, 6, 9)), "#f0b82a", depth=3, width=1.6, edge="#8a5a0a")
    for s in (-1, 1):
        c.solid(p([(0, 52), (s * 30, 36), (s * 24, 14), (0, 30)]), GREEN, depth=4, width=2, edge=GREEN_EDGE)


# ---- Q80: steps of a pea cross ----------------------------------------------
def make_pea_cross_steps(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7faf4")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "cutting":                              # tweezers take the anthers off
            _pea(c, px + 270, py + 196, 1.4)
            for s in (-1, 1):
                c.line(smooth([(px + 312, py + 158 + s * 7), (px + 400, py + 124 + s * 24), (px + 540, py + 62 + s * 7)]), 10, "#5a6875")
                c.line(smooth([(px + 312, py + 158 + s * 7), (px + 400, py + 124 + s * 24), (px + 540, py + 62 + s * 7)]), 5, "#c3ced9")
            for x, y in ((452, 236), (486, 262), (440, 280), (510, 226)):
                c.solid(place(ellipse(0, 0, 9, 13), px + x, py + y, x % 60), "#f0b82a", depth=4, width=1.8, edge="#8a5a0a")
        elif part == "dusting":                            # pollen from a white flower to a purple one
            _pea(c, px + 176, py + 232, 1.0, purple=False)
            _pea(c, px + 446, py + 232, 1.0, anthers=False)
            c.arrow(smooth([(px + 208, py + 126), (px + 312, py + 60), (px + 420, py + 116)]), 7, INK, 24)
            for k in range(9):
                c.solid(ellipse(px + 262 + 13 * k, py + 48 - 16 * math.sin(math.pi * k / 8) + 5 * (k % 2), 5, 5), "#f0b82a", depth=2, width=1.2, edge="#8a5a0a")
        elif part == "selfing":                            # a bagged plant pollinates itself
            c.solid(smooth([(px + 208, py + 330), (px + 170, py + 190), (px + 216, py + 50), (px + 312, py + 22), (px + 408, py + 50), (px + 454, py + 190), (px + 416, py + 330)], True), "#ffffff", depth=0, shadow=4, width=3, edge="#9aa8b4")
            _pea(c, px + 312, py + 176, 1.12)
            c.arrow(smooth([(px + 338, py + 132), (px + 352, py + 84), (px + 318, py + 74), (px + 314, py + 108)]), 5, "#c0202a", 17)
            c.line([(px + 286, py + 334), (px + 338, py + 334)], 11, "#8a5a2a")
            c.text(px + 506, py + 330, "F₁", 38)
        else:                                              # three purple to one white
            for k in range(4):
                _pea(c, px + 128 + 118 * k, py + 178, 0.5, purple=k < 3, opened=False)
            c.text(px + 312, py + 316, "705 : 224", 38)
    _letters(c, corners)
    return c.save(spec.asset_id)
