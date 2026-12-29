"""Hormone receptors, calcium balance, the egg-cell line, the monthly cycle and the testis.

Drawn with the illustration kit from ``otk.sets._support.endocrine_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, LEADER, Canvas, blob, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels

NUCLEUS = "#7d55b0"


# ---- Q91: where the receptor sits -------------------------------------------

def _membrane(c: Canvas, px, y, gaps) -> None:
    for k in range(31):
        x = px + 24 + 17.6 * k
        if any(a < x < b for a, b in gaps):
            continue
        for side in (-1, 1):
            c.line([(x - 3, y + side * 15), (x - 4, y + side * 2)], 2.2, "#c79a4a")
            c.line([(x + 3, y + side * 15), (x + 4, y + side * 2)], 2.2, "#c79a4a")
            c.solid(ellipse(x, y + side * 20, 8, 8), "#f0c987", depth=5, width=1.5, edge="#a8782a")


def make_receptor_kinds(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    green, blue, violet = "#6fae7a", "#4f8fc4", "#8c6bb8"
    for part, (px, py) in zip(spec.parts, corners):
        y = py + 140
        c.shape([(px + 16, y), (px + 560, y), (px + 560, py + 375), (px + 16, py + 375)], "#fdf3e2", depth=0)
        if part == "g_protein":
            _membrane(c, px, y, ((px + 146, px + 302),))
            for k in range(7):
                c.solid(rounded(px + 153 + 20 * k, y - 34, px + 170 + 20 * k, y + 34, 8), green, depth=8, width=2)
            for k in range(6):
                side = -1 if k % 2 else 1
                x = px + 161 + 20 * k
                c.line(smooth([(x, y + side * 34), (x + 10, y + side * 48), (x + 20, y + side * 34)]), 4, mix(green, "#101820", 0.3))
            c.solid(ellipse(px + 222, y - 56, 19, 15), "#e0843a", depth=9, shadow=2, width=2)
            c.solid(blob(px + 244, y + 72, 46, 27, 0.05, 3), violet, depth=16, shadow=2, width=2.4)
            c.text(px + 244, y + 118, "G protein", 22)
            c.arrow([(px + 300, y + 72), (px + 366, y + 72)], 6, LEADER, 24)
            for k in range(9):
                c.solid(ellipse(px + 404 + 38 * (k % 3) + 9 * (k // 3 % 2), y + 48 + 30 * (k // 3), 9, 9), "#f0b92e", depth=5, width=1.8)
            c.text(px + 450, y + 146, "cAMP", 24, "#8a5f0c")
        elif part == "kinase":
            _membrane(c, px, y, ((px + 206, px + 296),))
            for side in (-1, 1):
                x = px + 251 + 24 * side
                c.solid(smooth([(x - side * 13, y - 48), (x + side * 24, y - 92), (x + side * 44, y - 72), (x + side * 13, y - 34)], True), blue, depth=12, width=2.2)
                c.solid(rounded(x - 11, y - 46, x + 11, y + 48, 8), blue, depth=9, width=2.2)
                c.solid(rounded(x - 20, y + 42, x + 20, y + 124, 14), mix(blue, "#ffffff", 0.25), depth=13, shadow=2, width=2.2)
                for dy in (62, 100):
                    c.solid(ellipse(x + side * 34, y + dy, 15, 15), "#f0b92e", depth=7, width=2)
                    c.text(x + side * 34, y + dy, "P", 19)
            c.solid(ellipse(px + 251, y - 82, 25, 17), "#e0843a", depth=10, shadow=2, width=2)
            c.arrow([(px + 346, y + 82), (px + 416, y + 82)], 6, LEADER, 24)
            c.text(px + 482, y + 82, "proteins", 22)
            c.text(px + 482, y + 110, "switched on", 22)
        elif part == "intracellular":
            _membrane(c, px, y, ())
            c.solid(ellipse(px + 352, y + 148, 176, 78), "#e6dcf4", depth=20, width=3, edge=NUCLEUS)
            for turn in (0, math.pi):
                c.line([(px + 214 + 3 * k, y + 176 + 13 * math.sin(k * 0.24 + turn)) for k in range(92)], 5, "#4f8fc4" if turn else "#c0483a")
            c.solid(smooth([(px + 304, y + 164), (px + 296, y + 118), (px + 330, y + 96), (px + 350, y + 120), (px + 374, y + 96), (px + 404, y + 120), (px + 394, y + 164)], True), green,
                    depth=17, shadow=2, width=2.4)
            for x, yy in ((px + 200, y - 66), (px + 262, y - 78), (px + 351, y + 110)):
                c.solid(ellipse(x, yy, 18, 14), "#e0843a", depth=9, shadow=1, width=2)
            c.arrow(smooth([(px + 208, y - 46), (px + 236, y + 36), (px + 318, y + 88)]), 6, LEADER, 24)
            c.text(px + 464, y + 138, "DNA", 23, "#2f5f94")
        else:
            _membrane(c, px, y, ((px + 226, px + 322),))
            for side in (-1, 1):
                x = px + 274 + 30 * side
                c.solid(smooth([(x - 15, y - 52), (x + 15, y - 52), (x + 17, y), (x + 13, y + 46), (x - 13, y + 46), (x - 17, y)], True), "#d9704a", depth=15, shadow=2, width=2.4)
                c.solid(ellipse(x + side * 9, y - 62, 15, 12), "#e0b13a", depth=7, width=2)
            for x, yy in ((px + 250, y - 94), (px + 296, y - 104), (px + 340, y - 84), (px + 274, y - 24), (px + 274, y + 26), (px + 230, y + 142), (px + 330, y + 150), (px + 276, y + 172)):
                c.solid(ellipse(x, yy, 11, 11), "#5fb0d9", depth=6, width=1.8)
            c.arrow([(px + 274, y + 52), (px + 274, y + 122)], 6, LEADER, 24)
            c.text(px + 410, y + 146, "Na⁺", 25, "#2f6f94")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q92: keeping calcium steady --------------------------------------------

def make_calcium_balance(spec) -> Path:
    c = Canvas(1200, 830)
    teal, pink = "#2f8f86", "#a84a8a"
    # Blood across the middle.
    c.solid(rounded(60, 372, 1140, 462, 45), "#e9897a", depth=26, shadow=5, width=3, edge="#8a3226")
    for x, yy, tilt in ((112, 402, -14), (300, 434, 0), (404, 400, 14), (800, 434, -14), (906, 400, 0), (1092, 432, 14)):
        c.solid(ellipse(x, yy, 22, 14, tilt), "#c0392b", depth=9, width=1.8)
    c.text(600, 417, "Ca²⁺ in blood", 32, "#ffffff")
    # Back of the thyroid with the four small glands.
    for side in (-1, 1):
        c.solid(smooth([(600 + side * 18, 170), (600 + side * 60, 70), (600 + side * 112, 60), (600 + side * 128, 150), (600 + side * 92, 246), (600 + side * 40, 240)], True),
                "#d98a7a", depth=30, shadow=4, width=2.6, edge="#8a4236")
    c.solid(rounded(560, 170, 640, 214, 16), "#d98a7a", depth=16, width=2.4, edge="#8a4236")
    for x, yy in ((534, 118), (666, 118), (540, 204), (660, 204)):
        c.solid(ellipse(x, yy, 17, 21), "#f0c04a", depth=12, shadow=1, width=2.4, edge="#8a5f0c")
    # The hormone goes to bone and kidney.
    for path in ([(470, 150), (330, 150), (244, 196)], [(730, 150), (880, 150), (980, 186)]):
        c.arrow(smooth(path), 7, pink, 28)
    c.text(352, 118, "PTH", 28, pink)
    c.text(838, 116, "PTH", 28, pink)
    # Bone with a large cell eating into it.
    c.solid(smooth([(24, 262), (90, 250), (132, 278), (196, 316), (262, 286), (310, 252), (352, 262), (352, 340), (24, 340)]) + [(24, 262)], "#f3e6c8", depth=22, shadow=4, width=2.8,
            edge="#a88f5a")
    for x, yy in ((62, 304), (122, 322), (302, 306), (262, 326)):
        c.solid(ellipse(x, yy, 13, 6), "#b98a5a", depth=3, width=1.4)
    c.solid(smooth([(118, 262), (146, 216), (204, 204), (260, 222), (284, 260), (262, 284), (240, 278), (222, 304), (204, 296), (186, 310), (168, 286), (146, 288)], True), "#c9a5dc",
            depth=28, shadow=3, width=2.6, edge="#6a4a8c")
    for x, yy in ((166, 246), (200, 234), (236, 250)):
        c.solid(ellipse(x, yy, 14, 12), NUCLEUS, depth=7, width=1.5)
    # A kidney tubule carrying urine away.
    c.line(smooth([(860, 246), (960, 262), (1060, 242), (1138, 252)]), 91, "#a8782a")
    c.tube(smooth([(864, 246), (960, 262), (1060, 242), (1134, 252)]), 84, "#f0d58a", depth=22)
    c.line(smooth([(866, 246), (960, 262), (1060, 242), (1132, 252)]), 40, "#fdf6dc")
    for k in range(8):
        for side in (-1, 1):
            x = 884 + 34 * k
            c.solid(ellipse(x, 252 + side * 31 + (6 if 1 < k < 4 else -5 if 4 < k < 7 else 0), 8, 7), NUCLEUS, depth=4, width=1.2)
    # A loop of intestine with folds.
    c.solid(smooth([(330, 640), (470, 566), (640, 560), (800, 580), (880, 660), (820, 754), (640, 782), (450, 772), (344, 718)], True), "#e9a08c", depth=36, shadow=5, width=2.8,
            edge="#8a4236")
    c.solid(ellipse(612, 671, 210, 68), "#fdeee6", depth=0, width=2.4, edge="#a8604c")
    for k in range(15):                                    # folds standing on the wall
        x = 444 + 24 * k
        for side in (-1, 1):
            wall = 671 + side * 68 * math.sqrt(1 - ((x - 612) / 210) ** 2)
            tip = wall - side * 34
            c.solid(rounded(x - 8, min(wall + side * 5, tip), x + 8, max(wall + side * 5, tip), 7), "#e9a08c", depth=5, width=1.6, edge="#a8604c")
    # Calcium moving into the blood.
    for (ax, ay), (bx, by), tx, ty in (((200, 326), (200, 384), 262, 356), ((1010, 312), (1010, 384), 1074, 344), ((600, 552), (600, 468), 664, 512)):
        c.arrow([(ax, ay), (bx, by)], 8, teal, 30)
        c.text(tx, ty, "Ca²⁺", 27, teal)
    tips = {"parathyroid": ((534, 118), (430, 46)), "osteoclast": ((146, 240), (70, 160)), "tubule": ((1060, 206), (1110, 100)), "intestine": ((850, 650), (980, 600))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q93: chromosomes on the way to an egg ----------------------------------

def _chromosome(c: Canvas, x, y, size, turn, colour, double) -> None:
    def strand(bend, off):
        points = []
        for t in (-1, -0.5, 0, 0.5, 1):
            u, v = size * t, off + bend * abs(t) ** 1.4
            a = math.radians(turn)
            points.append((x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)))
        c.line(smooth(points), 17, mix(colour, "#101820", 0.45))
        c.tube(smooth(points), 13, colour, depth=6)
    if double:
        strand(-15, -5)
        strand(15, 5)
    else:
        strand(9, 0)
    c.solid(ellipse(x, y, 7, 7), "#f7f2dc", depth=3, width=1.8)


def make_egg_line(spec) -> Path:
    from otk.sets._support.endocrine_diagrams import EGG_LINE
    c = Canvas(1200, 830)
    corners = _panels(c)
    red, blue = "#d9543f", "#3f7fc4"
    for part, (px, py) in zip(spec.parts, corners):
        count, strands = EGG_LINE[part]
        cx, cy = px + 300, py + 200
        c.solid(ellipse(cx, cy, 178, 172), "#fbe6c4", depth=36, shadow=6, width=3, edge="#b98a4a")
        for k in range(26):                                # grains of yolk near the edge
            a = 2 * math.pi * k / 26
            c.shape(ellipse(cx + 158 * math.cos(a), cy + 152 * math.sin(a), 6, 6), "#e9bd72", depth=0)
        c.solid(ellipse(cx, cy, 136, 130), "#fff8ea", depth=0, width=2.2, edge="#c9a56a")
        sizes = (46, 34, 23)
        if count == 6 and strands == 2:                    # pairs lie together
            for k, size in enumerate(sizes):
                y = cy - 76 + 74 * k
                _chromosome(c, cx - size - 10, y, size, 6, red, True)
                _chromosome(c, cx + size + 10, y, size, -6, blue, True)
        elif count == 6:
            for (dx, dy, turn), size, colour in zip(((-60, -66, 30), (58, 58, -24), (62, -58, 70), (-66, 24, -60), (4, 0, 15), (-24, 88, 5)), (46, 46, 34, 34, 23, 23),
                                                    (red, blue, red, blue, red, blue)):
                _chromosome(c, cx + dx, cy + dy, size, turn, colour, False)
        else:
            for (dx, dy, turn), size, colour in zip(((-24, -64, 12), (28, 12, -14), (-20, 76, 8)), sizes, (red, blue, red)):
                _chromosome(c, cx + dx, cy + dy, size, turn, colour, strands == 2)
            c.solid(ellipse(cx + 198, cy - 116, 31, 29), "#fbe6c4", depth=13, shadow=2, width=2.4, edge="#b98a4a")
            c.solid(ellipse(cx + 198, cy - 116, 13, 12), "#a58ac4", depth=6, width=1.4)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q94: hormones over a month ---------------------------------------------

def make_cycle_hormones(spec) -> Path:
    c = Canvas(1200, 860)
    left, right, top, base = 100, 1130, 70, 560

    def at(day, level):
        return left + (right - left) * day / 28, base - (base - top) * level

    def bump(day, middle, wide, tall):
        return tall * math.exp(-((day - middle) / wide) ** 2)
    curves = {"fsh": ("#3f9a5a", lambda d: 0.17 + bump(d, 3, 4, 0.13) + bump(d, 13, 1.3, 0.22) + bump(d, 28, 2, 0.06)),
              "lh": ("#3f7fc4", lambda d: 0.09 + bump(d, 13.2, 1.15, 0.86)),
              "estrogen": ("#d9543f", lambda d: 0.05 + bump(d, 11.8, 3.0 if d < 11.8 else 1.7, 0.72) + bump(d, 21, 3.6, 0.38)),
              "progesterone": ("#8c5fc0", lambda d: 0.03 + bump(d, 21.5, 3.7, 0.74))}
    for day in (0, 7, 14, 21, 28):
        x, _ = at(day, 0)
        c.line([(x, top), (x, base)], 1.8, "#d9dfe6")
        c.text(x, base + 30, str(day), 25)
    for _name, (colour, level) in curves.items():
        c.line([at(k / 8, level(k / 8)) for k in range(225)], 6.5, colour)
    c.line([(left, top - 6), (left, base), (right, base)], 4, INK)
    c.text(196, 34, "Level in blood", 26)
    # The lining of the womb over the same days.
    def thick(day):
        points = ((0, 74), (4, 20), (7, 32), (14, 82), (22, 112), (26, 112), (28, 78))
        for (a, u), (b, v) in zip(points, points[1:]):
            if a <= day <= b:
                return u + (v - u) * (day - a) / (b - a)
        return 78
    floor = 800
    ridge = [(at(k / 4, 0)[0], floor - thick(k / 4) - 3 * math.sin(k * 1.3)) for k in range(113)]
    c.solid(ridge + [(right, floor), (left, floor)], "#efa0a8", depth=14, shadow=2, width=2.4, edge="#a84a58")
    for k in range(1, 27):
        x, tall = at(k + 0.4, 0)[0], thick(k + 0.4)
        if tall > 36:
            c.line(smooth([(x, floor - 4), (x + 4, floor - tall * 0.45), (x - 2, floor - tall + 10)], steps=5), 3.4, "#c0606e", 0.75)
    c.solid(rounded(left, floor, right, floor + 20, 4), "#c9706a", depth=6, width=2)
    c.text(330, 664, "Lining of the womb", 25, "#a84a58")
    c.text(640, base + 64, "Day of the cycle", 25)
    tips = {"fsh": (3, (190, 300)), "lh": (13.2, (730, 70)), "estrogen": (9.6, (320, 170)), "progesterone": (24.4, (1070, 170))}
    for i, part in enumerate(spec.parts):
        day, where = tips[part]
        c.label(at(day, curves[part][1](day)), where, str(i + 1))
    return c.save(spec.asset_id)


# ---- Q98: a tubule of the testis and four hormones --------------------------

def make_testis_cases(spec) -> Path:
    from otk.sets._support.endocrine_diagrams import TESTIS_CASES
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 166, py + 218
        big = 112 if part == "pituitary_damage" else 138
        c.solid(ellipse(cx, cy, big, big), "#f6d9c4", depth=18, shadow=5, width=5, edge="#a86a4a")
        c.solid(ellipse(cx, cy, 34, 34), "#fffaf2", depth=0, width=1.6, edge="#d9b49a")
        for k in range(8):                                 # tall supporting cells
            a = 2 * math.pi * k / 8
            ux, uy = math.cos(a), math.sin(a)
            wide = 23 if part != "sertoli_damage" else 13
            base_at, tip = big - 6, 40
            pale = "#8fc4b8" if part != "sertoli_damage" else "#b9b4ac"
            c.solid(smooth([(cx + ux * base_at - uy * wide, cy + uy * base_at + ux * wide), (cx + ux * base_at + uy * wide, cy + uy * base_at - ux * wide),
                            (cx + ux * tip + uy * 5, cy + uy * tip - ux * 5), (cx + ux * tip - uy * 5, cy + uy * tip + ux * 5)], True), pale, depth=9, width=1.8,
                    edge=mix(pale, "#101820", 0.4))
            c.solid(ellipse(cx + ux * (big - 32), cy + uy * (big - 32), 9, 9), "#2f6a5f" if part != "sertoli_damage" else "#8a857c", depth=4, width=1.2)
            b = a + math.pi / 8
            rows = {"healthy": ((big - 16, 11, "#b98ad9"), (big - 42, 13, "#d98ab4"), (big - 68, 8, "#e9b04a")), "leydig_damage": ((big - 16, 11, "#b98ad9"),),
                    "pituitary_damage": ((big - 16, 10, "#b98ad9"),), "sertoli_damage": ()}[part]
            for rad, r, colour in rows:
                c.solid(ellipse(cx + rad * math.cos(b), cy + rad * math.sin(b), r, r), colour, depth=6, width=1.5)
                c.shape(ellipse(cx + rad * math.cos(b), cy + rad * math.sin(b), r * 0.45, r * 0.45), "#5a3480", depth=0)
            if part == "healthy":                          # sperm with their tails in the middle
                hx, hy = cx + 32 * math.cos(b), cy + 32 * math.sin(b)
                c.line(smooth([(hx, hy), (cx + 19 * math.cos(b + 0.4), cy + 19 * math.sin(b + 0.4)), (cx + 6 * math.cos(b), cy + 6 * math.sin(b))], steps=5), 2.4, "#3f5f94")
                c.solid(ellipse(hx, hy, 6, 4, math.degrees(b)), "#3f5f94", depth=3, width=1)
        for dx, dy in ((-120, 126), (134, 126)):    # cells between the tubules
            pale = part == "leydig_damage"
            size = 0.62 if part == "pituitary_damage" else 1
            for ex, ey in ((0, 0), (-21, 17), (19, 20)):
                c.solid(ellipse(cx + dx + ex * size, cy + dy + ey * size, 17 * size, 15 * size), "#c9c4bc" if pale else "#f0a04a", depth=8, width=1.8,
                        edge="#8a857c" if pale else "#9c5a14")
                c.shape(ellipse(cx + dx + ex * size, cy + dy + ey * size, 5.5 * size, 5.5 * size), "#8a857c" if pale else "#6a3a0c", depth=0)
        x0, floor, scale = px + 360, py + 316, 1.06
        c.text(px + 456, py + 36, "healthy = 100", 20, "#5b6876")
        for value in (0, 100, 200):
            y = floor - scale * value
            c.line([(x0, y), (px + 556, y)], 3 if value == 100 else 1.6, "#8b98a6" if value == 100 else "#d5dbe2")
            c.text(x0 - 22, y, str(value), 17, "#5b6876")
        for k, (name, value, colour) in enumerate(zip(("FSH", "LH", "T", "Inh."), TESTIS_CASES[part], ("#3f9a5a", "#3f7fc4", "#d9704a", "#8c6bb8"))):
            x = x0 + 28 + 47 * k
            c.solid(rounded(x - 16, floor - scale * value, x + 16, floor, 6), colour, depth=10, shadow=2, width=2)
            c.text(x, floor + 24, name, 19, mix(colour, "#101820", 0.35))
        c.line([(x0, floor), (px + 556, floor)], 3.5, INK)
    _letters(c, corners)
    return c.save(spec.asset_id)
