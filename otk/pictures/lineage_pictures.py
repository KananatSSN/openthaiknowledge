"""A cycad seed, plants with and without fruit, four vertebrates, ways of birth and body plans.

Drawn with the illustration kit from ``otk.sets._support.lineage_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .brood_pictures import BLUE, YELLOW, _arc, _beads, _fish
from .illustration import INK, Canvas, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels


# ---- Q106: a cycad seed cut lengthwise --------------------------------------

def make_cycad_seed(spec) -> Path:
    c = Canvas(1200, 780)
    brown = "#7d5a34"
    # The cone scale that carries the seed.
    c.solid(smooth([(60, 150), (150, 96), (230, 150), (262, 250), (300, 350), (330, 440), (300, 560), (240, 640), (150, 690), (70, 640), (110, 520), (130, 380), (90, 260)], True), "#c79a5f",
            depth=34, shadow=5, width=3, edge=brown)
    for k in range(6):
        c.line(smooth([(120 + 12 * k, 180 + 20 * k), (172 + 10 * k, 330 + 14 * k), (160 + 12 * k, 520 + 6 * k)]), 2.6, brown, 0.45)
    # Fleshy coat, stony layer, food tissue.
    c.solid(smooth([(292, 390), (350, 220), (520, 118), (740, 104), (930, 190), (1036, 330), (1072, 392), (1036, 454), (930, 594), (740, 680), (520, 666), (350, 562)], True), "#e8813a", depth=40,
            shadow=6, width=3, edge="#8a3f10")
    c.solid(smooth([(344, 390), (394, 252), (540, 166), (736, 154), (898, 230), (996, 350), (1066, 384), (1066, 400), (996, 434), (898, 554), (736, 630), (540, 618), (394, 530)], True), "#8a5a34",
            depth=8, width=2.4, edge="#4a2c14")
    c.solid(smooth([(376, 390), (420, 272), (552, 196), (732, 184), (880, 254), (964, 360), (964, 424), (880, 530), (732, 600), (552, 588), (420, 510)], True), "#fbf0d4", depth=30, width=2.6,
            edge="#b99a5a")
    for k in range(70):                                    # cells full of starch
        a, r = 2.39996 * k, math.sqrt((k + 0.5) / 70)
        x, y = 668 + 262 * r * math.cos(a), 392 + 184 * r * math.sin(a)
        if abs(y - 392) > 62 or x < 470:
            c.solid(ellipse(x, y, 10, 8), "#f3dca4", depth=3, width=1.2, edge="#c9a85f")
    # The embryo in its hollow, hung on a coiled thread.
    c.solid(smooth([(488, 392), (540, 350), (700, 342), (900, 366), (950, 392), (900, 418), (700, 442), (540, 434)], True), "#fffdf4", depth=0, width=2.2, edge="#b99a5a")
    c.line([(830 + 1.5 * k, 392 + 11 * math.sin(k * 0.42)) for k in range(72)], 5, "#7a9a4a")
    for side in (-1, 1):
        c.solid(smooth([(690, 392 + side * 2), (640, 392 + side * 27), (560, 392 + side * 25), (506, 392 + side * 8), (560, 392 + side * 3)], True), "#8fc46a", depth=12, width=2.4, edge="#3f6a24")
    c.solid(smooth([(676, 366), (740, 364), (800, 378), (834, 392), (800, 406), (740, 420), (676, 418)], True), "#a5d17f", depth=16, width=2.4, edge="#3f6a24")
    tips = {"embryo": ((744, 382), (960, 90)), "gametophyte": ((800, 520), (980, 690)), "seed_coat": ((440, 172), (330, 60)), "scale": ((200, 560), (330, 716))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q107: is the seed inside a fruit? --------------------------------------

def make_seed_covers(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    green, dark = "#7fb85a", "#3a6a24"
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 300, py + 200
        if part == "pod":
            c.line(smooth([(px + 40, py + 128), (px + 70, py + 150), (px + 104, py + 178)]), 13, dark)
            c.solid(smooth([(px + 90, py + 176), (px + 190, py + 112), (px + 330, py + 104), (px + 470, py + 150), (px + 548, py + 226), (px + 460, py + 288), (px + 310, py + 306), (px + 170, py + 268)],
                           True), green, depth=30, shadow=6, width=3, edge=dark)
            c.solid(smooth([(px + 126, py + 188), (px + 210, py + 142), (px + 330, py + 134), (px + 446, py + 170), (px + 506, py + 224), (px + 440, py + 260), (px + 310, py + 274), (px + 186, py + 244)],
                           True), "#e3f2c9", depth=0, width=2.4, edge=dark)
            for x, y in ((190, 194), (254, 198), (320, 203), (386, 209), (448, 217)):
                c.line([(px + x, py + y - 24), (px + x - 4, py + y - 58 + (x - 330) ** 2 / 2600)], 4, dark)
                c.solid(ellipse(px + x, py + y, 28, 27), "#a8623a", depth=17, shadow=2, width=2.4, edge="#5a2c14")
        elif part == "ginkgo":
            for bx, by, turn, size in ((cx - 100, cy + 10, 206, 1.0), (cx + 70, cy - 26, 300, 0.86)):
                def put(u, v, bx=bx, by=by, turn=turn, size=size):
                    a = math.radians(turn)
                    return bx + size * (u * math.cos(a) - v * math.sin(a)), by + size * (u * math.sin(a) + v * math.cos(a))
                c.line([(cx + 10, cy - 50), (bx, by)], 7, dark)
                fan = [put(150 * math.cos(math.radians(t)) * (0.86 if abs(t) < 5 else 1 + 0.035 * math.cos(t * 0.3)), 150 * math.sin(math.radians(t))) for t in range(-62, 63, 3)]
                c.solid([(bx, by)] + fan, "#b5cc4a", depth=16, shadow=4, width=2.6, edge=dark)
                for t in range(-52, 53, 13):
                    c.line([(bx, by), put(134 * math.cos(math.radians(t)), 134 * math.sin(math.radians(t)))], 2, dark, 0.45)
            for dx, dy in ((90, 82), (168, 58)):
                c.line(smooth([(cx + 10, cy - 50), (cx + dx * 0.6, cy + 4), (cx + dx, cy + dy - 40)]), 6, dark)
                c.solid(ellipse(cx + dx, cy + dy, 41, 46), "#f0b85a", depth=26, shadow=4, width=2.8, edge="#9c6414")
                c.solid(ellipse(cx + dx + 4, cy + dy + 4, 22, 27), "#f7ead0", depth=10, width=2, edge="#b99a5a")
        elif part == "pine":
            for row in range(7):
                y = py + 330 - 40 * row
                half = (92, 118, 124, 114, 94, 66, 34)[row]
                n = (4, 5, 5, 5, 4, 3, 2)[row]
                for k in range(n):
                    x = cx - 118 + (-half + 2 * half * (k + 0.5) / n)
                    w = half / n * 1.35
                    c.solid(smooth([(x - w, y - 22), (x, y - 40), (x + w, y - 22), (x + w * 0.7, y + 18), (x, y + 28), (x - w * 0.7, y + 18)], True), "#b07a44", depth=13, shadow=2, width=2.4,
                            edge="#5a3414")
            sx, sy = cx + 158, cy + 4
            c.solid(smooth([(sx - 26, sy + 140), (sx - 74, sy + 20), (sx - 96, sy - 90), (sx, sy - 134), (sx + 96, sy - 90), (sx + 74, sy + 20), (sx + 26, sy + 140)], True), "#c9945a", depth=22,
                    shadow=5, width=2.8, edge="#5a3414")
            for side in (-1, 1):
                c.solid(smooth([(sx + side * 24, sy + 74), (sx + side * 8, sy - 20), (sx + side * 26, sy - 98), (sx + side * 64, sy - 70), (sx + side * 54, sy + 20)], True), "#f0ddb4", depth=6, width=2,
                        edge="#8a6430")
                c.solid(ellipse(sx + side * 28, sy + 66, 18, 27, side * -8), "#6a3f1e", depth=12, width=2.2)
        else:
            c.line(smooth([(px + 86, py + 368), (px + 160, py + 224), (px + 268, py + 58)]), 9, dark)
            for k in range(9):
                t = (k + 1) / 10
                x, y = px + 92 + 176 * t, py + 356 - 296 * t ** 0.9
                size = 92 * (1 - 0.6 * t)
                for side in (-1, 1):
                    c.solid(smooth([(x, y), (x + side * size * 0.5, y - 20 + side * 13), (x + side * size, y - 12 + side * 30), (x + side * size * 0.5, y + 8 + side * 17)], True), green, depth=7, width=2,
                            edge=dark)
            c.line([(px + 230, py + 170), (px + 330, py + 100)], 2.2, "#7d8a99")
            c.line([(px + 230, py + 190), (px + 330, py + 316)], 2.2, "#7d8a99")
            c.solid(ellipse(px + 426, py + 208, 128, 128), "#dff0cc", depth=12, shadow=4, width=4, edge="#7d8a99")
            c.solid(smooth([(px + 306, py + 216), (px + 380, py + 124), (px + 500, py + 128), (px + 546, py + 208), (px + 490, py + 292), (px + 376, py + 290)], True), green, depth=14, width=2.4, edge=dark)
            c.line([(px + 312, py + 214), (px + 540, py + 208)], 6, dark)
            for x, y in ((376, 168), (430, 158), (486, 166), (378, 254), (432, 262), (486, 252)):
                for k in range(9):
                    a, r = 2.4 * k, 7.6 * math.sqrt(k + 0.2)
                    c.solid(ellipse(px + x + r * math.cos(a), py + y + r * math.sin(a), 7.5, 7.5), "#a8622a", depth=4, width=1.2)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q108: four groups of vertebrates ---------------------------------------

def _frog(c: Canvas, x, y, s, flip=1) -> None:
    skin, dark = "#7fae4a", "#3a5a1c"

    def put(points):
        return [(x + flip * s * u, y + s * v) for u, v in points]
    c.solid(put(smooth([(-96, 58), (-140, 86), (-60, 92), (-10, 86), (-40, 62)], True)), mix(skin, "#101820", 0.12), depth=8, width=2.4, edge=dark)
    c.solid(put(smooth([(-104, 40), (-74, -14), (-10, -62), (54, -82), (104, -62), (124, -34), (92, -6), (64, 30), (20, 64), (-50, 74)], True)), skin, depth=34, shadow=5, width=2.8, edge=dark)
    c.solid(put(smooth([(110, -24), (76, 2), (54, 36), (16, 62), (-20, 62), (24, 24), (60, -10)], True)), "#e9efc0", depth=8, width=1.6, edge=dark)
    c.solid(put(smooth([(48, 18), (70, 50), (64, 84), (100, 92), (38, 94), (40, 58), (22, 34)], True)), skin, depth=10, width=2.4, edge=dark)
    c.solid(put(smooth([(-110, 52), (-94, 0), (-44, 0), (-14, 36), (-34, 66), (-80, 78)], True)), mix(skin, "#ffffff", 0.1), depth=20, width=2.6, edge=dark)
    c.solid(put(ellipse(72, -76, 21, 20)), skin, depth=10, width=2.4, edge=dark)
    c.solid(put(ellipse(75, -78, 12, 12)), "#f0c84a", depth=4, width=1.8)
    c.shape(put(ellipse(76, -78, 7, 4)), "#101820", depth=0)
    c.line(put(smooth([(118, -38), (90, -36), (62, -44)], steps=5)), 3, dark)
    for u, v in ((-30, -30), (6, -44), (-56, -4), (24, -20)):
        c.solid(put(ellipse(u, v, 8, 6)), mix(skin, "#101820", 0.3), depth=3, width=1)


def _heart(c: Canvas, x, y, chambers) -> None:
    c.solid(rounded(x - 88, y - 42, x + 88, y + 42, 16), "#ffffff", depth=6, shadow=3, width=2.4, edge="#7d8a99")
    if chambers == 2:
        spots = ((-40, 0, 24, "#5f86c4", "A"), (32, 0, 32, "#5f86c4", "V"))
        c.line([(x - 40, y), (x + 30, y)], 13, "#3f5f94")
    else:
        spots = ((-48, -18, 19, "#5f86c4", "A"), (-48, 20, 19, "#d9544a", "A"), (30, 0, 32, "#9a6ab4", "V"))
        for dy in (-16, 18):
            c.line([(x - 48, y + dy), (x + 28, y)], 11, "#5a4a7a")
    for dx, dy, r, colour, name in spots:
        c.solid(ellipse(x + dx, y + dy, r, r), colour, depth=11, width=2.2)
        c.text(x + dx, y + dy, name, 20, "#ffffff")


def make_four_vertebrates(spec) -> Path:
    from otk.sets._support.lineage_diagrams import FOUR_VERTEBRATES
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 170
        if part == "lamprey":
            skin, dark = "#8a8a6a", "#44442c"
            path = smooth([(px + 474, py + 128), (px + 390, py + 116), (px + 300, py + 158), (px + 210, py + 226), (px + 120, py + 218), (px + 46, py + 158)], steps=16)
            c.solid(smooth([(px + 236, py + 176), (px + 190, py + 158), (px + 120, py + 172), (px + 50, py + 130), (px + 34, py + 170), (px + 100, py + 236), (px + 190, py + 236)], True),
                    mix(skin, "#ffffff", 0.3), depth=6, width=2.4, edge=dark)
            for grow, colour in ((6, dark), (0, skin)):
                for k in range(len(path) - 1):
                    c.line(path[k:k + 2], 62 - 46 * (k / len(path)) ** 1.4 + grow, colour)
            c.solid(ellipse(px + 484, py + 132, 40, 44, 10), skin, depth=16, width=3, edge=dark)
            c.solid(ellipse(px + 498, py + 136, 25, 33, 10), "#c9605a", depth=0, width=2.4)
            for r, n in ((24, 12), (13, 8)):
                for k in range(n):
                    a = 2 * math.pi * k / n
                    c.solid(ellipse(px + 498 + 0.78 * r * math.cos(a), py + 136 + r * math.sin(a), 3.6, 3.6), "#fdf3cf", depth=2, width=1)
            c.solid(ellipse(px + 442, py + 108, 8, 8), "#f0e0a0", depth=3, width=2)
            c.shape(ellipse(px + 442, py + 108, 4, 4), "#101820", depth=0)
            for k in range(7):
                x, y = path[10 + 4 * k]
                c.solid(ellipse(x, y + 4, 5, 6), "#2f2f1c", depth=0, width=1)
        elif part == "shark":
            _fish(c, cx, cy, 1.24, "#8a9cb0", 1, 0, True)
        elif part == "bony_fish":
            _fish(c, cx + 10, cy, 2.0, "#e0a04a", 1)
            c.solid(smooth([(cx + 74, cy - 52), (cx + 48, cy - 22), (cx + 46, cy + 20), (cx + 78, cy + 46), (cx + 90, cy)], True), "#edbd74", depth=8, width=3, edge="#6a4a1c")
            for row in range(4):
                for k in range(8 - row % 2):
                    x, y = cx - 104 + 18 * k + 9 * (row % 2), cy - 34 + 20 * row
                    c.line([(x + 7 * math.cos(t), y + 9 * math.sin(t)) for t in (-1.4, -0.7, 0, 0.7, 1.4)], 2, "#8a5f1c", 0.7)
        else:
            _frog(c, cx - 50, cy + 6, 1.24)
        _heart(c, px + 474, py + 330, FOUR_VERTEBRATES[part])
        c.text(px + 330, py + 330, "heart", 23, "#4a5765")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q109: ways of being born -----------------------------------------------

def make_birth_ways(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 300, py + 200
        if part != "turtle":
            c.shape(rounded(px + 6, py + 6, px + 570, py + 385, 16), "#dff0f8", depth=0)
        if part == "whale":
            skin, dark = "#5f7f9e", "#2a3f54"
            c.solid(smooth([(px + 118, cy + 6), (px + 60, cy - 60), (px + 26, cy - 72), (px + 44, cy - 14), (px + 24, cy + 40), (px + 66, cy + 34)], True), skin, depth=10, width=2.6, edge=dark)
            c.solid(smooth([(px + 90, cy), (px + 190, cy - 84), (px + 330, cy - 118), (px + 470, cy - 96), (px + 548, cy - 20), (px + 536, cy + 34), (px + 440, cy + 92), (px + 300, cy + 104), (px + 180, cy + 60)],
                           True), skin, depth=46, shadow=6, width=3, edge=dark)
            c.line(smooth([(px + 542, cy + 2), (px + 490, cy + 16), (px + 456, cy + 4)]), 4, dark)
            c.solid(ellipse(px + 462, cy - 18, 7, 7), "#101820", depth=2, width=1)
            c.solid(smooth([(px + 440, cy + 70), (px + 420, cy + 140), (px + 380, cy + 160), (px + 396, cy + 84)], True), skin, depth=9, width=2.4, edge=dark)
            c.solid(ellipse(px + 278, cy - 2, 128, 76), "#fbd9d4", depth=0, width=4, edge="#a84a4a")
            c.solid(smooth([(px + 168, cy - 46), (px + 184, cy - 12), (px + 174, cy + 34), (px + 160, cy + 18), (px + 154, cy - 24)], True), "#b0303a", depth=10, width=2.4, edge="#6a141c")
            c.line(smooth([(px + 180, cy), (px + 214, cy + 32), (px + 250, cy + 26), (px + 284, cy + 18)]), 13, "#6a3a7a")
            c.line(smooth([(px + 180, cy), (px + 214, cy + 32), (px + 250, cy + 26), (px + 284, cy + 18)]), 8, "#c99ad4")
            c.solid(smooth([(px + 226, cy - 26), (px + 206, cy - 48), (px + 212, cy - 14), (px + 260, cy + 14), (px + 330, cy + 32), (px + 380, cy + 10), (px + 384, cy - 18), (px + 340, cy - 42), (px + 276, cy - 38)],
                           True), "#8fa9c0", depth=20, shadow=2, width=2.4, edge=dark)
            c.shape(ellipse(px + 358, cy - 12, 4.5, 4.5), "#101820", depth=0)
        elif part == "guppy":
            _fish(c, cx + 20, cy - 4, 2.3, "#b0b87a", 1)
            c.solid(ellipse(cx + 12, cy + 26, 88, 52), "#fbe6d8", depth=0, width=3.4, edge="#8a6a3a")
            for dx, dy in ((-40, 14), (4, 6), (50, 16), (-18, 46), (30, 46)):
                x, y = cx + dx, cy + dy
                c.solid(ellipse(x, y, 21, 19), "#fdf3cf", depth=6, width=2, edge="#b98a3a")
                c.solid(ellipse(x - 3, y + 5, 11, 9), "#f0a83a", depth=6, width=1.4)
                c.line(smooth([(x - 13, y - 4), (x, y - 12), (x + 13, y - 3)], steps=5), 6, "#6a7a4a")
                c.shape(ellipse(x + 13, y - 3, 3.4, 3.4), "#101820", depth=0)
        elif part == "turtle":
            c.shape([(px + 8, py + 224), (px + 568, py + 224), (px + 568, py + 372), (px + 8, py + 372)], "#edd6a0", depth=0)
            c.solid(smooth([(px + 356, py + 224), (px + 372, py + 310), (px + 420, py + 356), (px + 480, py + 350), (px + 520, py + 300), (px + 528, py + 224)]) + [(px + 356, py + 224)], "#c9a868", depth=0,
                    width=2.6, edge="#8a6a34")
            for k, (dx, dy) in enumerate(((-44, 104), (-8, 112), (30, 108), (-54, 72), (-18, 78), (18, 76), (54, 74), (-36, 44), (0, 44), (36, 42))):
                c.solid(ellipse(px + 442 + dx, py + 224 + dy, 19, 19), "#fdfaf0", depth=11, shadow=1, width=2, edge="#a89a7a")
            skin, shell = "#8fae6a", "#7d6a3a"
            for pts in ([(96, 210), (40, 236), (30, 262), (100, 250), (140, 226)], [(270, 208), (330, 214), (352, 236), (290, 240), (246, 226)]):
                c.solid(smooth([(px + x, py + y) for x, y in pts], True), skin, depth=9, width=2.4, edge="#3f5a24")
            c.solid(smooth([(px + 74, py + 178), (px + 40, py + 150), (px + 26, py + 170), (px + 32, py + 196), (px + 80, py + 210)], True), skin, depth=12, width=2.4, edge="#3f5a24")
            c.shape(ellipse(px + 46, py + 170, 4.5, 4.5), "#101820", depth=0)
            c.solid(smooth([(px + 66, py + 214), (px + 90, py + 140), (px + 170, py + 98), (px + 260, py + 124), (px + 318, py + 200), (px + 290, py + 222), (px + 180, py + 232), (px + 90, py + 228)], True), shell,
                    depth=36, shadow=5, width=3, edge="#3f3414")
            for path in ([(120, 124), (132, 170), (118, 222)], [(178, 100), (186, 160), (180, 230)], [(238, 116), (240, 166), (246, 226)], [(80, 176), (180, 162), (306, 184)]):
                c.line(smooth([(px + x, py + y) for x, y in path]), 3.4, "#3f3414", 0.8)
        else:
            c.shape([(px + 8, py + 176), (px + 568, py + 176), (px + 568, py + 372), (px + 8, py + 372)], "#b9dcec", depth=0)
            _frog(c, px + 170, py + 140, 0.95)
            for k in range(31):
                a, r = 2.4 * k, 18.5 * math.sqrt(k + 0.3)
                x, y = px + 408 + 1.25 * r * math.cos(a), py + 266 + 0.88 * r * math.sin(a)
                c.solid(ellipse(x, y, 21, 21), "#eaf5fa", depth=6, width=1.8, edge="#7fa9bc")
                c.solid(ellipse(x, y, 8.5, 8.5), "#2f3a34", depth=4, width=1)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q110: body cavities ----------------------------------------------------

def make_body_cavities(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    red = "#e58a7a"
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 300, py + 198
        fluid, inner = "#dcecf8", "#ffffff"
        c.solid(ellipse(cx, cy, 170, 170), BLUE, depth=14, shadow=5, width=3)
        if part == "no_cavity":
            c.solid(ellipse(cx, cy, 142, 142), red, depth=10, width=2.4)
            for k in range(40):
                a, r = 2.39996 * k, math.sqrt(4400 + (17600 - 4400) * (k + 0.5) / 40)
                c.solid(ellipse(cx + r * math.cos(a), cy + r * math.sin(a), 9, 8), mix(red, "#ffffff", 0.35), depth=4, width=1.2, edge="#a84a3a")
        elif part == "two_layers":
            c.solid(ellipse(cx, cy, 142, 142), "#f3f0fa", depth=0, width=2.4)
            for k in range(18):
                a, r = 2.4 * k, 112 + 16 * ((k * 0.618) % 1)
                c.shape(ellipse(cx + r * math.cos(a), cy + r * math.sin(a), 4, 4), "#b9a9dc", depth=0)
        else:
            c.solid(ellipse(cx, cy, 142, 142), red, depth=10, width=2.4)
            c.solid(ellipse(cx, cy, 112, 112), fluid, depth=0, width=2.4)
        if part == "true_cavity":
            c.solid([(cx - 9, cy - 116), (cx + 9, cy - 116), (cx + 9, cy + 116), (cx - 9, cy + 116)], red, depth=5, width=2)
            c.solid(ellipse(cx, cy, 74, 74), red, depth=10, width=2.4)
        if part == "two_layers":
            _beads(c, _arc(cx, cy, 84, 84, 0, 350), 13, YELLOW)
        else:
            c.solid(ellipse(cx, cy, 54, 54), YELLOW, depth=9, width=2.4)
            c.solid(ellipse(cx, cy, 30, 30), inner, depth=0, width=2.2)
    for px, py in corners:
        for k, (colour, words) in enumerate(((BLUE, "ecto"), (red, "meso"), (YELLOW, "endo"))):
            y = py + 286 + 34 * k
            c.solid(rounded(px + 482, y - 11, px + 504, y + 11, 5), colour, depth=5, width=1.8)
            c.text(px + 538, y, words, 18, INK)
    _letters(c, corners)
    return c.save(spec.asset_id)

