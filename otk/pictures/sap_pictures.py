"""Ways across a root, flow in phloem, germination dishes, day lengths and plant movements.

Drawn with the illustration kit from ``otk.sets._support.sap_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, place, rounded, smooth
from .process_pictures import _letters, _panels

LEAF, STEM = "#6fae4a", "#3f6e2a"
WATER, SUGAR, ION = "#3f8fd0", "#f09a2a", "#d9543f"


# ---- Q45: ways across a root ------------------------------------------------
def make_root_route(spec) -> Path:
    c = Canvas(1240, 800)
    c.solid(rounded(12, 12, 1228, 788, 30), "#f4ecdf", depth=0, width=2.2, edge="#c3ced9")
    c.solid(rounded(196, 118, 1214, 640, 18), "#c9dba0", depth=0, width=3, edge="#6a7a3a")     # cell walls
    c.solid(smooth([(214, 196), (120, 204), (40, 226), (30, 262), (44, 298), (120, 318), (214, 326)]) + [(214, 196)], "#c9dba0", depth=0, width=3, edge="#6a7a3a")
    names = (("epidermis", 214, 392), ("cortex", 416, 594), ("cortex", 618, 796), ("endodermis", 820, 956))
    for words, x0, x1 in names:
        for y0, y1 in ((138, 368), (392, 622)):
            c.solid(rounded(x0, y0, x1, y1, 22), "#fdf8e4", depth=10, width=2.6, edge="#8a7a3a")
        c.text((x0 + x1) / 2, 670, words, 25, "#4a5a69")
    hair = smooth([(240, 214), (120, 222), (62, 238), (50, 262), (62, 284), (120, 300), (240, 308)])
    c.shape(hair + [hair[0]], "#fdf8e4", depth=0)
    c.line(hair[6:-6], 2.6, "#8a7a3a")
    for x0, x1 in ((980, 1190),):                          # xylem vessel
        c.solid(rounded(x0, 138, x1, 622, 16), "#e3eef7", depth=16, width=2.6, edge="#4f7596")
        for k in range(8):
            c.solid(rounded(x0 + 4, 164 + 58 * k, x1 - 4, 180 + 58 * k, 8), "#b5764f", depth=6, width=1.8)
        c.text((x0 + x1) / 2, 670, "xylem", 25, "#4a5a69")
    for x in (404, 606, 808, 968):                         # openings between cells
        c.solid(rounded(x - 16, 240, x + 16, 266, 6), "#fdf8e4", depth=0, width=2, edge="#8a7a3a")
    for y in (380,):
        c.solid(rounded(866, y - 15, 912, y + 15, 5), "#7a2f4f", depth=6, width=2.4)
    for y in (128, 631):
        c.solid(rounded(866, y - 11, 912, y + 11, 5), "#7a2f4f", depth=6, width=2.4)
    c.line(smooth([(74, 262), (240, 262), (404, 253), (606, 253), (808, 253), (890, 262), (944, 253)]), 7, ION)
    c.arrow([(930, 253), (1040, 253)], 7, ION, 24)
    c.arrow(smooth([(110, 380), (240, 380), (420, 381), (640, 379), (846, 380)]), 7, "#5a6fc0", 24)
    c.solid(ellipse(98, 218, 23, 23), "#8c5fc0", depth=12, shadow=3, width=2.6)               # pump in the membrane
    c.arrow([(98, 206), (98, 160)], 5, "#8c5fc0", 16)
    c.text(98, 140, "H⁺", 27, "#5f3a94")
    c.text(150, 176, "ATP", 24, "#5f3a94")
    for x, y in ((58, 340), (110, 420), (60, 470), (150, 520), (70, 580), (130, 640)):
        c.solid(ellipse(x, y, 17, 17), ION, depth=9, width=2)
        c.text(x, y, "K⁺", 17, "#ffffff")
    places = {"pump": ((92, 226), (190, 62)), "plasmodesma": ((606, 262), (606, 62)), "wall_path": ((520, 380), (420, 740)), "casparian": ((889, 384), (1012, 742))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q46: flow in phloem ----------------------------------------------------
def make_phloem_flow(spec) -> Path:
    c = Canvas(1200, 960)
    c.solid(rounded(12, 12, 1188, 948, 30), "#f4f8fb", depth=0, width=2.2, edge="#c3ced9")
    c.solid(rounded(196, 70, 356, 890, 18), "#d3e8f7", depth=24, shadow=5, width=3.2, edge="#4f7596")
    for k in range(13):
        c.line([(200, 112 + 61 * k), (352, 112 + 61 * k)], 7, "#b5764f")
    c.arrow([(276, 850), (276, 130)], 14, WATER, 44)
    c.solid(rounded(476, 70, 646, 890, 18), "#fdf0cf", depth=20, shadow=5, width=3.2, edge="#8a6a1a")
    for y in (275, 480, 685):
        for k in range(6):
            c.solid(rounded(480 + 28 * k, y - 8, 499 + 28 * k, y + 8, 4), "#b98a2a", depth=4, width=1.6)
    c.arrow([(561, 210), (561, 780)], 14, "#e07a1a", 44)
    for y0, y1, count in ((84, 262, 16), (290, 466, 10), (494, 672, 6), (700, 876, 3)):        # sugar thins out downwards
        for k in range(count):
            x = 561 + (-1 if k % 2 else 1) * (28 + 38 * ((k * 0.382) % 1))
            c.solid(ellipse(x, y0 + 18 + (y1 - y0 - 34) * ((k * 0.618) % 1), 7, 7), SUGAR, depth=4, width=1.4)
    c.solid(rounded(776, 84, 1060, 300, 40), "#a9d47a", depth=30, shadow=5, width=3.2, edge=STEM)
    for dx, dy in ((-90, -56), (-20, -64), (66, -50), (92, 20), (30, 66), (-60, 62)):
        c.solid(ellipse(918 + dx, 192 + dy, 27, 16), "#5f9a3a", depth=9, width=2, edge=STEM)
    c.solid(rounded(776, 668, 1060, 876, 40), "#ecd9b4", depth=30, shadow=5, width=3.2, edge="#8a6a34")
    for dx, dy in ((-76, -40), (-10, -52), (68, -36), (84, 34), (14, 46), (-62, 40)):
        c.solid(ellipse(918 + dx, 772 + dy, 24, 18), "#fbf6ea", depth=8, width=2, edge="#a58a54")
    c.text(1122, 192, "leaf", 28, "#4a5a69")
    c.text(1122, 772, "root", 28, "#4a5a69")
    c.arrow([(766, 192), (658, 192)], 11, SUGAR, 34)
    c.arrow([(658, 786), (766, 786)], 11, SUGAR, 34)
    c.arrow([(366, 130), (466, 130)], 10, WATER, 32)
    c.arrow([(466, 838), (366, 838)], 10, WATER, 32)
    for x, colour, words, gap in ((420, WATER, "water", 96), (620, SUGAR, "sugar", 96)):
        c.arrow([(x, 922), (x + 50, 922)], 8, colour, 24)
        c.text(x + gap, 922, words, 25)
    places = {"loading": ((712, 192), (712, 390)), "high_end": ((520, 140), (420, 250)), "low_end": ((520, 800), (420, 690)), "xylem": ((232, 500), (110, 500))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q48: germination dishes ------------------------------------------------
def make_germination_dishes(spec) -> Path:
    from otk.sets._support.sap_diagrams import DISHES, SEEDS_PER_DISH
    c = Canvas(1200, 830)
    corners = _panels(c)
    spots = [(-0.5 + col, row) for row, count in ((-2, 4), (-1, 4), (0, 4), (1, 4), (2, 4)) for col in range(-1, 3)][:SEEDS_PER_DISH]
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 198
        c.solid(ellipse(cx, cy, 218, 184), "#dfeaf2", depth=14, shadow=7, width=3.4, edge="#5f7f98")
        c.solid(ellipse(cx, cy, 202, 168), "#fbfaf3", depth=0, width=2.2, edge="#9ab4c6")
        order = sorted(range(SEEDS_PER_DISH), key=lambda k: (k * 7) % SEEDS_PER_DISH)
        up = set(order[:DISHES[part]])
        for k, (col, row) in enumerate(spots):
            x, y = cx + 86 * col + (14 if row % 2 else -14), cy + 60 * row
            if k in up:
                turn = (k * 53) % 40 - 20
                root = place([(10, 6), (26, 14), (32, 30), (24, 40)], x, y, turn)
                c.line(smooth(root), 9, "#b9b08a")
                c.line(smooth(root), 5.5, "#fffdf0")
                c.solid(place(smooth([(-6, -10), (0, -26), (15, -29), (9, -14)], True), x, y, turn), "#b6dc86", depth=5, width=1.8, edge=STEM)
            c.solid(ellipse(x, y, 19, 14), "#7f9a3a", depth=10, shadow=2, width=2.2, edge="#3a4a14")
            c.line([(x - 6, y - 5), (x + 6, y - 5)], 3, "#f2f2dc")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q49: day lengths -------------------------------------------------------
def make_day_lengths(spec) -> Path:
    from otk.sets._support.sap_diagrams import DAYS
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        x0, x1, y0, y1 = px + 42, px + 546, py + 160, py + 262
        wide = (x1 - x0) / 24
        c.solid(rounded(x0, y0, x1, y1, 14), "#2c3a5c", depth=12, shadow=5, width=3)
        for k, (a, b) in enumerate(DAYS[part]):
            lamp = k > 0
            c.solid([(x0 + wide * a, y0), (x0 + wide * b, y0), (x0 + wide * b, y1), (x0 + wide * a, y1)], "#ffb03a" if lamp else "#ffe27a", depth=0, width=2.2)
            if lamp:                                       # a lamp over the lit stretch
                x = x0 + wide * (a + b) / 2
                c.solid(ellipse(x, y0 - 48, 23, 25), "#ffe9a0", depth=9, shadow=3, width=2.6)
                c.solid(rounded(x - 12, y0 - 88, x + 12, y0 - 70, 4), "#7d8b99", depth=5, width=2.2)
                for t in (50, 90, 130):
                    a2 = math.radians(t)
                    c.line([(x + 30 * math.cos(a2), y0 - 48 + 27 * math.sin(a2)), (x + 40 * math.cos(a2), y0 - 48 + 37 * math.sin(a2))], 4, "#f0a020")
        sun = x0 + wide * DAYS[part][0][1] / 2
        for k in range(8):
            a = math.radians(45 * k)
            c.line([(sun + 27 * math.cos(a), (y0 + y1) / 2 + 27 * math.sin(a)), (sun + 37 * math.cos(a), (y0 + y1) / 2 + 37 * math.sin(a))], 5, "#e08a10")
        c.solid(ellipse(sun, (y0 + y1) / 2, 20, 20), "#f7b52a", depth=9, width=2.2)
        moon = x0 + wide * 21.3
        c.shape(ellipse(moon, (y0 + y1) / 2, 21, 21), "#f5efcf", depth=5)
        c.shape(ellipse(moon + 11, (y0 + y1) / 2 - 6, 18, 18), "#2c3a5c", depth=0)
        for hour, words in ((0, "06"), (6, "12"), (12, "18"), (18, "24"), (24, "06")):
            x = x0 + wide * hour
            c.line([(x, y1 + 6), (x, y1 + 20)], 3, INK)
            c.text(x, y1 + 42, words, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q50: movements ---------------------------------------------------------
def make_stimulus_movements(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f1f6ea")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 200
        if part == "trap":                                 # open trap, then shut on a fly
            for side in (0, 1):
                x, y = cx - 128 + 270 * side, cy + 30
                c.solid(smooth([(x - 14, y + 150), (x - 34, y + 96), (x - 10, y + 44), (x + 10, y + 44), (x + 34, y + 96), (x + 14, y + 150)], True), LEAF, depth=14, shadow=3, width=2.6, edge=STEM)
                if side == 0:
                    for s in (-1, 1):
                        lobe = [(0, 44), (s * 40, 34), (s * 92, -8), (s * 104, -70), (s * 70, -96), (s * 28, -50)]
                        for k in range(8):
                            t = k / 7
                            bx, by = x + s * (100 - 34 * t), y - 14 - 78 * t
                            c.line([(bx, by), (bx + s * (30 - 16 * t), by - 10 - 22 * t)], 6, STEM)
                            c.line([(bx, by), (bx + s * (30 - 16 * t), by - 10 - 22 * t)], 3.4, "#a9cf7a")
                        c.solid(smooth([(x + dx, y + dy) for dx, dy in lobe], True), "#d9606a", depth=22, shadow=4, width=3, edge=STEM)
                        for dx, dy in ((38, -10), (62, -34), (68, -62)):
                            c.line([(x + s * dx, y + dy), (x + s * (dx - 6), y + dy - 14)], 3, "#5a1a22")
                    c.solid(ellipse(x + 4, y - 112, 15, 10), "#3a3f46", depth=6, width=2)
                    for s in (-1, 1):
                        c.solid(place(ellipse(0, -13, 6, 13), x + 4, y - 116, 40 * s), "#d3dfe8", depth=3, width=1.6)
                else:
                    c.solid(smooth([(x, y + 46), (x - 40, y + 14), (x - 48, y - 40), (x - 24, y - 92), (x, y - 100), (x + 24, y - 92), (x + 48, y - 40), (x + 40, y + 14)], True), "#7fb552", depth=28, shadow=4, width=3, edge=STEM)
                    c.line(smooth([(x, y + 40), (x + 3, y - 20), (x, y - 98)]), 3.4, STEM)
                    for k in range(6):
                        dy = -92 + 17 * k
                        for s in (-1, 1):
                            c.line(smooth([(x + s * 6, y + dy), (x - s * 8, y + dy - 11), (x - s * 20, y + dy - 14)]), 4, "#a9cf7a")
            c.arrow([(cx - 6, cy + 4), (cx + 50, cy + 4)], 8, INK, 26)
        elif part == "tendril":                            # tendril round a stick
            c.tube([(cx + 90, py + 20), (cx + 90, py + 384)], 26, "#b98a5a", depth=10)
            stem = smooth([(cx - 150, py + 386), (cx - 138, py + 240), (cx - 150, py + 60)])
            c.line(stem, 22, STEM)
            c.tube(stem, 17, "#8cbf5a", depth=6)
            for turn, y in ((200, 110), (170, 220), (194, 316)):
                c.solid(place(smooth([(0, 0), (26, -22), (66, -19), (92, 0), (66, 19), (26, 22)], True), cx - 144, py + y, turn), LEAF, depth=12, shadow=2, width=2.4, edge=STEM)
            curl = smooth([(cx - 142, py + 270), (cx - 60, py + 278), (cx + 30, py + 252), (cx + 70, py + 238)])
            c.line(curl, 11, STEM)
            c.tube(curl, 7, "#a9cf7a", depth=3)
            for k in range(5):
                y = py + 230 - 34 * k
                line = smooth([(cx + 68, y + 8), (cx + 90, y + 12), (cx + 112, y - 4)])
                c.line(line, 11, STEM)
                c.tube(line, 7, "#a9cf7a", depth=3)
        elif part == "root":                               # seedling laid on its side
            c.solid(rounded(px + 6, py + 126, px + 570, py + 384, 20), "#cfa677", depth=0, width=1.6, edge="#a87c4c")
            line = smooth([(cx - 30, py + 196), (cx + 70, py + 200), (cx + 122, py + 236), (cx + 130, py + 356)])
            c.line(line, 23, "#8a7a4a")
            c.tube(line, 17, "#fbf3d8", depth=7)
            c.solid(smooth([(cx + 118, py + 342), (cx + 142, py + 342), (cx + 130, py + 372)], True), "#d9b45a", depth=6, width=2)
            shoot = smooth([(cx - 50, py + 192), (cx - 120, py + 184), (cx - 146, py + 130), (cx - 146, py + 50)])
            c.line(shoot, 19, STEM)
            c.tube(shoot, 14, "#a9cf7a", depth=5)
            for turn in (200, -20):
                c.solid(place(smooth([(0, 0), (22, -16), (54, -13), (74, 0), (54, 13), (22, 16)], True), cx - 146, py + 54, turn), LEAF, depth=9, shadow=2, width=2.2, edge=STEM)
            c.solid(ellipse(cx - 32, py + 196, 40, 30), "#a5682f", depth=18, shadow=3, width=2.8)
            c.arrow([(cx + 214, py + 180), (cx + 214, py + 300)], 9, "#6a4a1a", 28)
            c.text(cx + 214, py + 154, "g", 32, "#6a4a1a", italic=True)
        else:                                              # shoot grows to a window
            c.solid(rounded(px + 74, py + 74, px + 176, py + 286, 8), "#cfe9fa", depth=8, width=4, edge="#8a6a3a")
            c.line([(px + 125, py + 76), (px + 125, py + 284)], 5, "#8a6a3a")
            c.line([(px + 76, py + 180), (px + 174, py + 180)], 5, "#8a6a3a")
            for dy in (120, 180, 240):
                c.arrow([(px + 192, py + dy), (px + 252, py + dy)], 9, "#f2b52a", 26)
            x, y = cx + 130, py + 316
            line = smooth([(x, y), (x + 2, y - 90), (x - 26, y - 160), (x - 84, y - 214)])
            c.line(line, 19, STEM)
            c.tube(line, 14, "#a9cf7a", depth=5)
            for ax, ay, turn in ((x, y - 60, 10), (x, y - 76, 196), (x - 16, y - 142, -10), (x - 22, y - 150, 214), (x - 84, y - 214, 196), (x - 80, y - 212, 262)):
                c.solid(place(smooth([(0, 0), (22, -16), (54, -13), (74, 0), (54, 13), (22, 16)], True), ax, ay, turn), LEAF, depth=9, shadow=2, width=2.2, edge=STEM)
            c.solid([(x - 58, y), (x + 58, y), (x + 42, y + 64), (x - 42, y + 64)], "#c0683a", depth=16, shadow=4, width=3)
    _letters(c, corners)
    return c.save(spec.asset_id)
