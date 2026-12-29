"""Bumps on the tongue, kinds of receptor, the smallest agents, protists and fungi.

Drawn with the illustration kit from ``otk.sets._support.microbe_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import Canvas, ellipse, place, rounded, smooth
from .process_pictures import _letters, _panels

NUCLEUS, NUCLEUS_EDGE = "#8a6fc0", "#4a2f7a"


# ---- Q36: bumps on the tongue -----------------------------------------------
def make_taste_papillae(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fdf6f3")
    skin, deep, edge = "#f2a59c", "#f9d6cc", "#9a4a44"

    def bud(x, y, angle=0.0, size=1.0):
        c.solid(place(smooth([(0, -26), (17, -10), (18, 12), (0, 26), (-18, 12), (-17, -10)], True), x, y, angle, size), "#f5c93a", depth=8, width=2.4, edge="#8a5a14")
        for dx in (-7, 0, 7):
            c.line(place(smooth([(dx * 0.4, -20), (dx, 0), (dx * 0.5, 20)]), x, y, angle, size), 2, "#8a5a14")
    for part, (px, py) in zip(spec.parts, corners):
        cx, low = px + 306, py + 366
        if part == "filiform":
            top = [(px + 60, low), (px + 60, py + 286)]
            for k in range(5):
                x = px + 104 + 100 * k
                top += [(x - 26, py + 284), *smooth([(x - 26, py + 284), (x - 12, py + 190), (x + 16, py + 108)])[1:], *smooth([(x + 16, py + 108), (x + 18, py + 200), (x + 28, py + 284)])[1:]]
            shape = [*top, (px + 562, py + 286), (px + 562, low)]
        elif part == "fungiform":
            shape = [(px + 60, low), (px + 60, py + 286), (cx - 66, py + 286), *smooth([(cx - 66, py + 286), (cx - 58, py + 220), (cx - 104, py + 160), (cx - 74, py + 96), (cx, py + 80), (cx + 74, py + 96), (cx + 104, py + 160), (cx + 58, py + 220), (cx + 66, py + 286)])[1:], (px + 562, py + 286), (px + 562, low)]
        elif part == "vallate":
            shape = [(px + 60, low), (px + 60, py + 128), (px + 114, py + 116), (px + 146, py + 134), (px + 150, py + 288), (px + 184, py + 288), (px + 186, py + 134), (px + 214, py + 112), (px + 398, py + 112), (px + 426, py + 134), (px + 428, py + 288), (px + 462, py + 288), (px + 466, py + 134), (px + 498, py + 116), (px + 562, py + 128), (px + 562, low)]
        else:
            shape = [(px + 60, low)]
            for k in range(4):
                x = px + 60 + 129 * k
                shape += [(x, py + 128), (x + 12, py + 114), (x + 84, py + 114), (x + 98, py + 130), (x + 101, py + 282), (x + 126, py + 282)] if k < 3 else [(x, py + 128), (x + 12, py + 114), (x + 103, py + 114), (x + 115, py + 128)]
            shape.append((px + 562, low))
        c.solid(shape, skin, depth=0, shadow=3, width=3.4, edge=edge)
        c.solid([(px + 62, py + 326), (px + 560, py + 326), (px + 560, low - 2), (px + 62, low - 2)], deep, depth=0, width=0.1, edge=deep)
        if part == "fungiform":
            for dx, dy, a in ((-46, 118, -24), (0, 108, 0), (46, 118, 24)):
                bud(cx + dx, py + dy, a, 0.94)
        elif part == "vallate":
            for x, s in ((186, 1), (426, -1)):
                for y in (170, 214, 258):
                    bud(px + x + s * 24, py + y, -90 * s, 0.8)
        elif part == "foliate":
            for k in range(3):
                x = px + 60 + 129 * k
                for y in (166, 208, 250):
                    bud(x + 78, py + y, 90, 0.76)
                    bud(x + 151, py + y, -90, 0.76)
    c.solid(smooth([(520, 838), (533, 849), (533, 864), (520, 876), (507, 864), (507, 849)], True), "#f5c93a", depth=6, width=2.2, edge="#8a5a14")
    c.text(622, 857, "taste bud", 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q37: what sets a receptor off ------------------------------------------
def make_receptor_triggers(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    flesh, edge = "#f7cdb8", "#9a5a3a"
    wire, wire_edge = "#f3d27a", "#8a6414"

    def fibre(points):
        c.line(points, 13, wire_edge)
        c.line(points, 8, wire)
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 306
        if part == "hair_cell":                            # hairs pushed over by a moving membrane
            c.solid(smooth([(px + 120, py + 66), (px + 300, py + 42), (px + 500, py + 58), (px + 510, py + 88), (px + 300, py + 92), (px + 120, py + 96)], True), "#a8d0c8", depth=11, shadow=2, width=2.8, edge="#2f6a60")
            fibre(smooth([(cx, py + 300), (cx + 10, py + 344), (cx + 50, py + 374)]))
            c.solid([(cx - 62, py + 170), (cx + 62, py + 170), *smooth([(cx + 62, py + 170), (cx + 72, py + 250), (cx + 34, py + 322), (cx - 34, py + 322), (cx - 72, py + 250), (cx - 62, py + 170)])[1:-1]], flesh, depth=22, shadow=3, width=3.2, edge=edge)
            c.solid(ellipse(cx, py + 254, 27, 27), NUCLEUS, depth=11, width=2.4, edge=NUCLEUS_EDGE)
            for k, high in enumerate((38, 54, 68, 78)):
                x = cx - 42 + 28 * k
                c.line([(x, py + 170), (x + high * 0.42, py + 170 - high)], 12, edge)
                c.line([(x, py + 170), (x + high * 0.42, py + 170 - high)], 7, "#fbe6d8")
            c.arrow([(cx + 96, py + 124), (cx + 196, py + 124)], 10, "#c0392b", 30)
        elif part == "free_ending":                        # bare endings under a cut
            c.solid([(px + 66, py + 118), (cx - 38, py + 118), (cx, py + 214), (cx + 38, py + 118), (px + 556, py + 118), (px + 556, py + 372), (px + 66, py + 372)], flesh, depth=0, shadow=2, width=3.2, edge=edge)
            for x0, x1 in ((px + 68, cx - 40), (cx + 40, px + 554)):
                c.solid([(x0, py + 120), (x1, py + 120), (x1 + (20 if x0 < cx else 0), py + 158), (x0 - (20 if x0 > cx else 0), py + 158)], "#e8a58a", depth=0, width=1.6, edge=edge)
            c.solid(place([(-11, -128), (11, -128), (11, -22), (0, 14), (-11, -22)], cx, py + 172, 0), "#b9c4cf", depth=7, shadow=2, width=2.6, edge="#4a5a69")
            fibre(smooth([(cx + 96, py + 372), (cx + 60, py + 320), (cx + 2, py + 292)]))
            for x, y in ((-96, 196), (-52, 224), (4, 240), (56, 222), (104, 192)):
                fibre(smooth([(cx + 2, py + 292), (cx + x * 0.55, py + (y + 300) / 2), (cx + x, py + y)]))
            for a in (-150, -110, -70, -30):
                c.line([(cx + 26 * math.cos(math.radians(a)) * 2.0, py + 208 + 26 * math.sin(math.radians(a)) * 0.9), (cx + 80 * math.cos(math.radians(a)), py + 208 + 34 * math.sin(math.radians(a)))], 5, "#c0202a")
        elif part == "taste_cell":                         # molecules fit receptors on small folds
            fibre(smooth([(cx, py + 318), (cx - 8, py + 350), (cx - 48, py + 374)]))
            c.solid(smooth([(cx - 24, py + 156), (cx + 24, py + 156), (cx + 66, py + 236), (cx + 32, py + 324), (cx - 32, py + 324), (cx - 66, py + 236)], True), flesh, depth=22, shadow=3, width=3.2, edge=edge)
            c.solid(ellipse(cx, py + 254, 27, 27), NUCLEUS, depth=11, width=2.4, edge=NUCLEUS_EDGE)
            for dx in (-30, 0, 30):
                c.line([(cx + dx * 0.7, py + 164), (cx + dx * 1.7, py + 118)], 13, edge)
                c.line([(cx + dx * 0.7, py + 164), (cx + dx * 1.7, py + 118)], 8, "#fbe6d8")
                c.line([(cx + dx * 1.7 - 12, py + 100), (cx + dx * 1.7, py + 113), (cx + dx * 1.7 + 12, py + 100)], 6, "#3a2f7a")
            for x, y in ((-51, 94), (51, 94), (-130, 66), (-84, 40), (4, 54), (92, 42), (150, 78), (-170, 110), (190, 120)):
                c.solid(place([(0, -13), (12, 0), (0, 13), (-12, 0)], cx + x, py + y), "#3f9f6a", depth=5, shadow=1, width=2, edge="#1a4f30")
        else:                                              # rod: stacked discs, light from below
            c.solid([(cx - 40, py + 34), (cx + 40, py + 34), (cx + 40, py + 184), (cx - 40, py + 184)], "#e6dcf2", depth=12, shadow=3, width=3.2, edge="#5a3f84")
            for k in range(9):
                c.solid(rounded(cx - 33, py + 43 + 15 * k, cx + 33, py + 53 + 15 * k, 5), "#b48ad8", depth=3, width=1.6, edge="#5a3f84")
            c.solid([(cx - 9, py + 182), (cx + 9, py + 182), (cx + 9, py + 206), (cx - 9, py + 206)], flesh, depth=4, width=2.4, edge=edge)
            c.solid(smooth([(cx - 38, py + 206), (cx + 38, py + 206), (cx + 46, py + 260), (cx + 14, py + 318), (cx - 14, py + 318), (cx - 46, py + 260)], True), flesh, depth=18, width=3, edge=edge)
            c.solid(ellipse(cx, py + 262, 24, 24), NUCLEUS, depth=10, width=2.4, edge=NUCLEUS_EDGE)
            fibre([(cx, py + 318), (cx, py + 374)])
            for x, y in ((150, 280), (190, 220), (150, 160)):
                wave = [(cx + x + 9 * math.sin(k * 0.95) * 0.7 - 5.4 * k * 0.86, py + y + 9 * math.sin(k * 0.95) - 5.4 * k * 0.5) for k in range(17)]
                c.arrow(wave + [(wave[-1][0] - 18, wave[-1][1] - 10)], 6, "#e8a51a", 22)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q38: the smallest agents -----------------------------------------------
def make_tiny_agents(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f5f7f3")
    acid = "#d0342a"
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 198
        if part == "virus":                                # protein shell with spikes, folded strand
            for k in range(16):
                a = k * math.pi / 8
                q = (cx + 158 * math.cos(a), cy + 158 * math.sin(a))
                c.line([(cx + 98 * math.cos(a), cy + 98 * math.sin(a)), q], 7, "#3f7fb8")
                c.solid(ellipse(*q, 12, 12), "#5fa0d8", depth=5, width=2, edge="#1f4a74")
            c.solid([(cx + 124 * math.cos(math.radians(60 * k - 30)), cy + 124 * math.sin(math.radians(60 * k - 30))) for k in range(6)], "#5fa0d8", depth=18, shadow=4, width=3.2, edge="#1f4a74")
            c.solid([(cx + 98 * math.cos(math.radians(60 * k - 30)), cy + 98 * math.sin(math.radians(60 * k - 30))) for k in range(6)], "#eef5fb", depth=0, width=2.2, edge="#1f4a74")
            c.line(smooth([(cx - 58, cy - 36), (cx - 8, cy - 66), (cx + 58, cy - 34), (cx + 14, cy - 12), (cx - 60, cy + 4), (cx - 8, cy + 26), (cx + 62, cy + 14), (cx + 26, cy + 54), (cx - 44, cy + 46)]), 8, acid)
        elif part == "bacterium":
            for x, y in ((-206, 0), (-198, -32)):
                c.line(smooth([(cx + x + 40, cy + y * 0.6), (cx + x, cy + y + 12), (cx + x - 26, cy + y - 14), (cx + x - 44, cy + y + 8)]), 5, "#4a6a4a")
            c.solid(rounded(cx - 178, cy - 96, cx + 214, cy + 96, 94), "#a8c88a", depth=20, shadow=4, width=3.4, edge="#35581c")
            c.solid(rounded(cx - 162, cy - 80, cx + 198, cy + 80, 79), "#eef5dc", depth=10, width=2.6, edge="#6a8f4a")
            for k in range(34):
                x, y = cx - 140 + 316 * ((k * 0.7549) % 1), cy - 64 + 128 * ((k * 0.5698 + 0.3) % 1)
                if abs(x - cx - 12) > 106 or abs(y - cy) > 46:
                    c.solid(ellipse(x, y, 6, 6), "#5fa0d8", depth=2, width=1.2, edge="#1f4a74")
            c.line(smooth([(cx - 78, cy), (cx - 40, cy - 38), (cx + 10, cy - 14), (cx + 60, cy - 40), (cx + 104, cy - 4), (cx + 62, cy + 34), (cx + 14, cy + 12), (cx - 36, cy + 38)], True), 8, acid)
        elif part == "viroid":                             # bare ring of RNA paired along its length
            top = [(cx - 206 + 412 * k / 60, cy - 24 - 15 * max(0, math.sin(k * 0.63)) ** 2) for k in range(61)]
            low = [(x, 2 * cy - y) for x, y in top]
            for k in range(2, 60):
                if top[k][1] > cy - 26 and k % 10 in (0, 6, 8):
                    c.line([top[k], low[k]], 5, "#e89a92")
            c.line([top[0], (cx - 224, cy), low[0]], 10, acid)
            c.line([top[-1], (cx + 224, cy), low[-1]], 10, acid)
            c.line(top, 10, acid)
            c.line(low, 10, acid)
        else:                                              # misfolded proteins stacking
            for k in range(5):
                x = cx - 152 + 76 * k
                for j in range(4):
                    y = cy - 92 + 50 * j
                    c.solid([(x - 30, y), (x + 14, y), (x + 14, y - 11), (x + 34, y + 9), (x + 14, y + 29), (x + 14, y + 18), (x - 30, y + 18)] if j % 2 == 0 else [(x + 30, y), (x - 14, y), (x - 14, y - 11), (x - 34, y + 9), (x - 14, y + 29), (x - 14, y + 18), (x + 30, y + 18)], "#5fa0d8", depth=6, shadow=1, width=2.4, edge="#1f4a74")
                    if j < 3:
                        s = 1 if j % 2 == 0 else -1
                        c.line(smooth([(x + s * 34, y + 9), (x + s * 40, y + 34), (x + s * 30, y + 59)]), 5, "#1f4a74")
    c.line(smooth([(380, 862), (396, 850), (414, 864), (432, 852)]), 8, acid)
    c.text(536, 857, "nucleic acid", 26)
    c.solid(rounded(700, 846, 736, 868, 6), "#5fa0d8", depth=5, width=2, edge="#1f4a74")
    c.text(798, 857, "protein", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q39: protists ----------------------------------------------------------
def make_protist_cells(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef6fa")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 206
        if part == "euglena":
            c.line(smooth([(cx - 196, cy - 14), (cx - 226, cy - 66), (cx - 176, cy - 116), (cx - 214, cy - 156)]), 6, "#2f6a2a")
            c.solid(smooth([(cx - 206, cy - 12), (cx - 150, cy - 62), (cx + 20, cy - 80), (cx + 150, cy - 46), (cx + 246, cy + 12), (cx + 150, cy + 54), (cx + 10, cy + 80), (cx - 150, cy + 50), (cx - 204, cy + 14)], True), "#dff0c0", depth=22, shadow=4, width=3.2, edge="#2f6a2a")
            for x, y, a in ((-96, -34, 12), (-92, 34, -14), (-8, -46, 4), (0, 48, -4), (104, -26, 16), (108, 26, -14), (186, 12, 4)):
                c.solid(place(ellipse(0, 0, 36, 14), cx + x, cy + y, a), "#6ab04a", depth=8, width=3, edge="#2a5a1c")
            c.solid(ellipse(cx + 40, cy, 27, 25), NUCLEUS, depth=10, width=2.4, edge=NUCLEUS_EDGE)
            c.solid(ellipse(cx - 166, cy - 16, 11, 9), "#d0342a", depth=4, width=1.8)
        elif part == "giardia":
            for s in (-1, 1):
                for pts in ([(40, -120), (110, -150), (150, -112)], [(84, -20), (160, -10), (196, 44)], [(50, 70), (112, 104), (122, 160)], [(10, 128), (30, 160), (18, 178)]):
                    c.line(smooth([(cx + s * x, cy + y) for x, y in pts]), 6, "#7a5a2a")
            c.solid(smooth([(cx, cy - 158), (cx + 86, cy - 118), (cx + 102, cy - 20), (cx + 52, cy + 84), (cx, cy + 146), (cx - 52, cy + 84), (cx - 102, cy - 20), (cx - 86, cy - 118)], True), "#f3dcae", depth=26, shadow=4, width=3.2, edge="#7a5a2a")
            for s in (-1, 1):
                c.solid(ellipse(cx + s * 42, cy - 58, 31, 40), "#e0d2f2", depth=9, width=3, edge=NUCLEUS_EDGE)
                c.solid(ellipse(cx + s * 42, cy - 56, 12, 13), NUCLEUS, depth=5, width=1.8, edge=NUCLEUS_EDGE)
            for s in (-1, 1):                              # paired rods down the middle
                c.line([(cx + s * 7, cy - 96), (cx + s * 7, cy + 128)], 4, "#a5783a")
            c.line([(cx - 30, cy + 34), (cx + 26, cy + 54)], 10, "#a5783a")
        elif part == "paramecium":
            outline = smooth([(cx - 216, cy + 4), (cx - 170, cy - 56), (cx - 40, cy - 74), (cx + 110, cy - 88), (cx + 206, cy - 44), (cx + 216, cy + 22), (cx + 130, cy + 72), (cx - 30, cy + 66), (cx - 160, cy + 56)], True)
            for k in range(0, len(outline), 3):
                x, y = outline[k]
                a = math.atan2(y - cy, (x - cx) * 0.4)
                c.line([(x, y), (x + 20 * math.cos(a) - 5, y + 20 * math.sin(a))], 3, "#3f7a9a")
            c.solid(outline, "#cfe6f0", depth=24, shadow=4, width=3.2, edge="#2f6484")
            c.solid(smooth([(cx - 60, cy + 64), (cx - 40, cy + 20), (cx + 10, cy + 4), (cx + 24, cy + 18), (cx - 2, cy + 40), (cx - 18, cy + 66)], True), "#8fb8cc", depth=6, width=2.4, edge="#2f6484")
            c.solid(place(ellipse(0, 0, 54, 27), cx + 72, cy - 26, -10), NUCLEUS, depth=12, width=2.6, edge=NUCLEUS_EDGE)
            c.solid(ellipse(cx + 6, cy - 32, 12, 11), "#5a3f9a", depth=5, width=2, edge=NUCLEUS_EDGE)
            for x in (-154, 160):
                for k in range(8):
                    a = k * math.pi / 4
                    c.line([(cx + x, cy + 2), (cx + x + 29 * math.cos(a), cy + 2 + 29 * math.sin(a))], 4, "#5fa0c0")
                c.solid(ellipse(cx + x, cy + 2, 15, 15), "#f2fafd", depth=5, width=2.2, edge="#2f6484")
        else:                                              # diatom: a round glass case with ribs
            c.solid(ellipse(cx, cy, 160, 160), "#dcebf0", depth=16, shadow=5, width=3.4, edge="#4a7a8a")
            c.solid(ellipse(cx, cy, 142, 142), "#f0e6b8", depth=8, width=2.4, edge="#4a7a8a")
            for k in range(40):
                a = k * math.pi / 20
                c.line([(cx + 84 * math.cos(a), cy + 84 * math.sin(a)), (cx + 154 * math.cos(a), cy + 154 * math.sin(a))], 3, "#7fa5b0")
            for k in range(12):
                a = k * math.pi / 6
                c.solid(place(ellipse(0, 0, 18, 10), cx + 112 * math.cos(a), cy + 112 * math.sin(a), 30 * k), "#c9962a", depth=5, width=2, edge="#7a5414")
            c.solid(ellipse(cx, cy, 82, 82), "#f7f0d0", depth=6, width=2.2, edge="#7fa5b0")
            for ring, n in ((62, 14), (42, 9)):
                for k in range(n):
                    a = 2 * math.pi * k / n
                    c.solid(ellipse(cx + ring * math.cos(a), cy + ring * math.sin(a), 5, 5), "#a5c4cc", depth=0, width=1.4, edge="#4a7a8a")
            c.solid(ellipse(cx, cy, 24, 24), NUCLEUS, depth=10, width=2.4, edge=NUCLEUS_EDGE)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q40: fungi -------------------------------------------------------------
def make_fungus_forms(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#faf8f0")
    wall, edge = "#e6d3a5", "#7a5a2a"

    def thread(points, wide=20):
        c.line(points, wide + 7, edge)
        c.tube(points, wide, wall, depth=wide * 0.36)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 206
        if part == "yeast":
            for x, y, r, bud in ((-128, -44, 58, -50), (30, 62, 64, -28), (146, -66, 54, 60), (-104, 100, 48, 160), (34, -92, 40, None)):
                if bud is not None:
                    b = math.radians(bud)
                    c.solid(ellipse(cx + x + (r + 18) * math.cos(b), cy + y + (r * 0.9 + 18) * math.sin(b), r * 0.5, r * 0.48), wall, depth=10, shadow=2, width=3, edge=edge)
                c.solid(ellipse(cx + x, cy + y, r, r * 0.9), wall, depth=r * 0.34, shadow=3, width=3, edge=edge)
                c.solid(ellipse(cx + x + r * 0.26, cy + y + r * 0.2, r * 0.44, r * 0.4), "#fbf5e2", depth=4, width=2, edge="#b9a06a")
                c.solid(ellipse(cx + x - r * 0.42, cy + y - r * 0.22, r * 0.24, r * 0.24), NUCLEUS, depth=5, width=2, edge=NUCLEUS_EDGE)
        elif part == "mould":
            thread(smooth([(px + 64, py + 336), (px + 200, py + 326), (px + 360, py + 340), (px + 558, py + 328)]))
            for x, high, lean in ((130, 180, -12), (306, 236, 6), (470, 190, 14)):
                top = (px + x + lean, py + 332 - high)
                thread(smooth([(px + x, py + 332), (px + x + lean * 0.3, py + 332 - high * 0.5), top]), 14)
                for t in (-62, -31, 0, 31, 62):
                    a = math.radians(t - 90)
                    for k in range(1, 5):
                        c.solid(ellipse(top[0] + (4 + 17 * k) * math.cos(a), top[1] + (4 + 17 * k) * math.sin(a), 9, 9), "#6fae8a", depth=4, width=1.8, edge="#24563a")
            for x in (110, 220, 400, 520):
                thread(smooth([(px + x, py + 336), (px + x + 10, py + 356), (px + x + 4, py + 374)]), 7)
            for x in (168, 262, 352, 432):
                c.line([(px + x, py + 323), (px + x, py + 343)], 3, edge)
        elif part == "chytrid":
            for a in (60, 90, 120, 40, 140):
                q = math.radians(a)
                c.line(smooth([(cx - 60 + 50 * math.cos(q), cy + 20 + 50 * math.sin(q)), (cx - 60 + 106 * math.cos(q), cy + 20 + 100 * math.sin(q)), (cx - 60 + 142 * math.cos(q) + 12, cy + 20 + 146 * math.sin(q))]), 6, edge)
            c.solid(ellipse(cx - 60, cy + 4, 86, 82), wall, depth=24, shadow=4, width=3.4, edge=edge)
            c.solid([(cx - 2, cy - 72), (cx + 34, cy - 104), (cx + 52, cy - 78), (cx + 16, cy - 44)], wall, depth=5, width=3, edge=edge)
            for k in range(11):
                x, y = cx - 60 + 60 * math.sqrt((k + 0.5) / 11) * math.cos(k * 2.4), cy + 4 + 58 * math.sqrt((k + 0.5) / 11) * math.sin(k * 2.4)
                c.solid(ellipse(x, y, 13, 13), "#d9762a", depth=5, width=1.8, edge="#6a2f0a")
            for x, y, a in ((96, -118, -30), (166, -60, 10), (150, 40, 40), (214, -136, -50), (222, 24, 0), (120, 122, 60)):
                c.line(place(smooth([(-14, 0), (-30, 8), (-46, -8), (-62, 5)]), cx + x, cy + y, a), 4, "#6a2f0a")
                c.solid(ellipse(cx + x, cy + y, 15, 15), "#d9762a", depth=6, shadow=1, width=2.2, edge="#6a2f0a")
        else:                                              # threads sheathing and entering a root tip
            c.solid([(cx - 74, py + 24), (cx + 74, py + 24), *smooth([(cx + 74, py + 24), (cx + 74, py + 200), (cx + 50, py + 300), (cx, py + 340), (cx - 50, py + 300), (cx - 74, py + 200), (cx - 74, py + 24)])[1:-1]], "#f7ecd0", depth=16, shadow=3, width=3.2, edge="#8a6a34")
            c.solid([(cx - 19, py + 26), (cx + 19, py + 26), (cx + 14, py + 236), (cx - 14, py + 236)], "#d9c08a", depth=6, width=2, edge="#a5803a")
            for y in range(56, 290, 38):
                for s in (-1, 1):
                    c.line([(cx + s * 22, py + y), (cx + s * 70, py + y)], 2, "#c9b07a")
                c.line([(cx - 46, py + y - 18), (cx - 46, py + y + 18)], 2, "#c9b07a")
                c.line([(cx + 46, py + y - 18), (cx + 46, py + y + 18)], 2, "#c9b07a")
            gold, dark = "#e8962a", "#8a4a0a"
            for s in (-1, 1):
                sheath = smooth([(cx + s * 82, py + 64), (cx + s * 84, py + 200), (cx + s * 58, py + 306), (cx + s * 4, py + 350)])
                c.line(sheath, 17, dark)
                c.line(sheath, 11, gold)
                for y, reach, drop in ((92, 150, -30), (146, 176, 14), (204, 160, 34), (262, 146, 46)):
                    path = smooth([(cx + s * 82, py + y), (cx + s * (82 + reach * 0.5), py + y + drop * 0.2), (cx + s * (82 + reach), py + y + drop)])
                    c.line(path, 8, dark)
                    c.line(path, 4.4, gold)
                    fork = path[len(path) // 2]
                    c.line([fork, (fork[0] + s * 44, fork[1] + (34 if drop > 0 else -34))], 5, dark)
                for y in (112, 188, 264):
                    c.line(smooth([(cx + s * 80, py + y), (cx + s * 58, py + y + 8), (cx + s * 34, py + y - 4)]), 7, dark)
                    c.line(smooth([(cx + s * 80, py + y), (cx + s * 58, py + y + 8), (cx + s * 34, py + y - 4)]), 4, gold)
    _letters(c, corners)
    return c.save(spec.asset_id)
