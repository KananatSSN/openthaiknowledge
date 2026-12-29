"""Sets of chromosomes, the first week, membranes of egg and womb, and the early embryo.

Drawn with the illustration kit from ``otk.sets._support.cradle_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, place, rounded, smooth
from .process_pictures import _letters, _panels

BLUE, RED = "#3f6fc0", "#d0483a"


# ---- Q64: sets of chromosomes -----------------------------------------------
def make_cell_sets(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8f6fb")

    def rod(x, y, long, tone, angle=0.0, double=False):
        for s in (-1, 1) if double else (0,):
            pts = place([(s * 11, -long), (s * 3, 0), (s * 11, long)], x, y, angle)
            c.line(pts, 18, "#1c2430")
            c.line(pts, 13, tone)
        c.solid(ellipse(x, y, 7, 7), "#1c2430", depth=0, width=1)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 204
        if part == "leydig":                               # angular cell with fat droplets
            c.solid(smooth([(cx - 190, cy - 40), (cx - 110, cy - 146), (cx + 60, cy - 150), (cx + 186, cy - 80), (cx + 196, cy + 60), (cx + 90, cy + 148), (cx - 90, cy + 144), (cx - 184, cy + 76)], True), "#f7dcb0", depth=24, shadow=4, width=3.4, edge="#8a5a1c")
            for x, y in ((-150, 20), (-130, 70), (-100, -96), (140, -60), (156, 20), (112, 96), (-60, 118), (40, 126)):
                c.solid(ellipse(cx + x, cy + y, 13, 13), "#fff3c4", depth=4, width=1.8, edge="#c9962a")
            c.solid(ellipse(cx, cy, 98, 92), "#efe6f7", depth=8, width=2.8, edge="#6a4f94")
            for x, long, tone, a in ((-50, 41, BLUE, 12), (-15, 41, RED, -10), (22, 22, BLUE, 16), (54, 22, RED, -14)):
                rod(cx + x, cy, long, tone, a)
        elif part == "spermatocyte":                       # large round cell, homologues lying in pairs
            c.solid(ellipse(cx, cy, 170, 166), "#cfe3f2", depth=26, shadow=4, width=3.4, edge="#2f5a84")
            c.solid(ellipse(cx, cy, 122, 118), "#efe6f7", depth=8, width=2.8, edge="#6a4f94")
            for x, long in ((-48, 54), (54, 30)):
                rod(cx + x - 19, cy, long, BLUE, 0, True)
                rod(cx + x + 19, cy, long, RED, 0, True)
        elif part == "polar_body":                         # small cell pinched off beside the egg
            c.solid([(cx - 10 + 240 * math.cos(math.radians(t)), py + 384 - 114 * math.sin(math.radians(t))) for t in range(0, 181, 4)], "#fbe3d0", depth=0, width=3.2, edge="#a5642a")
            c.solid(ellipse(cx - 10, cy - 38, 118, 106), "#fbe3d0", depth=20, shadow=4, width=3.4, edge="#a5642a")
            rod(cx - 46, cy - 38, 50, BLUE, 10, True)
            rod(cx + 34, cy - 38, 28, RED, -12, True)
        else:                                              # sperm cell with its tail
            c.line(smooth([(cx + 56, cy), (cx + 120, cy + 22), (cx + 170, cy - 18), (cx + 214, cy + 20), (cx + 250, cy - 8)]), 11, "#2f5a84")
            c.solid(rounded(cx + 40, cy - 24, cx + 98, cy + 24, 14), "#a8c4de", depth=10, width=2.8, edge="#2f5a84")
            c.solid(smooth([(cx - 206, cy), (cx - 150, cy - 84), (cx - 40, cy - 100), (cx + 46, cy - 48), (cx + 46, cy + 48), (cx - 40, cy + 100), (cx - 150, cy + 84)], True), "#cfe3f2", depth=24, shadow=4, width=3.4, edge="#2f5a84")
            rod(cx - 96, cy, 50, RED, 8)
            rod(cx - 24, cy, 28, BLUE, -10)
    c.line([(330, 857), (380, 857)], 14, BLUE)
    c.text(488, 857, "from father", 26)
    c.line([(650, 857), (700, 857)], 14, RED)
    c.text(812, 857, "from mother", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


def _sperm(c: Canvas, x: float, y: float, angle: float, size: float = 1.0) -> None:
    tail = place(smooth([(-14, 0), (-44, 9), (-74, -8), (-104, 7), (-132, -3)]), x, y, angle, size)
    c.line(tail, 5 * size, "#2f4a6a")
    c.solid(place(smooth([(28, 0), (12, -13), (-12, -9), (-18, 0), (-12, 9), (12, 13)], True), x, y, angle, size), "#6f9fd0", depth=6, width=2, edge="#1f3a5a")
    c.solid(place([(28, 0), (17, -11), (11, 0), (17, 11)], x, y, angle, size), "#e8762a", depth=0, width=1.4, edge="#1f3a5a")


# ---- Q67: moments of the first week -----------------------------------------
def make_first_week(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fdf6f5")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 200
        if part == "cilia":                                # ciliated wall sweeping the egg along
            for y0, s in ((py + 60, 1), (py + 340, -1)):
                for k in range(12):
                    x = px + 72 + 41 * k
                    if y0 < py + 100 and k == 0:
                        continue
                    c.solid([(x, y0 - 30), (x + 40, y0 - 30), (x + 40, y0 + 30), (x, y0 + 30)], "#f5b8b0", depth=9, width=2.4, edge="#9a4a4a")
                    c.solid(ellipse(x + 20, y0 - s * 6, 9, 11), "#8a6fc0", depth=4, width=1.6, edge="#4a2f7a")
                    for j in range(5):
                        c.line(smooth([(x + 5 + 7.6 * j, y0 + s * 31), (x + 8 + 7.6 * j, y0 + s * 43), (x + 17 + 7.6 * j, y0 + s * 53)]), 2.6, "#9a4a4a")
            for k in range(14):
                a = k * math.pi / 7
                c.solid(ellipse(cx - 40 + 57 * math.cos(a), cy + 57 * math.sin(a), 12, 12), "#f2cf8a", depth=4, width=1.8, edge="#8a6414")
            c.solid(ellipse(cx - 40, cy, 49, 49), "#fbe3d0", depth=15, width=3, edge="#a5642a")
            c.solid(ellipse(cx - 32, cy - 4, 15, 15), "#8a6fc0", depth=5, width=2, edge="#4a2f7a")
            c.arrow([(cx + 52, cy), (cx + 160, cy)], 10, INK, 30)
        elif part in ("follicle", "granules"):
            arc = [(px + 250 + 330 * (1 - math.cos(math.radians(t))) * 0.62, cy + 182 * math.sin(math.radians(t))) for t in range(-88, 89, 4)]
            zona = [*arc, (px + 566, cy + 182), (px + 566, cy - 182)]
            c.solid(zona, "#cfe6f2" if part == "follicle" else "#7fb0cc", depth=0, width=3.2, edge="#2f6a8a")
            inner = [(px + 454 - 154 * math.cos(math.radians(t)), cy + 132 * math.sin(math.radians(t))) for t in range(-88, 89, 4)]
            c.solid([*inner, (px + 566, inner[-1][1]), (px + 566, inner[0][1])], "#fbe3d0", depth=0, width=3.2, edge="#a5642a")
            if part == "follicle":
                for k in range(17):
                    t = math.radians(-66 + 132 * k / 16)
                    for ring in range(3):
                        x = px + 250 + 330 * (1 - math.cos(t)) * 0.62 - 24 - 40 * ring
                        y = cy + (182 - 4 * ring) * math.sin(t) + (10 if ring % 2 else 0)
                        if x > px + 62 and not (abs(y - cy) < 24 and ring < 3) and py + 20 < y < py + 372 and not (x < px + 84 and y < py + 84):
                            c.solid(ellipse(x, y, 19, 17), "#f2cf8a", depth=6, width=2, edge="#8a6414")
                            c.solid(ellipse(x, y, 6, 6), "#a5783a", depth=0, width=1)
                _sperm(c, px + 200, cy, 0, 1.0)
                for q in inner[5:-5:4]:
                    c.solid(ellipse(q[0] + 19, cy + (q[1] - cy) * 0.86, 8, 8), "#c0392b", depth=3, width=1.4, edge="#6a1414")
            else:
                for k in range(9):
                    q = inner[3 + k * (len(inner) - 7) // 8]
                    c.solid(ellipse(q[0] - 2, q[1], 13, 13), "#fbe3d0", depth=0, width=2.4, edge="#a5642a")
                    for j in range(3):
                        c.solid(ellipse(q[0] - 23 - 11 * j, q[1] + (7 if j % 2 else -5), 5, 5), "#c0392b", depth=2, width=1)
                for y, a in ((-96, 14), (-28, 3), (66, -10), (132, -20)):
                    _sperm(c, px + 214 + 0.1 * abs(y), cy + y, a, 0.92)
                c.solid(place(smooth([(26, 0), (10, -13), (-14, -9), (-18, 0), (-14, 9), (10, 13)], True), px + 440, cy + 8, 0), "#6f9fd0", depth=6, width=2, edge="#1f3a5a")
        else:                                              # blastocyst: outer cells send out hCG
            for k in range(22):
                a = 2 * math.pi * k / 22
                c.solid(place(ellipse(0, 0, 22, 15), cx + 122 * math.cos(a), cy + 122 * math.sin(a), math.degrees(a) + 90), "#8fc7a8", depth=7, shadow=1, width=2.4, edge="#1f5a3a")
            c.solid(ellipse(cx, cy, 107, 107), "#eef6fb", depth=0, width=1.8, edge="#8ab0a0")
            for x, y in ((-64, -56), (-34, -72), (-72, -22), (-40, -38), (-10, -54), (-46, -6), (-14, -22)):
                c.solid(ellipse(cx + x, cy + y, 20, 19), "#f2a56a", depth=7, width=2.2, edge="#8a4414")
            for a in (-100, -60, -20, 20, 60, 100, 140, 180, 220):
                q = math.radians(a)
                x, y = cx + 174 * math.cos(q) * 1.1, cy + 158 * math.sin(q)
                c.solid([(x, y - 11), (x + 11, y), (x, y + 11), (x - 11, y)], "#8a4fb0", depth=4, width=1.8)
                if a in (-20, 60, 140, 220):
                    c.arrow([(cx + 146 * math.cos(q + 0.3), cy + 146 * math.sin(q + 0.3)), (cx + 184 * math.cos(q + 0.3), cy + 176 * math.sin(q + 0.3))], 5, "#5a2f84", 16)
    _letters(c, corners)
    return c.save(spec.asset_id)


def _embryo(c: Canvas, x: float, y: float, size: float) -> None:
    """A curled early embryo, head at upper left."""
    body = [(-10, -86), (-64, -78), (-92, -36), (-80, 6), (-42, 14), (-30, 34), (-44, 66), (-14, 92), (34, 88), (74, 48), (84, -8), (62, -58), (26, -82)]
    c.solid(place(smooth(body, True), x, y, 0, size), "#f2a59c", depth=22 * size, shadow=2, width=3, edge="#8a3a34")
    c.solid(place(ellipse(-56, -36, 11, 11), x, y, 0, size), "#2a2f3a", depth=3, width=1.6)
    for a, b in (((20, 0), (-10, 22)), ((44, 46), (12, 60))):
        c.line(place(smooth([a, ((a[0] + b[0]) / 2 - 4, (a[1] + b[1]) / 2 + 8), b]), x, y, 0, size), 17 * size, "#8a3a34")
        c.line(place(smooth([a, ((a[0] + b[0]) / 2 - 4, (a[1] + b[1]) / 2 + 8), b]), x, y, 0, size), 12 * size, "#f7bdb4")
    c.solid(place(ellipse(-24, 10, 13, 15), x, y, 0, size), "#c0302a", depth=5, width=2, edge="#6a1414")
    for k in range(7):
        a = math.radians(-58 + 22 * k)
        c.line(place([(8 + 62 * math.cos(a), 4 + 70 * math.sin(a)), (8 + 50 * math.cos(a), 4 + 57 * math.sin(a))], x, y, 0, size), 2.4, "#8a3a34")


# ---- Q68: membranes in an egg -----------------------------------------------
def make_egg_membranes(spec) -> Path:
    c = Canvas(1240, 860)
    c.solid(rounded(12, 12, 1228, 848, 30), "#f4f8f6", depth=0, width=2.2, edge="#c3ced9")

    def egg(share, dx=0.0):
        pts = []
        for k in range(120):
            a = 2 * math.pi * k / 120
            wide = 420 * (1 + 0.08 * math.cos(a))
            pts.append((620 + dx + share * wide * math.cos(a), 430 + share * 330 * math.sin(a) * (1 - 0.07 * math.cos(a))))
        return pts
    c.solid(egg(1.0), "#f3e6d3", depth=26, shadow=8, width=3.8, edge="#8a6a4a")
    c.solid(egg(0.95), "#fdfaf2", depth=0, width=2.4, edge="#b99a74")
    c.solid(egg(0.905), "#fdf3d8", depth=0, width=7, edge="#8a4fb0")
    # allantois spreads under the chorion, yolk hangs below the embryo
    c.solid(smooth([(676, 400), (760, 300), (860, 220), (950, 290), (990, 420), (950, 560), (860, 650), (790, 560), (720, 470)], True), "#bfe3c8", depth=18, width=6, edge="#2f8a5a")
    c.solid(smooth([(520, 470), (640, 474), (742, 540), (742, 640), (620, 706), (450, 690), (340, 600), (380, 510)], True), "#f7c53a", depth=36, width=6, edge="#c9820a")
    for pts in ([(560, 480), (520, 560), (440, 610)], [(576, 484), (590, 580), (560, 670)], [(596, 484), (660, 560), (700, 610)]):
        c.line(smooth(pts), 4.4, "#c0392b")
    c.line(smooth([(604, 420), (650, 430), (700, 410)]), 21, "#2f8a5a")
    c.line(smooth([(604, 420), (650, 430), (700, 410)]), 13, "#bfe3c8")
    c.line([(566, 420), (566, 486)], 25, "#c9820a")
    c.line([(566, 420), (566, 486)], 16, "#f7c53a")
    c.solid(ellipse(510, 312, 172, 140), "#d6ecf8", depth=12, width=6, edge="#2f7fb8")
    _embryo(c, 516, 316, 1.12)
    places = {"amnion": ((350, 350), (120, 250)), "allantois": ((880, 420), (1140, 560)), "yolk_sac": ((470, 620), (190, 740)), "chorion": ((762, 159), (1060, 90))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q69: membranes in the womb ---------------------------------------------
def make_womb_membranes(spec) -> Path:
    c = Canvas(1240, 900)
    c.solid(rounded(12, 12, 1228, 888, 30), "#fbf4f3", depth=0, width=2.2, edge="#c3ced9")
    cx, cy = 620, 450
    for k in range(34):                                    # branching villi all round
        a = 2 * math.pi * k / 34
        long = 62 if -2.4 < math.atan2(math.sin(a), math.cos(a)) < -0.1 else 40
        for da, reach in ((0, 1.0), (-0.055, 0.8), (0.055, 0.8)):
            tip = (cx + (318 + long * reach) * math.cos(a + da), cy + (318 + long * reach) * math.sin(a + da))
            base = (cx + 316 * math.cos(a), cy + 316 * math.sin(a))
            c.line([base, tip], 17, "#8a2f34")
            c.line([base, tip], 11, "#e0786a")
    c.solid(ellipse(cx, cy, 326, 326), "#e0786a", depth=0, width=3.2, edge="#8a2f34")
    c.solid(ellipse(cx, cy, 300, 300), "#fdf0ec", depth=0, width=2.6, edge="#8a2f34")
    c.solid(smooth([(700, 214), (768, 176), (800, 236), (772, 320), (700, 380), (654, 350), (668, 290)], True), "#e8c0b0", depth=16, width=3, edge="#8a4a3a")
    for dx, tone in ((-9, "#c0302a"), (9, "#3f5fb0")):
        c.line(smooth([(768 + dx, 196), (742 + dx, 290), (668 + dx, 384)]), 6, tone)
    c.solid(ellipse(540, 470, 196, 176), "#d6ecf8", depth=14, width=6, edge="#2f7fb8")
    c.line(smooth([(600, 462), (690, 500), (772, 520)]), 23, "#c9820a")
    c.line(smooth([(600, 462), (690, 500), (772, 520)]), 14, "#f7d67a")
    c.solid(ellipse(808, 528, 62, 56), "#f7c53a", depth=20, shadow=2, width=5, edge="#c9820a")
    c.line(smooth([(692, 372), (640, 410), (580, 452)]), 34, "#8a4a3a")
    c.line(smooth([(692, 372), (640, 410), (580, 452)]), 26, "#e8c0b0")
    _embryo(c, 520, 474, 1.3)
    places = {"chorion": ((354, 292), (130, 170)), "amnion": ((420, 610), (150, 760)), "yolk_sac": ((820, 534), (1120, 640)), "cord": ((742, 270), (1110, 180))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q70: steps of the early embryo -----------------------------------------
def make_early_steps(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f6f8fb")
    outer, inner, middle = "#8fbbe0", "#f2cf6a", "#e0786a"
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 200
        if part == "cleavage":
            for x, y, r in ((-62, -62, 74), (62, -62, 74), (-62, 62, 74), (62, 62, 74)):
                c.solid(ellipse(cx + x * 1.05, cy + y * 1.05, r, r), "#b9d3ea", depth=26, shadow=3, width=3.2, edge="#2f5a84")
                c.solid(ellipse(cx + x * 1.05, cy + y * 1.05, 19, 19), "#8a6fc0", depth=6, width=2, edge="#4a2f7a")
        elif part == "blastula":
            for k in range(26):
                a, b = 2 * math.pi * k / 26, 2 * math.pi * (k + 0.96) / 26
                c.solid([(cx + 112 * math.cos(a), cy + 112 * math.sin(a)), (cx + 162 * math.cos(a), cy + 162 * math.sin(a)), (cx + 162 * math.cos(b), cy + 162 * math.sin(b)), (cx + 112 * math.cos(b), cy + 112 * math.sin(b))], "#b9d3ea", depth=9, shadow=1, width=2.4, edge="#2f5a84")
                m = (a + b) / 2
                c.solid(ellipse(cx + 137 * math.cos(m), cy + 137 * math.sin(m), 9, 9), "#8a6fc0", depth=3, width=1.4, edge="#4a2f7a")
        elif part == "gastrula":                           # cells rolling in through one opening
            def ring(r, t):
                return cx + r * math.cos(math.radians(t)), cy + r * math.sin(math.radians(t))
            lips = []
            for s in (-1, 1):                              # each lip turns the outer layer into the inner one
                mx, my = ring(126, s * 36)
                a = math.radians(s * 36)
                lips.append([(mx + 34 * (math.cos(f) * math.cos(a) + s * math.sin(f) * math.sin(a)), my + 34 * (math.cos(f) * math.sin(a) - s * math.sin(f) * math.cos(a))) for f in [math.pi * k / 16 for k in range(17)]])
            outside, inside = [ring(160, t) for t in range(36, 325, 4)], [ring(92, t) for t in range(36, 325, 4)]
            for pts in (outside, inside, *lips):
                c.line(pts, 43, "#2f4a64")
            for pts in (inside, *(lip[8:] for lip in lips)):
                c.line(pts, 36, inner)
            for pts in (outside, *(lip[:9] for lip in lips)):
                c.line(pts, 36, outer)
            for s in (-1, 1):
                c.arrow(smooth([(cx + 200, cy + s * 112), (cx + 212, cy + s * 48), (cx + 164, cy + s * 11), (cx + 84, cy + s * 11)]), 6, "#c0202a", 19)
            for t in range(60, 301, 24):
                c.solid(ellipse(cx + 126 * math.cos(math.radians(t)), cy + 126 * math.sin(math.radians(t)), 9, 9), middle, depth=4, width=1.6, edge="#7a2a24")
        else:                                              # neural tube closing over the notochord
            c.solid(ellipse(cx, cy + 24, 190, 146), outer, depth=16, shadow=4, width=3.2, edge="#2f5a84")
            c.solid(ellipse(cx, cy + 26, 170, 126), "#fbf3ee", depth=0, width=2.2, edge="#2f5a84")
            for s in (-1, 1):
                c.solid(ellipse(cx + s * 84, cy - 28, 40, 33), middle, depth=12, width=2.4, edge="#7a2a24")
                c.solid(smooth([(cx + s * 120, cy + 6), (cx + s * 146, cy + 34), (cx + s * 104, cy + 112), (cx + s * 76, cy + 104), (cx + s * 112, cy + 40)], True), middle, depth=7, width=2.2, edge="#7a2a24")
            c.solid(ellipse(cx, cy + 70, 68, 48), inner, depth=12, width=2.8, edge="#8a6414")
            c.solid(ellipse(cx, cy + 70, 42, 26), "#fdfaf0", depth=0, width=2, edge="#8a6414")
            c.solid(ellipse(cx, cy + 2, 18, 17), "#8fd0a5", depth=7, width=2.4, edge="#1f5a3a")
            groove = [*smooth([(cx - 66, cy - 128), (cx - 48, cy - 146), (cx - 26, cy - 124), (cx - 17, cy - 84), (cx, cy - 62), (cx + 17, cy - 84), (cx + 26, cy - 124), (cx + 48, cy - 146), (cx + 66, cy - 128)]), *smooth([(cx + 66, cy - 128), (cx + 48, cy - 72), (cx + 26, cy - 34), (cx, cy - 26), (cx - 26, cy - 34), (cx - 48, cy - 72), (cx - 66, cy - 128)])[1:-1]]
            c.solid(groove, "#7a5fc0", depth=11, width=3, edge="#3a2f7a")
            for s in (-1, 1):
                c.arrow([(cx + s * 98, cy - 156), (cx + s * 52, cy - 164)], 5, "#c0202a", 16)
    for x, tone, words, gap, edge in ((170, outer, "ectoderm", 92, "#2f5a84"), (390, middle, "mesoderm", 96, "#7a2a24"), (618, inner, "endoderm", 94, "#8a6414"), (842, "#7a5fc0", "neural plate", 112, "#3a2f7a")):
        c.solid(rounded(x - 18, 844, x + 18, 870, 7), tone, depth=5, width=2, edge=edge)
        c.text(x + gap, 857, words, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
