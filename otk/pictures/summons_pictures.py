"""Hormones and their receptors, what sets glands off, thyroid tests, the liver and thin air.

Drawn with the illustration kit from ``otk.sets._support.summons_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

VIOLET, VIOLET_EDGE = "#8a6fc0", "#4a2f7a"


def _diamond(c, x, y, tone, r=11):
    c.solid([(x, y - r), (x + r, y), (x, y + r), (x - r, y)], tone, depth=4, width=1.8)


def _vessel(c, x0, x1, y, half=34):
    c.solid(rounded(x0, y - half, x1, y + half, half), "#f3a79f", depth=12, shadow=2, width=3, edge="#a53a3a")
    for k in range(int((x1 - x0) // 92)):
        c.solid(ellipse(x0 + 52 + 92 * k, y + (9 if k % 2 else -9), 17, 13), "#d9473f", depth=5, width=1.8, edge="#7a1a18")


# ---- Q93: hormones and their targets ----------------------------------------
def make_hormone_targets(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7f9fc")
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 312
        if part == "two_makers":                           # the same hormone from brain and pancreas
            c.solid(smooth([(px + 90, py + 118), (px + 110, py + 46), (px + 184, py + 22), (px + 254, py + 52), (px + 272, py + 112), (px + 228, py + 152), (px + 140, py + 156)], True), "#f2b8b4", depth=17, shadow=3, width=3, edge="#a5524e")
            for pts in ([(128, 84), (160, 66), (192, 82)], [(196, 52), (222, 74), (246, 72)], [(120, 122), (164, 108), (206, 124)]):
                c.line(smooth([(px + x, py + y) for x, y in pts]), 3.4, "#a5524e")
            c.solid(ellipse(px + 190, py + 146, 19, 15), "#e8a53a", depth=6, width=2.4, edge="#7a4a0a")
            c.solid(smooth([(px + 344, py + 96), (px + 376, py + 52), (px + 430, py + 70), (px + 498, py + 60), (px + 556, py + 82), (px + 520, py + 112), (px + 442, py + 116), (px + 396, py + 146), (px + 354, py + 138)], True), "#f0cf7a", depth=15, shadow=3, width=3, edge="#8a6414")
            for k in range(7):
                c.solid(ellipse(px + 372 + 25 * k, py + 96 - 9 * (k % 2) - (6 if k > 3 else 0), 9, 9), "#e8a53a", depth=3, width=1.6, edge="#7a4a0a")
            _vessel(c, px + 70, px + 556, py + 304)
            for x in (px + 190, px + 440):
                c.arrow([(x, py + 178), (x, py + 252)], 8, INK, 24)
                for dx, dy in ((-34, 0), (32, -16), (-30, 38), (36, 26)):
                    _diamond(c, x + dx, py + 196 + dy, "#2f9f8a")
            for k in range(6):
                _diamond(c, px + 104 + 84 * k, py + 304 + (15 if k % 2 else -15), "#2f9f8a")
            continue
        body = "#f7dcb0"
        c.solid(rounded(px + 122, py + 118, px + 552, py + 372, 60), body, depth=20, shadow=4, width=4, edge="#8a5a1c")
        c.solid(ellipse(cx + 48, py + 276, 116, 72), "#efe6f7", depth=9, width=3, edge="#6a4f94")
        c.line(smooth([(cx - 38, py + 282), (cx - 4, py + 262), (cx + 30, py + 290), (cx + 66, py + 264), (cx + 100, py + 288), (cx + 132, py + 270)]), 6, VIOLET_EDGE)
        if part == "inside":                               # slips through, meets its receptor on the DNA
            for x, y in ((190, 42), (262, 66), (396, 38), (470, 70)):
                c.solid(ellipse(px + x, py + y, 14, 14), "#e8762a", depth=5, width=2)
            c.arrow([(px + 262, py + 92), (px + 298, py + 206)], 6, "#e8762a", 19)
            c.solid([(cx + 6, py + 232), (cx + 24, py + 256), (cx + 44, py + 256), (cx + 62, py + 232), (cx + 70, py + 268), (cx - 2, py + 268)], VIOLET, depth=6, width=2.4, edge=VIOLET_EDGE)
            c.solid(ellipse(cx + 34, py + 240, 14, 14), "#e8762a", depth=5, width=2)
        else:
            match = part == "surface"
            for k in range(3):
                x = px + 206 + 126 * k
                if match:
                    c.solid([(x - 27, py + 92), (x, py + 119), (x + 27, py + 92), (x + 27, py + 150), (x - 27, py + 150)], "#2f6fc0", depth=7, width=2.6, edge="#1a3a70")
                    _diamond(c, x, py + 90 if k < 2 else py + 40, "#d0304a", 23)
                else:
                    c.solid([(x - 27, py + 92), (x - 15, py + 92), (x - 15, py + 114), (x + 15, py + 114), (x + 15, py + 92), (x + 27, py + 92), (x + 27, py + 150), (x - 27, py + 150)], "#9aa8b4", depth=7, width=2.6, edge="#4f5a64")
                    _diamond(c, x + (44 if k % 2 else -4), py + 44 + 14 * (k % 2), "#d0304a", 23)
            if match:
                c.arrow(smooth([(px + 206, py + 162), (px + 200, py + 220), (px + 236, py + 262)]), 7, "#2f6fc0", 22)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q94: what sets a gland off ---------------------------------------------
def make_gland_triggers(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fbf8f4")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "hormone":                              # pituitary hormone on the thyroid
            c.solid([(px + 122, py + 24), (px + 168, py + 24), (px + 154, py + 76), (px + 136, py + 76)], "#f2b8b4", depth=6, width=2.6, edge="#a5524e")
            c.solid(ellipse(px + 136, py + 116, 46, 43), "#e8908a", depth=14, shadow=2, width=3, edge="#8a3a34")
            c.solid(ellipse(px + 186, py + 112, 25, 33), "#f2b8b4", depth=9, width=2.6, edge="#8a3a34")
            for k in range(8):
                t = k / 7
                _diamond(c, px + 196 + 166 * t, py + 152 + 78 * t + 14 * (k % 2), "#2f6fc0", 12)
            c.arrow(smooth([(px + 214, py + 200), (px + 268, py + 246), (px + 330, py + 262)]), 7, INK, 22)
            c.solid(rounded(px + 424, py + 60, px + 478, py + 374, 18), "#dbe6ee", depth=12, width=2.8, edge="#6a7f90")
            for k in range(7):
                c.line([(px + 430, py + 86 + 42 * k), (px + 472, py + 86 + 42 * k)], 6, "#a9bccb")
            lobe = place(smooth([(8, 36), (0, -8), (28, -66), (62, -84), (80, -30), (70, 40), (40, 66)], True), px + 451, py + 238)
            for side in (lobe, [(2 * (px + 451) - x, y) for x, y in lobe]):
                c.solid(side, "#c0504a", depth=16, shadow=2, width=3, edge="#6a1f1c")
        elif part == "blood":                              # sugar rising in the blood
            _vessel(c, px + 96, px + 560, py + 92, 44)
            for k in range(13):
                x, y = px + 126 + 34 * k, py + 92 + (24 if k % 3 == 0 else -22 if k % 3 == 1 else 4)
                c.solid([(x + 11 * math.cos(math.radians(60 * j)), y + 11 * math.sin(math.radians(60 * j))) for j in range(6)], "#f2c230", depth=4, width=1.8, edge="#7a5414")
            c.arrow([(px + 316, py + 148), (px + 316, py + 212)], 9, INK, 26)
            c.solid(smooth([(px + 134, py + 300), (px + 166, py + 236), (px + 238, py + 262), (px + 340, py + 246), (px + 520, py + 266), (px + 486, py + 312), (px + 336, py + 316), (px + 226, py + 362), (px + 152, py + 354)], True), "#f0cf7a", depth=20, shadow=4, width=3.2, edge="#8a6414")
            for k in range(9):
                c.solid(ellipse(px + 184 + 36 * k, py + 294 - 12 * (k % 2), 12, 12), "#4f8fd0", depth=4, width=1.8)
        elif part == "nerve":                              # a nerve running to the adrenal gland
            c.solid(smooth([(px + 372, py + 214), (px + 440, py + 190), (px + 512, py + 238), (px + 528, py + 312), (px + 490, py + 370), (px + 420, py + 376), (px + 396, py + 330), (px + 408, py + 292), (px + 376, py + 256)], True), "#b9504a", depth=22, shadow=4, width=3.2, edge="#6a1f1c")
            c.solid(smooth([(px + 372, py + 196), (px + 392, py + 124), (px + 448, py + 98), (px + 506, py + 132), (px + 532, py + 216), (px + 478, py + 184), (px + 430, py + 178)], True), "#f0c25a", depth=16, shadow=2, width=3, edge="#8a6414")
            c.solid(smooth([(px + 408, py + 172), (px + 424, py + 138), (px + 456, py + 130), (px + 490, py + 162), (px + 446, py + 160)], True), "#b9707a", depth=7, width=2.2, edge="#6a2a34")
            nerve = smooth([(px + 142, py + 112), (px + 220, py + 172), (px + 302, py + 128), (px + 404, py + 152)])
            c.line(nerve, 14, "#7a5a14")
            c.line(nerve, 8, "#f7dc7a")
            star = []
            for k in range(14):
                a, r = 2 * math.pi * k / 14, 54 if k % 2 else 31
                star.append((px + 132 + r * math.cos(a), py + 106 + r * math.sin(a)))
            c.solid(smooth(star, True), "#f7dc7a", depth=13, shadow=2, width=2.8, edge="#7a5a14")
            c.solid(ellipse(px + 132, py + 106, 13, 13), VIOLET, depth=4, width=1.8)
            for x in (230, 316):
                c.solid([(px + x, py + 62), (px + x + 24, py + 62), (px + x + 11, py + 88), (px + x + 28, py + 88), (px + x - 8, py + 128), (px + x + 4, py + 98), (px + x - 10, py + 98)], "#f0a81a", depth=4, width=2, edge="#7a4a0a")
        else:                                              # night, eye and pineal gland
            c.solid(rounded(px + 86, py + 24, px + 556, py + 376, 24), "#25345f", depth=0, width=2, edge="#16203f")
            c.solid(ellipse(px + 158, py + 92, 38, 38), "#fbf3cf", depth=5, width=1.6, edge="#d9c98a")
            c.solid(ellipse(px + 175, py + 82, 34, 34), "#25345f", depth=0, width=0.1, edge="#25345f")
            for x, y in ((236, 58), (118, 174), (206, 142), (520, 60), (134, 338), (530, 336)):
                c.solid(ellipse(px + x, py + y, 3, 3), "#ffffff", depth=0, width=0.6, edge="#ffffff")
            c.solid(smooth([(px + 264, py + 200), (px + 284, py + 116), (px + 372, py + 74), (px + 478, py + 98), (px + 528, py + 186), (px + 502, py + 262), (px + 424, py + 280), (px + 344, py + 268), (px + 290, py + 254)], True), "#f2b8b4", depth=22, shadow=3, width=3.2, edge="#a5524e")
            for pts in ([(306, 160), (352, 130), (394, 152)], [(400, 110), (440, 136), (486, 132)], [(318, 214), (356, 196), (388, 214)], [(436, 240), (470, 218), (502, 228)]):
                c.line(smooth([(px + x, py + y) for x, y in pts]), 3.6, "#a5524e")
            c.solid(ellipse(px + 432, py + 192, 19, 15), "#e8a53a", depth=6, width=2.4, edge="#7a4a0a")
            c.solid(ellipse(px + 200, py + 270, 42, 40), "#ffffff", depth=10, width=2.8, edge="#5a6a78")
            c.solid(ellipse(px + 172, py + 270, 13, 21), "#5f8fc0", depth=4, width=1.8)
            path = smooth([(px + 242, py + 272), (px + 318, py + 266), (px + 372, py + 216), (px + 410, py + 194)])
            c.line(path, 9, "#7a5a14")
            c.line(path, 4.6, "#f7dc7a")
            for k in range(5):
                _diamond(c, px + 452 + 12 * (k % 2), py + 214 + 32 * k, "#9fd8e8", 10)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q95: blood tests of thyroid patients -----------------------------------
def make_thyroid_blood_tests(spec) -> Path:
    from otk.sets._support.summons_diagrams import TESTS
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfcfd")
    for part, (px, py) in zip(spec.parts, corners):
        x0, x1, base, unit = px + 106, px + 552, py + 330, 1.12
        level = base - 100 * unit
        c.solid([(x0, level - 22), (x1, level - 22), (x1, level + 22), (x0, level + 22)], "#d5ecd2", depth=0, width=0.1, edge="#d5ecd2")
        for k in range(18):
            c.line([(x0 + 25 * k, level), (x0 + 25 * k + 13, level)], 3, "#4f8a4a")
        for x, value, tone, name in zip((px + 216, px + 442), TESTS[part], ("#e8762a", "#2f6fc0"), ("thyroxine", "TSH")):
            c.solid([(x - 52, base - value * unit), (x + 52, base - value * unit), (x + 52, base), (x - 52, base)], tone, depth=14, shadow=2, width=2.8, edge=mix(tone, "#101418", 0.5))
            c.text(x, py + 358, name, 28)
        c.line([(x0, py + 48), (x0, base), (x1, base)], 4, INK)
    c.solid(rounded(420, 844, 464, 870, 6), "#d5ecd2", depth=0, width=2, edge="#4f8a4a")
    c.text(638, 857, "normal level in blood", 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q96: messages to a liver cell ------------------------------------------
def make_liver_signals(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fdf8f4")

    def sugar(x, y, r=11):
        c.solid([(x + r * math.cos(math.radians(60 * j)), y + r * math.sin(math.radians(60 * j))) for j in range(6)], "#f2c230", depth=4, width=1.8, edge="#7a5414")

    def glycogen(x, y):
        for a in range(0, 360, 60):
            pts = [(x + r * math.cos(math.radians(a + 9 * math.sin(r / 9))), y + r * math.sin(math.radians(a + 9 * math.sin(r / 9)))) for r in (18, 36, 54)]
            c.line([(x, y), *pts], 4, "#7a5414")
            for q in pts:
                sugar(*q, 10)
        c.solid(ellipse(x, y, 11, 11), VIOLET, depth=4, width=1.8)
    for part, (px, py) in zip(spec.parts, corners):
        x0, x1 = px + 264, px + 556
        c.solid(rounded(x0, py + 24, x1, py + 372, 34), "#d99a86", depth=22, shadow=4, width=3.6, edge="#7a3a2a")
        c.solid(rounded(x0 + 13, py + 37, x1 - 13, py + 359, 26), "#f3cfc0", depth=0, width=1.6, edge="#b9806a")
        gx = px + 134
        if part in ("glucagon", "insulin"):                # pancreas
            c.solid(place(smooth([(-80, 16), (-62, -30), (-14, -12), (40, -24), (88, -8), (66, 16), (0, 18), (-44, 46), (-74, 42)], True), gx, py + 188), "#f0cf7a", depth=14, shadow=2, width=3, edge="#8a6414")
            tone = "#d0304a" if part == "glucagon" else "#2f6fc0"
            for k in range(5):
                c.solid(ellipse(gx - 54 + 25 * k, py + 188 - 7 * (k % 2), 9, 9), tone, depth=3, width=1.6)
        else:                                              # adrenal gland on its kidney
            c.solid(place(smooth([(-52, 40), (-10, 24), (38, 46), (50, 104), (18, 150), (-30, 150), (-34, 104), (-54, 78)], True), gx, py + 172), "#b9504a", depth=17, shadow=2, width=3, edge="#6a1f1c")
            outer, core = ("#f7e3b0", "#c0407a") if part == "epinephrine" else ("#e8902a", "#f0dcd8")
            c.solid(place(smooth([(-62, 34), (-44, -28), (0, -50), (46, -26), (64, 48), (20, 18), (-24, 16)], True), gx, py + 172), outer, depth=11, shadow=2, width=3, edge="#7a4a0a")
            c.solid(place(smooth([(-32, 4), (-14, -20), (14, -20), (34, 8), (0, 0)], True), gx, py + 172), core, depth=5, width=2.2, edge="#6a2a34")
            tone = "#c0407a" if part == "epinephrine" else "#e8902a"
        for k in range(4):
            _diamond(c, px + 206 + 15 * k, py + 116 - 13 * (k % 2), tone, 10)
        c.arrow([(px + 196, py + 146), (px + 258, py + 146)], 6, INK, 18)
        if part in ("glucagon", "epinephrine"):
            glycogen(px + 372, py + 150)
            c.arrow([(px + 402, py + 222), (px + 436, py + 268)], 8, INK, 24)
            for x, y in ((452, 292), (484, 264), (490, 318), (424, 322), (520, 292)):
                sugar(px + x, py + y, 13)
            c.arrow([(px + 520, py + 330), (px + 520, py + 384)], 8, "#c0202a", 22)
        elif part == "insulin":
            for x, y in ((330, 72), (364, 92), (312, 104)):
                sugar(px + x, py + y, 13)
            c.arrow([(px + 380, py + 122), (px + 408, py + 160)], 8, INK, 24)
            glycogen(px + 444, py + 252)
        else:
            for k, tone_ in enumerate(("#4fa05a", "#8a6fc0", "#2f9fc0", "#c0407a")):
                c.solid(rounded(px + 306 + 58 * k, py + 74 + 12 * (k % 2), px + 346 + 58 * k, py + 102 + 12 * (k % 2), 12), tone_, depth=6, width=2)
            c.arrow([(px + 412, py + 142), (px + 412, py + 214)], 9, INK, 26)
            for x, y in ((352, 256), (404, 248), (456, 262), (380, 302), (436, 308)):
                sugar(px + x, py + y, 14)
            c.arrow([(px + 412, py + 330), (px + 412, py + 384)], 8, "#c0202a", 22)
    sugar(300, 857, 14)
    c.text(382, 857, "glucose", 27)
    c.solid(rounded(530, 844, 572, 870, 11), "#4fa05a", depth=5, width=2)
    c.text(664, 857, "amino acid", 27)
    _diamond(c, 812, 857, "#d0304a", 13)
    c.text(906, 857, "hormone", 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q97: organs in thin air ------------------------------------------------
def make_altitude_organs(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f3f8fc")

    def cell(x, y, tone="#d9473f", size=1.0):
        c.solid(ellipse(x, y, 19 * size, 14 * size), tone, depth=6, width=2, edge="#7a1a18")
        c.solid(ellipse(x, y, 8 * size, 5 * size), mix(tone, "#5a1010", 0.25), depth=0, width=0.1, edge=mix(tone, "#5a1010", 0.25))
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 262, py + 196
        if part == "kidney":
            bean = smooth([(-64, -128), (22, -146), (92, -84), (108, 14), (74, 112), (-4, 146), (-72, 116), (-76, 58), (-36, 20), (-36, -26), (-80, -62)], True)
            c.solid(place(bean, cx, cy), "#b9504a", depth=26, shadow=5, width=3.4, edge="#6a1f1c")
            c.solid(place(bean, cx + 3, cy, 0, 0.84), "#e8a093", depth=0, width=2, edge="#a5524e")
            for a in (-70, -36, 0, 36, 70):
                u, v = cx + 58 * math.cos(math.radians(a)), cy + 92 * math.sin(math.radians(a))
                c.solid(place([(26, -21), (26, 21), (-20, 0)], u, v, a), "#b9504a", depth=5, width=2, edge="#7a2a24")
            c.line(smooth([(cx - 30, cy + 4), (cx - 72, cy + 40), (cx - 92, cy + 160)]), 19, "#8a6414")
            c.line(smooth([(cx - 30, cy + 4), (cx - 72, cy + 40), (cx - 92, cy + 160)]), 12, "#f2d98a")
            for k in range(7):
                _diamond(c, px + 408 + 26 * (k % 4) + 13 * (k // 4), py + 168 + 40 * (k // 4) + 12 * (k % 2), "#8a4fb0", 12)
            c.arrow([(px + 398, py + 262), (px + 532, py + 262)], 8, INK, 24)
        elif part == "marrow":
            c.solid(rounded(px + 92, py + 86, px + 420, py + 306, 40), "#f3ead6", depth=22, shadow=4, width=3.4, edge="#8a7a5a")
            c.solid(rounded(px + 92, py + 124, px + 424, py + 268, 24), "#c0443c", depth=12, width=2.6, edge="#7a1f1c")
            for k in range(22):
                x, y = px + 124 + 38 * (k % 8) + 17 * (k // 8 % 2), py + 152 + 42 * (k // 8) + 6 * (k * 2 % 3)
                c.solid(ellipse(x, y, 12, 12), ("#f2d9d4", "#8a6fc0", "#e88a80")[k % 3], depth=4, width=1.6, edge="#6a1f1c")
            for x, y in ((458, 158), (508, 186), (460, 218), (520, 236), (470, 270)):
                cell(px + x, py + y)
            c.arrow([(px + 414, py + 196), (px + 446, py + 196)], 7, INK, 20)
        elif part == "spleen":
            c.solid(smooth([(cx - 104, cy - 60), (cx - 30, cy - 132), (cx + 72, cy - 112), (cx + 122, cy - 20), (cx + 96, cy + 88), (cx + 10, cy + 128), (cx - 34, cy + 70), (cx - 28, cy + 6), (cx - 84, cy - 14)], True), "#9a3f5a", depth=30, shadow=5, width=3.4, edge="#4a1428")
            for x, y in ((14, -66), (52, -10), (30, 56), (-30, -70)):
                c.solid(blob(cx + x, cy + y, 24, 20, 0.1, int(x) + 40, 9), "#c9788f", depth=5, width=1.8, edge="#6a2a40")
            for x, y in ((108, 96), (100, 150)):
                cell(px + x, py + y, "#b9706a")
            c.arrow([(px + 128, py + 124), (px + 186, py + 146)], 7, INK, 20)
            for k, (x, y) in enumerate(((456, 150), (498, 172), (470, 204), (520, 218), (452, 246), (500, 262))):
                c.solid(place([(-15, -5), (4, -13), (15, 2), (-4, 11)], px + x, py + y, 50 * k), "#b9706a", depth=4, width=1.8, edge="#7a1a18")
            c.arrow([(px + 396, py + 204), (px + 436, py + 204)], 7, INK, 20)
        else:
            c.solid(rounded(cx + 20, py + 20, cx + 60, py + 122, 14), "#f3d3c4", depth=11, width=2.8, edge="#b0756a")
            for k in range(4):
                c.line([(cx + 24, py + 38 + 21 * k), (cx + 56, py + 38 + 21 * k)], 5, "#c98a7c")
            for s in (-1, 1):
                lung = [(18, -64), (62, -116), (106, -70), (134, 40), (130, 134), (60, 142), (20, 98), (14, 10)]
                c.solid(smooth([(cx + 40 + s * u, cy + 26 + v) for u, v in lung], True), "#f0a0a8", depth=28, shadow=4, width=3.2, edge="#a5485e")
                c.line(smooth([(cx + 40, py + 116), (cx + 40 + s * 44, py + 158), (cx + 40 + s * 76, py + 224)]), 13, "#b0756a")
                c.line(smooth([(cx + 40, py + 116), (cx + 40 + s * 44, py + 158), (cx + 40 + s * 76, py + 224)]), 8, "#f3d3c4")
                for a, b in (((44, 158), (88, 168)), ((62, 196), (48, 256)), ((76, 224), (104, 282))):
                    c.line([(cx + 40 + s * a[0], py + a[1]), (cx + 40 + s * b[0], py + b[1])], 6, "#c98a7c")
            c.arrow(smooth([(px + 470, py + 34), (px + 396, py + 26), (px + 344, py + 58)]), 8, "#2f7fb8", 24)
            c.text(px + 514, py + 40, "O₂", 36, "#2f7fb8")
    _letters(c, corners)
    return c.save(spec.asset_id)
