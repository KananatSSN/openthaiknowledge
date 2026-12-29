"""Covers of prokaryotes, spores of fungi, limits on numbers, marked frogs and habitat size.

Drawn with the illustration kit from ``otk.sets._support.tally_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, place, rounded, smooth
from .process_pictures import _letters, _panels

LEAF, STEM = "#6fae4a", "#3f6e2a"


# ---- Q91: covers of prokaryotes ---------------------------------------------
def make_prokaryote_covers(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c)
    wall, lipid, sugar, protein = "#9a6fc0", "#f0b04a", "#5f9fd8", "#5fae8a"

    def bilayer(px, y):
        for k in range(27):
            x = px + 86 + 18 * k
            for s in (-1, 1):
                c.line([(x - 3, y + s * 4), (x - 3, y + s * 14)], 2, "#8a6a3a")
                c.line([(x + 3, y + s * 4), (x + 3, y + s * 14)], 2, "#8a6a3a")
                c.solid(ellipse(x, y + s * 19, 7.4, 6.6), lipid, depth=3, width=1.4)
        for dx in (150, 330, 470):
            c.solid(rounded(px + dx, y - 31, px + dx + 32, y + 31, 13), protein, depth=10, width=2.2)

    def mesh(px, top, rows):
        for r in range(rows):
            for k in range(14):
                x = px + 80 + 35 * k + (17 if r % 2 else 0)
                y = top + 21 * r
                if r and x < px + 516:
                    c.line([(x + 14, y), (x + 14, y - 21)], 3, "#6a4a90")
                if x < px + 516:
                    c.solid(rounded(x, y - 7, x + 29, y + 7, 6), wall, depth=4, width=1.6)
    for part, (px, py) in zip(spec.parts, corners):
        c.solid(rounded(px + 66, py + 300, px + 566, py + 376, 8), "#e9f3e6", depth=0, width=1.6, edge="#b9ccb0")
        if part == "mycoplasma":                           # membrane only
            bilayer(px, py + 268)
        elif part == "gram_positive":                      # thick wall over the membrane
            bilayer(px, py + 268)
            mesh(px, py + 92, 7)
        elif part == "gram_negative":                      # thin wall between two membranes
            bilayer(px, py + 268)
            mesh(px, py + 182, 2)
            bilayer(px, py + 126)
            for k in range(14):
                x = px + 92 + 35 * k
                c.line(smooth([(x, py + 100), (x + 7, py + 80), (x - 4, py + 62), (x + 6, py + 46)]), 4, sugar)
        else:                                              # coat of protein units
            bilayer(px, py + 268)
            for k in range(13):
                x = px + 88 + 37 * k
                c.solid([(x - 15, py + 224), (x - 9, py + 190), (x - 18, py + 164), (x, py + 148), (x + 18, py + 164), (x + 9, py + 190), (x + 15, py + 224)], "#e08a9a", depth=10, width=2.2)
    for x, colour, words, gap in ((90, lipid, "membrane", 130), (420, wall, "peptidoglycan", 156), (800, "#e08a9a", "protein coat", 142)):
        c.solid(rounded(x, 844, x + 42, 870, 8), colour, depth=6, width=2)
        c.text(x + gap + 6, 857, words, 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q92: fungi and their spores --------------------------------------------
def make_fungus_spores(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f6f0")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 176, py + 206
        zx, zy = px + 446, py + 200
        if part == "truffle":                              # knobbly body cut open
            c.solid(smooth([(cx + (112 + 9 * math.sin(5 * a)) * math.cos(a), cy + (104 + 8 * math.cos(6 * a)) * math.sin(a)) for a in (2 * math.pi * k / 30 for k in range(30))], True), "#5a4030", depth=26, shadow=5, width=3.4)
            c.solid(ellipse(cx, cy, 90, 84), "#c9a888", depth=12, width=2.4, edge="#3a281c")
            for pts in ([(-78, -20), (-30, -34), (10, -8), (60, -30)], [(-66, 34), (-20, 10), (30, 34), (74, 12)], [(-30, -76), (-14, -34), (-30, 10), (-10, 74)], [(36, -74), (22, -20), (44, 30), (26, 72)]):
                c.line(smooth([(cx + x, cy + y) for x, y in pts]), 6, "#f7ecdc")
            focus = (cx + 40, cy)
        elif part == "smut":                               # maize ear with swollen black galls
            for s in (-1, 1):
                c.solid(smooth([(cx, cy + 156), (cx + s * 66, cy + 90), (cx + s * 92, cy - 20), (cx + s * 78, cy - 86), (cx + s * 46, cy + 20)], True), LEAF, depth=16, shadow=3, width=2.8, edge=STEM)
            c.solid(smooth([(cx - 46, cy + 116), (cx - 54, cy), (cx - 36, cy - 106), (cx, cy - 150), (cx + 36, cy - 106), (cx + 54, cy), (cx + 46, cy + 116), (cx, cy + 146)], True), "#f0c84a", depth=22, shadow=3, width=3, edge="#8a6410")
            for r in range(11):
                for k in range(-2, 3):
                    c.solid(ellipse(cx + 18 * k, cy - 92 + 21 * r, 9, 9.6), "#f7dc7a", depth=4, width=1.4, edge="#a5801a")
            for dx, dy, r in ((-30, -64, 35), (24, -34, 40), (-22, 4, 33), (30, 36, 28), (-4, -98, 25)):
                c.solid(ellipse(cx + dx, cy + dy, r, r * 0.88), "#4a4a52", depth=r * 0.5, shadow=2, width=2.6)
            focus = (cx + 50, cy - 26)
        elif part == "bread_mould":
            c.solid(rounded(px + 60, py + 316, px + 312, py + 362, 12), "#e0b878", depth=12, shadow=3, width=2.8, edge="#7a5420")
            for x, top in ((px + 100, 120), (px + 156, 72), (px + 214, 110), (px + 268, 78)):
                c.line(smooth([(x, py + 318), (x + 5, py + 220), (x, py + top)]), 6, "#7d8b99")
                c.solid(ellipse(x, py + top, 25, 25), "#3a4048", depth=12, shadow=2, width=2.4)
            for k in range(8):
                x = px + 74 + 30 * k
                c.line(smooth([(x, py + 318), (x + 8, py + 334), (x - 3, py + 350)]), 3, "#7d8b99")
            focus = (px + 292, py + 78)
        else:                                              # chytrid in water
            c.solid(ellipse(cx, cy - 26, 78, 74), "#e6d9a8", depth=30, shadow=4, width=3.2, edge="#7a6a2a")
            c.solid([(cx + 56, cy - 76), (cx + 82, cy - 104), (cx + 98, cy - 86), (cx + 72, cy - 60)], "#e6d9a8", depth=6, width=2.8, edge="#7a6a2a")
            for dx, dy in ((-34, -50), (6, -60), (36, -34), (-44, -10), (-6, -20), (30, 6), (-14, 20)):
                c.solid(ellipse(cx + dx, cy + dy, 13, 12), "#a5b85a", depth=5, width=1.8)
            for dx, ex in ((-30, -90), (0, 0), (30, 90)):
                c.line(smooth([(cx + dx, cy + 40), (cx + ex * 0.6, cy + 90), (cx + ex, cy + 146)]), 6, "#8a7a34")
                for s in (-1, 1):
                    c.line(smooth([(cx + ex * 0.6, cy + 90), (cx + ex * 0.6 + 20 * s, cy + 116), (cx + ex * 0.6 + 26 * s, cy + 140)]), 3.4, "#8a7a34")
            focus = (cx + 88, cy - 92)
        for s in (-1, 1):
            c.line([focus, (zx - 68, zy + s * 88)], 2.6, "#9aa7b3")
        c.solid(ellipse(zx, zy, 112, 112), "#ffffff", depth=0, shadow=5, width=3.4, edge="#7d8b99")
        if part == "truffle":                              # sac with spores inside
            c.solid(ellipse(zx, zy, 76, 90), "#f7ecca", depth=16, width=3, edge="#8a6a34")
            for dx, dy in ((-24, -42), (28, -30), (-26, 18), (24, 34)):
                c.solid(ellipse(zx + dx, zy + dy, 24, 21), "#9a6034", depth=10, width=2.4)
                for k in range(6):
                    a = math.pi * k / 3
                    c.solid(ellipse(zx + dx + 13 * math.cos(a), zy + dy + 11 * math.sin(a), 2.4, 2.4), "#5a3214", depth=0, width=0.8)
        elif part == "smut":                               # four spores budded on a club
            c.solid(rounded(zx - 16, zy - 74, zx + 16, zy + 58, 15), "#d9d3c4", depth=11, width=2.8, edge="#5a5448")
            for y in (-38, -6, 26):
                c.line([(zx - 15, zy + y), (zx + 15, zy + y)], 2.6, "#5a5448")
            c.solid(ellipse(zx, zy + 78, 26, 24), "#4a4a52", depth=11, width=2.6)
            for k, y in enumerate((-56, -22, 10, 42)):
                s = 1 if k % 2 else -1
                c.line([(zx + s * 14, zy + y), (zx + s * 32, zy + y - 4)], 4, "#5a5448")
                c.solid(place(ellipse(0, 0, 21, 11), zx + s * 50, zy + y - 7, -12 * s), "#b98ad0", depth=7, width=2.2)
        elif part == "bread_mould":
            c.solid(ellipse(zx, zy - 14, 78, 78), "#dfe3e6", depth=12, width=3, edge="#3a4048")
            c.solid(smooth([(zx - 34, zy + 56), (zx - 28, zy + 10), (zx, zy - 6), (zx + 28, zy + 10), (zx + 34, zy + 56)], True), "#b9c4cc", depth=9, width=2.4)
            for k in range(30):
                a, q = 2.399 * k, 68 * math.sqrt((k + 0.5) / 30)
                x, y = q * math.cos(a), q * math.sin(a) - 14
                if y < 0 - 20 or abs(x) > 40:
                    c.solid(ellipse(zx + x, zy + y, 7.6, 7), "#3a4048", depth=3, width=1.2)
            c.line([(zx, zy + 60), (zx, zy + 106)], 16, "#7d8b99")
        else:                                              # swimming spores with one tail
            for dx, dy, turn in ((-22, -48, 20), (36, -4, -30), (-26, 48, 10)):
                tail = place(smooth([(-18, 0), (-34, 8), (-50, -7), (-66, 5)]), zx + dx, zy + dy, turn)
                c.line(tail, 4.4, "#5a6a24")
                c.solid(place(ellipse(0, 0, 24, 20), zx + dx, zy + dy, turn), "#a5b85a", depth=10, width=2.4)
                c.solid(place(ellipse(5, 0, 8, 8), zx + dx, zy + dy, turn), "#7a4fa0", depth=3, width=1.4)
    _letters(c, corners)
    return c.save(spec.asset_id)


def _deer(c: Canvas, x: float, y: float, size: float, face: int = 1, thin: bool = False) -> None:
    """A deer standing with its feet near ``y``."""
    def at(points):
        return [(x + face * size * a, y + size * b) for a, b in points]
    coat, edge = "#b9804a", "#5a3a1c"
    belly = 16 if thin else 30
    for dx in (-40, -26, 26, 40):
        c.line(at([(dx, -44), (dx + 2, 0)]), 9 * size, edge)
        c.line(at([(dx, -44), (dx + 2, -2)]), 5.4 * size, coat)
    c.solid(at(smooth([(-56, -72), (-10, -82), (36, -80), (54, -62), (44, -44), (0, -56 + belly), (-46, -40)], True)), coat, depth=16 * size, shadow=3, width=2.4, edge=edge)
    if thin:
        for dx in (-16, -4, 8, 20):
            c.line(at(smooth([(dx, -74), (dx + 4, -62), (dx, -50)])), 2.4, edge)
    c.solid(at(smooth([(32, -76), (50, -112), (70, -116), (62, -82), (52, -60)], True)), coat, depth=9 * size, width=2.4, edge=edge)
    c.solid(at(smooth([(48, -114), (62, -132), (98, -116), (96, -106), (66, -102)], True)), coat, depth=8 * size, width=2.4, edge=edge)
    c.solid(at(ellipse(70, -118, 3, 3)), "#14181d", depth=0, width=1)
    c.solid(at(smooth([(56, -128), (40, -142), (50, -122)], True)), coat, depth=3, width=2, edge=edge)
    for a, b in (([(62, -130), (56, -158), (68, -176)], [(57, -152), (42, -166)]), ([(68, -130), (76, -156), (92, -168)], [(75, -152), (70, -172)])):
        c.line(at(smooth(a)), 4.4 * size, "#7a5a34")
        c.line(at(b), 3.6 * size, "#7a5a34")


# ---- Q93: what limits numbers -----------------------------------------------
def make_population_limits(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eaf4f8")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "deer_food":                            # many deer, little grass
            c.solid(rounded(px + 16, py + 206, px + 560, py + 378, 14), "#d3c08a", depth=6, width=2, edge="#8a7434")
            for x, y, size, face in ((150, 228, 0.7, 1), (300, 222, 0.7, -1), (446, 228, 0.7, 1), (118, 362, 0.8, 1), (290, 366, 0.8, 1), (474, 362, 0.8, -1)):
                _deer(c, px + x, py + y, size, face, True)
            for x, y in ((226, 356), (380, 350), (214, 262)):
                for dx in (-7, 0, 7):
                    c.line(smooth([(px + x, py + y + 8), (px + x + dx * 0.6, py + y - 2), (px + x + dx, py + y - 11)]), 3.6, STEM)
        elif part == "flood":
            c.solid([*smooth([(px + 16, py + 250), (px + 160, py + 236), (px + 300, py + 252), (px + 440, py + 236), (px + 560, py + 250)]), (px + 560, py + 374), (px + 16, py + 374)], "#9a7a50", depth=10, width=2.4, edge="#5a4424")
            for x, h in ((150, 150), (430, 170)):
                c.line([(px + x, py + 262), (px + x, py + 262 - h * 0.6)], 19, "#6a4a24")
                for dx, dy, r in ((-40, -84, 41), (40, -88, 42), (0, -126, 46)):
                    c.solid(ellipse(px + x + dx, py + 262 + dy, r, r * 0.84), LEAF, depth=17, shadow=2, width=2.4, edge=STEM)
            c.solid([(px + 238, py + 262), (px + 238, py + 196), (px + 344, py + 196), (px + 344, py + 262)], "#e8d3a8", depth=10, width=2.6)
            c.solid([(px + 222, py + 200), (px + 290, py + 144), (px + 360, py + 200)], "#b5483a", depth=10, shadow=3, width=2.8)
            for r in range(4):
                c.line(smooth([(px + 34 + 36 * k, py + 268 + 28 * r + (7 if (k + r) % 2 else -7)) for k in range(15)]), 4, "#c9a878")
        elif part == "storm":
            c.solid(rounded(px + 8, py + 8, px + 568, py + 382, 22), "#8fa3b3", depth=0, width=1.6, edge="#5f7383")
            c.solid(rounded(px + 16, py + 316, px + 560, py + 376, 14), "#8fae7a", depth=6, width=2, edge=STEM)
            for x, y, r in ((110, 76, 50), (190, 60, 60), (290, 70, 62), (390, 58, 58), (474, 76, 50)):
                c.solid(ellipse(px + x, py + y, r, r * 0.62), "#5a6a78", depth=20, width=2, edge="#3a4854")
            for k in range(17):
                x = px + 70 + 30 * k
                c.line([(x, py + 116 + 26 * (k % 3)), (x - 26, py + 160 + 26 * (k % 3))], 3, "#dcecf8")
            for x in (170, 330, 490):
                c.line(smooth([(px + x, py + 326), (px + x - 14, py + 260), (px + x - 60, py + 206)]), 13, "#6a4a24")
                for k in range(5):
                    c.solid(place(smooth([(0, 0), (40, -11), (82, 0), (40, 10)], True), px + x - 60, py + 206, 146 + 20 * k), LEAF, depth=6, width=2, edge=STEM)
        else:                                              # spray washed off a field into a pond
            c.solid([*smooth([(px + 16, py + 190), (px + 180, py + 196), (px + 316, py + 250), (px + 336, py + 374)]), (px + 16, py + 374)], "#b98a5a", depth=12, width=2.4, edge="#5a3a1c")
            for x, y in ((66, 194), (126, 194), (186, 202), (246, 226)):
                c.line([(px + x, py + y), (px + x, py + y - 62)], 6, STEM)
                for dx, dy in ((-15, -40), (15, -48), (0, -70)):
                    c.solid(ellipse(px + x + dx, py + y + dy, 14, 13), "#ffffff", depth=6, width=2, edge="#8a94a0")
            c.solid([*smooth([(px + 318, py + 280), (px + 430, py + 273), (px + 560, py + 280)]), (px + 560, py + 374), (px + 334, py + 374)], "#7fb9d3", depth=10, width=2.4, edge="#3f7a94")
            for k in range(13):
                t = k / 12
                c.solid(ellipse(px + 96 + 270 * t, py + 212 + 100 * t ** 1.4 + 6 * math.sin(k * 2), 6.4, 6.4), "#c04ab0", depth=3, width=1.4)
            for x, y in ((398, 304), (486, 322), (428, 350)):
                X, Y = px + x, py + y
                c.solid(smooth([(X - 28, Y), (X - 48, Y - 15), (X - 48, Y + 15)], True), "#c3cdd6", depth=3, width=2)
                c.solid(ellipse(X, Y, 33, 14), "#dfe6ec", depth=8, width=2.2)
                c.line([(X + 14, Y - 5), (X + 22, Y + 4)], 2.4, INK)
                c.line([(X + 22, Y - 5), (X + 14, Y + 4)], 2.4, INK)
            c.solid(rounded(px + 380, py + 60, px + 440, py + 166, 12), "#f0d04a", depth=13, shadow=3, width=2.6)
            c.solid(rounded(px + 392, py + 36, px + 428, py + 62, 6), "#5a6570", depth=6, width=2.4)
            c.line([(px + 396, py + 100), (px + 424, py + 134)], 6, "#b8241c")
            c.line([(px + 424, py + 100), (px + 396, py + 134)], 6, "#b8241c")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q94: marked frogs ------------------------------------------------------
def make_marked_frogs(spec) -> Path:
    from otk.sets._support.tally_diagrams import RECAPTURES
    c = Canvas(1200, 885)
    corners = _panels(c, "#eef6ee")
    for part, (px, py) in zip(spec.parts, corners):
        first, caught, marked = RECAPTURES[part]
        c.text(px + 330, py + 38, f"M = {first}", 28)
        c.solid(rounded(px + 62, py + 66, px + 560, py + 374, 24), "#cfe6ee", depth=0, width=2.6, edge="#5f9ab0")
        order = sorted(range(caught), key=lambda k: (k * 0.618 + 0.1) % 1)
        flagged = set(order[:marked])
        for k in range(caught):
            x, y = px + 104 + 82.5 * (k % 6), py + (98 if caught > 20 else 112) + (61 if caught > 20 else 73) * (k // 6)
            if k // 6 == caught // 6:
                x += 41 * (6 - caught % 6)
            for s in (-1, 1):
                c.solid(ellipse(x + s * 19, y + 9, 11, 8), "#4f8a3a", depth=4, width=1.6)
                c.solid(ellipse(x + s * 9, y - 16, 7, 7), "#6fae4a", depth=3, width=1.6)
                c.solid(ellipse(x + s * 9, y - 17, 3, 3), "#14181d", depth=0, width=0.8)
            c.solid(ellipse(x, y, 20, 16), "#6fae4a", depth=8, shadow=1, width=2)
            if k in flagged:
                c.solid(ellipse(x, y + 1, 9, 9), "#e0402a", depth=3, width=2, edge="#ffffff")
    for x, dot, words, gap in ((330, True, "marked", 82), (640, False, "not marked", 122)):
        for s in (-1, 1):
            c.solid(ellipse(x + s * 9, 843, 7, 7), "#6fae4a", depth=3, width=1.6)
        c.solid(ellipse(x, 859, 20, 16), "#6fae4a", depth=8, width=2)
        if dot:
            c.solid(ellipse(x, 860, 9, 9), "#e0402a", depth=3, width=2, edge="#ffffff")
        c.text(x + gap, 857, words, 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q95: how many a place can hold -----------------------------------------
def make_habitat_limits(spec) -> Path:
    from otk.sets._support.tally_diagrams import HABITATS
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        start, holds = HABITATS[part]
        x0, x1, y0, y1 = px + 92, px + 552, py + 322, py + 44

        def at(t, n, x0=x0, x1=x1, y0=y0, y1=y1):
            return x0 + (x1 - x0) * t, y0 - (y0 - y1) * n / 120
        c.solid([(x0, y1), (x1, y1), (x1, y0), (x0, y0)], "#ffffff", depth=0, width=1.4, edge="#d3dde6")
        for n in (30, 60, 90):
            c.line([at(0, n), at(1, n)], 1.6, "#e0e7ed")
        c.line([(x0, y1 - 8), (x0, y0), (x1 + 6, y0)], 3.6, INK)
        size, path = float(start), []
        for k in range(161):
            t = k / 160
            hold = holds[0] if len(holds) == 1 or t < 0.55 else holds[1]
            path.append(at(t, size))
            size += (0.05 * size * (1 - size / hold)) if hold else -0.045 * size
        for k, hold in enumerate(holds):
            a, b = (0, 1) if len(holds) == 1 else ((0, 0.55), (0.55, 1))[k]
            (ax, ay), bx = at(a, hold), at(b, hold)[0]
            for j in range(int((bx - ax) // 22)):
                c.line([(ax + 22 * j, ay), (ax + 22 * j + 13, ay)], 4.4, "#d9483f")
            if k == 0:
                c.text(ax + 24 if len(holds) > 1 or part == "rises" else bx - 24, ay - 22, "K", 29, "#b8241c", italic=True)
        if len(holds) > 1:
            for j in range(9):
                X, top, low = at(0.55, 0)[0], at(0, holds[0])[1], at(0, holds[1])[1]
                y = top + (low - top) * j / 9
                c.line([(X, y), (X, y + 6)], 3.6, "#d9483f")
        c.line(path, 7, "#2f6fb0")
        c.text((x0 + x1) / 2, y0 + 32, "time", 25)
        c.text(px + 60, (y0 + y1) / 2 + 14, "N", 28, italic=True)
    _letters(c, corners)
    return c.save(spec.asset_id)
