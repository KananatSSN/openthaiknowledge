"""Cleaving eggs, four ways to ask why, innate behaviour, courtship signals and learning.

Drawn with the illustration kit from ``otk.sets._support.instinct_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

NUCLEUS, NUCLEUS_EDGE = "#7a4fa0", "#4a2a70"
LEAF, STEM = "#6fae4a", "#3f6e2a"


def _bird(c: Canvas, x: float, y: float, size: float, colour: str, face: int = 1, sings: bool = False) -> None:
    """A small perching bird; ``face`` 1 looks right."""
    edge = mix(colour, "#1c2430", 0.55)

    def at(points):
        return [(x + face * size * px, y + size * py) for px, py in points]
    for dx in (-6, 10):
        c.line(at([(dx, 34), (dx + 3, 58)]), 4 * size, "#7a5a2a")
    c.solid(at(smooth([(-44, 6), (-104, 40), (-92, 52), (-34, 28)], True)), edge, depth=5, width=2)
    c.solid(at(smooth([(-52, 14), (-36, -20), (8, -34), (30, -58), (56, -58), (66, -36), (54, -8), (40, 24), (4, 40), (-34, 34)], True)), colour, depth=20 * size, shadow=3, width=2.4, edge=edge)
    c.solid(at(smooth([(-54, 12), (-20, -12), (22, -8), (10, 18), (-30, 26)], True)), mix(colour, "#1c2430", 0.25), depth=8 * size, width=2, edge=edge)
    if sings:
        c.solid(at([(62, -46), (92, -60), (66, -38)]), "#f0a030", depth=3, width=1.8, edge="#8a5a10")
        c.solid(at([(64, -36), (90, -28), (62, -30)]), "#f0a030", depth=3, width=1.8, edge="#8a5a10")
    else:
        c.solid(at([(62, -46), (90, -38), (62, -30)]), "#f0a030", depth=3, width=1.8, edge="#8a5a10")
    c.solid(at(ellipse(48, -43, 5, 5)), "#14181d", depth=0, width=1)


def _note(c: Canvas, x: float, y: float, colour: str = "#4a5a7a") -> None:
    c.solid(place(ellipse(0, 0, 9, 7), x, y, -20), colour, depth=3, width=1.4)
    c.line([(x + 8, y - 3), (x + 8, y - 34), (x + 20, y - 28)], 4, colour)


# ---- Q81: cleaving eggs -----------------------------------------------------
def make_cleavage_patterns(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    yolk, clear = "#f5c13a", "#fbead0"
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 200
        if part == "bird":                                 # a small disc divides on top of the yolk
            c.solid(ellipse(cx, cy + 26, 168, 150), yolk, depth=70, shadow=6, width=3.4, edge="#a5741a")
            disc = smooth([(cx - 92, cy - 100), (cx, cy - 142), (cx + 92, cy - 100), (cx + 40, cy - 84), (cx, cy - 80), (cx - 40, cy - 84)], True)
            c.solid(disc, clear, depth=12, width=3, edge="#8a5a4a")
            for dx in (-46, -16, 16, 46):
                c.line([(cx + dx, cy - 132 + abs(dx) * 0.3), (cx + dx * 0.9, cy - 100)], 3.6, "#8a5a4a")
            for dx in (-62, -31, 0, 31, 62):
                c.solid(ellipse(cx + dx, cy - 112 + abs(dx) * 0.13, 7, 7), NUCLEUS, depth=3, width=1.4, edge=NUCLEUS_EDGE)
        elif part == "frog":                               # small cells above, large yolky cells below
            for dx, dy, rx, ry, colour in ((-84, 70, 88, 86, "#f0d27a"), (84, 70, 88, 86, "#f0d27a"), (0, 84, 80, 80, yolk), (-62, -56, 62, 54, "#b98a5a"), (62, -56, 62, 54, "#b98a5a"), (0, -72, 58, 50, "#a5744a"), (0, -34, 60, 50, "#c99a6a")):
                c.solid(ellipse(cx + dx, cy + dy, rx, ry), colour, depth=ry * 0.5, shadow=3, width=3, edge="#6a4420")
        elif part == "sea_urchin":                         # eight cells of one size
            for dx, dy in ((-54, -68), (54, -68), (-54, 68), (54, 68)):
                c.solid(ellipse(cx + dx * 1.24, cy + dy * 0.96 - 12, 66, 64), "#dfa9b4", depth=26, width=3, edge="#8a4a5a")
            for dx, dy in ((-54, -58), (54, -58), (-54, 62), (54, 62)):
                c.solid(ellipse(cx + dx, cy + dy, 65, 63), "#f3cdd4", depth=30, shadow=3, width=3, edge="#8a4a5a")
                c.solid(ellipse(cx + dx, cy + dy, 13, 13), NUCLEUS, depth=5, width=1.8, edge=NUCLEUS_EDGE)
        else:                                              # nuclei in one shared egg, moving to the edge
            c.solid(ellipse(cx, cy, 226, 118), clear, depth=20, shadow=6, width=3.6, edge="#8a5a4a")
            c.solid(ellipse(cx, cy, 186, 84), yolk, depth=40, width=2.4, edge="#c9952a")
            for k in range(26):
                a = 2 * math.pi * k / 26
                c.solid(ellipse(cx + 205 * math.cos(a), cy + 100 * math.sin(a), 8.5, 8.5), NUCLEUS, depth=4, width=1.5, edge=NUCLEUS_EDGE)
            for x, y in ((-80, 10), (-20, -26), (40, 20), (100, -14), (10, 44), (-110, -30)):
                c.solid(ellipse(cx + x, cy + y, 8.5, 8.5), NUCLEUS, depth=4, width=1.5, edge=NUCLEUS_EDGE)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q82: four ways to ask why a bird sings ---------------------------------
def make_four_whys(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f3f8fb")
    blue = "#6f9fd0"
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 200
        if part == "brain":                                # head with the brain and hormone at work
            head = smooth([(cx - 130, cy + 170), (cx - 156, cy + 40), (cx - 120, cy - 90), (cx - 10, cy - 146), (cx + 96, cy - 100), (cx + 124, cy - 20), (cx + 96, cy + 60), (cx + 40, cy + 100), (cx + 30, cy + 170)])
            c.solid(head + [head[0]], blue, depth=40, shadow=5, width=3.2, edge="#2f4f7a")
            c.solid([(cx + 112, cy - 60), (cx + 222, cy - 76), (cx + 122, cy - 18)], "#f0a030", depth=8, width=2.8, edge="#8a5a10")
            c.solid([(cx + 120, cy - 8), (cx + 208, cy + 22), (cx + 104, cy + 26)], "#f0a030", depth=8, width=2.8, edge="#8a5a10")
            c.solid(ellipse(cx + 64, cy - 56, 13, 13), "#14181d", depth=0, width=3, edge="#ffffff")
            c.solid(smooth([(cx - 100, cy - 20), (cx - 84, cy - 90), (cx - 20, cy - 114), (cx + 32, cy - 84), (cx + 22, cy - 34), (cx - 34, cy - 8), (cx - 62, cy + 24)], True), "#f3c0c0", depth=20, width=2.8, edge="#8a4a50")
            for dx, dy, r in ((-56, -58, 17), (-10, -70, 13)):
                c.solid(ellipse(cx + dx, cy + dy, r, r), "#d9483f", depth=7, width=2)
            c.line(smooth([(cx - 40, cy - 50), (cx - 70, cy + 40), (cx - 40, cy + 130)]), 6, "#e0a02e")
            for k in range(9):
                c.solid(ellipse(cx - 100 + 20 * (k % 3) + 6 * (k // 3), cy + 70 + 28 * (k // 3), 6, 6), "#5f9a4a", depth=3, width=1.4)
        elif part == "tutor":                              # a young bird hears the father
            branch = [(px + 60, py + 322), (px + 556, py + 306)]
            c.line(branch, 20, "#6a4a24")
            c.tube(branch, 15, "#a5784a", depth=5)
            _bird(c, px + 178, py + 224, 1.45, blue, 1, True)
            _bird(c, px + 462, py + 258, 0.92, "#c9b48a", -1)
            for x, y in ((px + 324, py + 126), (px + 366, py + 166), (px + 390, py + 104)):
                _note(c, x, y)
        elif part == "offspring":                          # singing pays in young raised
            for col, (count, sings) in enumerate(((5, True), (2, False))):
                x = px + 180 + 246 * col
                _bird(c, x - 6, py + 118, 1.05, blue, 1, sings)
                if sings:
                    _note(c, x + 100, py + 52)
                    _note(c, x + 124, py + 88)
                c.solid(smooth([(x - 96, py + 278), (x + 96, py + 278), (x + 62, py + 344), (x - 62, py + 344)], True), "#a5784a", depth=18, shadow=4, width=3, edge="#5a3a1c")
                for k in range(6):
                    c.line(smooth([(x - 84 + 26 * k, py + 330 - 10 * (k % 2)), (x - 60 + 26 * k, py + 306), (x - 40 + 24 * k, py + 326)]), 3, "#6a4a24")
                for k in range(count):
                    bx = x + (k - (count - 1) / 2) * 33
                    c.solid(ellipse(bx, py + 264, 15, 17), "#e8cfa0", depth=8, width=2.2)
                    c.solid([(bx - 9, py + 250), (bx, py + 226), (bx + 9, py + 250)], "#f0a030", depth=3, width=1.8)
                    c.solid(ellipse(bx + 6, py + 260, 3, 3), "#14181d", depth=0, width=1)
        else:                                              # song traced on a family tree
            for line in ([(px + 84, py + 200), (px + 150, py + 200)], [(px + 150, py + 106), (px + 150, py + 292)], [(px + 150, py + 292), (px + 420, py + 292)], [(px + 150, py + 106), (px + 250, py + 106)], [(px + 250, py + 66), (px + 250, py + 166)], [(px + 250, py + 66), (px + 420, py + 66)], [(px + 250, py + 166), (px + 330, py + 166)], [(px + 330, py + 132), (px + 330, py + 208)], [(px + 330, py + 132), (px + 420, py + 132)], [(px + 330, py + 208), (px + 420, py + 208)]):
                c.line(line, 6, INK)
            for y, colour, sings in ((66, "#d98a5a", True), (132, blue, True), (208, "#8fbf6a", True), (292, "#b9b0a0", False)):
                _bird(c, px + 474, py + y + 4, 0.56, colour, 1, sings)
                if sings:
                    _note(c, px + 544, py + y - 6)
            c.solid(ellipse(px + 200, py + 106, 15, 15), "#d9483f", depth=6, width=2.4)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q83: innate behaviour --------------------------------------------------
def make_innate_kinds(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f3f7ec")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "egg_rolling":                          # goose reaches for an egg that is gone
            c.solid(smooth([(px + 60, py + 344), (px + 130, py + 292), (px + 300, py + 292), (px + 350, py + 344)]) + [(px + 60, py + 344)], "#c9a565", depth=14, shadow=3, width=3, edge="#6a4a1a")
            for k in range(9):
                x = px + 92 + 28 * k
                c.line([(x, py + 340), (x + 22, py + 300)], 3, "#8a6424")
            c.solid(smooth([(px + 96, py + 240), (px + 120, py + 176), (px + 220, py + 158), (px + 300, py + 190), (px + 320, py + 250), (px + 270, py + 306), (px + 160, py + 308)], True), "#a5adb5", depth=40, shadow=5, width=3.2, edge="#4a5560")
            neck = smooth([(px + 284, py + 206), (px + 340, py + 132), (px + 410, py + 140), (px + 438, py + 218), (px + 440, py + 272)])
            c.line(neck, 47, "#4a5560")
            c.tube(neck, 41, "#a5adb5", depth=16)
            c.solid(place(ellipse(0, 0, 36, 25), px + 438, py + 278, 76), "#a5adb5", depth=14, width=3, edge="#4a5560")
            c.solid([(px + 420, py + 300), (px + 416, py + 340), (px + 452, py + 306)], "#f0a030", depth=6, width=2.6, edge="#8a5a10")
            c.solid(ellipse(px + 450, py + 270, 5, 5), "#14181d", depth=0, width=1)
            c.line([(px + 356, py + 344), (px + 560, py + 344)], 4, "#8a7a4a")
            c.line(ellipse(px + 510, py + 316, 34, 26), 3, "#9aa3ab")
            c.arrow([(px + 408, py + 366), (px + 330, py + 366)], 7, INK, 22)
        elif part == "knee_jerk":
            thigh, shin = [(px + 90, py + 150), (px + 336, py + 170)], [(px + 336, py + 170), (px + 392, py + 320)]
            skin, edge = "#f0c8a8", "#8a5a3a"
            c.solid(rounded(px + 66, py + 192, px + 270, py + 240, 10), "#8fa8b8", depth=12, width=2.8)
            c.line(thigh + shin[1:], 78, edge)
            c.line(thigh + shin[1:], 71, skin)
            c.solid(smooth([(px + 366, py + 318), (px + 424, py + 300), (px + 486, py + 316), (px + 480, py + 344), (px + 384, py + 356)], True), skin, depth=10, width=3, edge=edge)
            c.arrow(smooth([(px + 460, py + 322), (px + 508, py + 288), (px + 520, py + 244)]), 7, INK, 24)
            c.line([(px + 492, py + 92), (px + 392, py + 164)], 12, "#6a4a24")
            c.solid(place(rounded(-20, -30, 20, 30, 9), px + 390, py + 166, 54), "#d9483f", depth=11, shadow=3, width=2.8)
        else:                                              # paths of small animals
            if part == "kinesis":
                c.solid(rounded(px + 60, py + 30, px + 310, py + 372, 18), "#f7edc8", depth=0, width=2, edge="#b9a86a")
                c.solid(rounded(px + 310, py + 30, px + 556, py + 372, 18), "#a9c4ae", depth=0, width=2, edge="#6a8a70")
                quick = smooth([(px + 96, py + 330), (px + 190, py + 280), (px + 100, py + 210), (px + 230, py + 170), (px + 140, py + 86), (px + 280, py + 70), (px + 350, py + 130)])
                slow = smooth([(px + 350, py + 130), (px + 390, py + 150), (px + 372, py + 184), (px + 412, py + 192), (px + 400, py + 226), (px + 440, py + 226)])
                c.line(quick, 4, "#5a6570")
                c.line(slow, 4, "#5a6570")
                spots = ((quick[8], 140), (quick[len(quick) // 2], -30), ((px + 440, py + 226), 10), ((px + 480, py + 118), 70), ((px + 404, py + 316), -40), ((px + 500, py + 306), 160))
            else:
                c.solid(rounded(px + 60, py + 30, px + 556, py + 372, 18), "#3f4f6a", depth=0, width=2, edge="#26324a")
                for r, tone in ((150, 0.16), (108, 0.3), (66, 0.5)):
                    c.shape(ellipse(px + 470, py + 130, r * 0.58, r * 0.58), mix("#3f4f6a", "#ffe9a0", tone), depth=0)
                c.solid(ellipse(px + 470, py + 130, 25, 27), "#ffe27a", depth=10, width=2.6)
                c.solid(rounded(px + 458, py + 154, px + 482, py + 176, 4), "#9aa3ab", depth=5, width=2.2)
                spots = []
                for x, y in ((px + 110, py + 330), (px + 100, py + 200), (px + 250, py + 326), (px + 180, py + 90)):
                    tx, ty = px + 470 - x, py + 130 - y
                    d = math.hypot(tx, ty)
                    ux, uy = tx / d, ty / d
                    c.arrow([(x + 34 * ux, y + 34 * uy), (x + (d - 104) * ux, y + (d - 104) * uy)], 5, "#ffffff", 18)
                    spots.append(((x, y), math.degrees(math.atan2(uy, ux))))
            for (x, y), turn in spots:
                if part == "kinesis":                      # woodlouse
                    c.solid(place(ellipse(0, 0, 25, 15), x, y, turn), "#7d8b99", depth=9, shadow=2, width=2.2, edge="#3a4552")
                    for dx in (-13, -4, 5, 14):
                        c.line(place([(dx, -14), (dx + 2, 0), (dx, 14)], x, y, turn), 2, "#3a4552")
                else:                                      # moth
                    for s in (-1, 1):
                        c.solid(place(smooth([(8, s * 4), (-4, s * 30), (-26, s * 28), (-18, s * 6)], True), x, y, turn), "#d9c49a", depth=6, shadow=2, width=2, edge="#7a6434")
                    c.solid(place(ellipse(0, 0, 21, 7), x, y, turn), "#8a6a3a", depth=5, width=1.8)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q84: courtship signals -------------------------------------------------
def make_courtship_signals(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef5ea")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 200
        if part == "firefly":
            c.solid(rounded(px + 8, py + 8, px + 568, py + 382, 22), "#26324a", depth=0, width=1.6, edge="#18202f")
            for x, y, turn, size in ((cx - 120, cy - 40, -20, 1.0), (cx + 130, cy + 80, 200, 0.86)):
                glow = place([(-58, 0)], x, y, turn, size)[0]
                for r, tone in ((78, 0.14), (56, 0.32), (36, 0.62)):
                    c.shape(ellipse(*glow, r, r), mix("#26324a", "#e8ff7a", tone), depth=0)
                for s in (-1, 1):
                    c.solid(place(smooth([(26, s * 8), (0, s * 62), (-50, s * 76), (-28, s * 18)], True), x, y, turn, size), "#5a4a3a", depth=9, width=2.2, edge="#1c1814")
                    for dx in (-14, 6, 24):
                        c.line(place([(dx, s * 10), (dx + 12, s * 34)], x, y, turn, size), 3.4, "#1c1814")
                c.solid(place(ellipse(-12, 0, 48, 19), x, y, turn, size), "#4a3a2c", depth=9, width=2.2, edge="#14100c")
                c.solid(place(ellipse(-54, 0, 22, 15), x, y, turn, size), "#f3ff8a", depth=6, width=2.2, edge="#8a9a2a")
                c.solid(place(ellipse(42, 0, 19, 17), x, y, turn, size), "#d9604a", depth=7, width=2.2, edge="#14100c")
        elif part == "cicada":
            trunk = [(cx - 60, py + 78), (cx - 60, py + 314)]
            c.line(trunk, 128, "#5a3a1c")
            c.tube(trunk, 120, "#9a7044", depth=34)
            for k in range(7):
                x, y = cx - 108 + 32 * (k % 4), py + 50 + 40 * k
                c.line(smooth([(x, y), (x + 8, y + 18), (x, y + 36)]), 3, "#6a4a24")
            c.solid(smooth([(cx - 62, cy - 92), (cx - 24, cy - 74), (cx - 20, cy - 20), (cx - 34, cy + 60), (cx - 60, cy + 104), (cx - 86, cy + 60), (cx - 100, cy - 20), (cx - 96, cy - 74)], True), "#5f7a3a", depth=20, shadow=4, width=3, edge="#2a3a14")
            for s in (-1, 1):
                c.solid(smooth([(cx - 60 + s * 26, cy - 48), (cx - 60 + s * 66, cy + 10), (cx - 60 + s * 58, cy + 116), (cx - 60 + s * 20, cy + 112), (cx - 60 + s * 8, cy + 10)], True), "#dfeaf0", depth=8, width=2.4, edge="#4a5a4a")
                for k in range(3):
                    c.line(smooth([(cx - 60 + s * 26, cy - 36), (cx - 60 + s * (30 + 12 * k), cy + 30), (cx - 60 + s * (26 + 12 * k), cy + 104)]), 2, "#7a8a7a")
                c.solid(ellipse(cx - 60 + s * 34, cy - 82, 11, 11), "#c0392b", depth=5, width=2)
            for r in (70, 110, 150):
                c.line([(cx + 20 + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(-42, 43, 4)], 7, "#4a7fb0")
        elif part == "silk_moth":
            for x, y, size, face in ((cx + 130, cy + 60, 0.94, -1), (cx - 128, cy - 24, 1.06, 1)):
                def at(points, x=x, y=y, size=size, face=face):
                    return [(x + face * size * a, y + size * b) for a, b in points]
                for s in (-1, 1):
                    c.solid(at(smooth([(0, s * 10), (32, s * 70), (6, s * 112), (-42, s * 92), (-52, s * 24)], True)), "#f3ead2", depth=14, shadow=3, width=2.8, edge="#8a7a54")
                    c.line(at(smooth([(18, s * 80), (-14, s * 82), (-42, s * 70)])), 2.4, "#c9b88a")
                c.solid(at(ellipse(-14, 0, 58, 21)), "#e0d0a8", depth=11, width=2.6, edge="#8a7a54")
                for k in range(4):
                    c.line(at([(-54 + 18 * k, -16), (-54 + 18 * k, 16)]), 2.2, "#a5946a")
                male = face == 1
                for s in (-1, 1):
                    stalk = at(smooth([(42, s * 8), (72, s * 30), (92, s * 32)]))
                    c.line(stalk, 4, "#6a5a34")
                    for k in range(8 if male else 0):
                        t = stalk[min(len(stalk) - 1, int((k + 1) * (len(stalk) - 1) / 8))]
                        c.line([(t[0] - face * 7, t[1] + s * 13), t, (t[0] + face * 9, t[1] - s * 11)], 2.6, "#6a5a34")
            for k in range(26):
                x = cx + 66 - 150 * ((k * 0.7549) % 1)
                y = cy + 30 - 34 * ((k * 0.7549) % 1) + 60 * (((k * k * 0.371) % 1) - 0.5)
                c.solid(ellipse(x, y, 5.6, 5.6), "#c06ab0", depth=3, width=1.2)
        else:                                              # snails touch with their tentacles
            c.solid(rounded(px + 24, py + 316, px + 556, py + 352, 14), "#9ac07a", depth=8, width=2.4, edge=STEM)
            for face in (-1, 1):
                def at(points, face=face):
                    return [(cx + face * a, py + b) for a, b in points]
                c.solid(at(smooth([(230, 316), (120, 300), (70, 250), (42, 196), (18, 184), (10, 214), (22, 268), (50, 316)], True)), "#e0c49a", depth=18, shadow=3, width=3, edge="#7a5a30")
                for a, b in (((30, 192), (-14, 150)), ((22, 206), (-20, 186))):
                    c.line(at([a, b]), 9, "#7a5a30")
                    c.line(at([a, b]), 5, "#e0c49a")
                c.solid(at(ellipse(148, 226, 80, 76)), "#b9743a", depth=34, shadow=4, width=3.2, edge="#5a3214")
                spiral = [(148 + (66 - 5.2 * k) * math.cos(0.55 * k), 226 + (62 - 4.9 * k) * math.sin(0.55 * k)) for k in range(12)]
                c.line(at(smooth(spiral)), 5, "#5a3214")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q85: behaviour that changes --------------------------------------------
def make_behaviour_changes(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef6f4")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 200
        if part == "monkey":                               # a young one watches and copies
            c.solid(smooth([(px + 60, py + 346), (px + 200, py + 318), (px + 420, py + 328), (px + 534, py + 320), (px + 530, py + 372), (px + 60, py + 372)], True), "#8fc3dc", depth=8, width=2.2, edge="#4f86a5")
            for x, size, face in ((px + 196, 1.0, 1), (px + 446, 0.7, -1)):
                base = py + 330

                def at(points, x=x, size=size, face=face, base=base):
                    return [(x + face * size * a, base + size * b) for a, b in points]
                fur, edge, skin = "#a5845a", "#4a3820", "#f0c8a8"
                c.line(at(smooth([(-54, -40), (-110, -60), (-116, -130), (-88, -150)])), 15 * size, edge)
                c.line(at(smooth([(-54, -40), (-110, -60), (-116, -130), (-88, -150)])), 10 * size, fur)
                c.solid(at(smooth([(-64, -6), (-68, -90), (-24, -150), (24, -142), (46, -80), (44, -6)], True)), fur, depth=30 * size, shadow=4, width=3, edge=edge)
                c.solid(at(smooth([(-20, -4), (10, -56), (58, -44), (70, -2)], True)), fur, depth=16 * size, width=2.8, edge=edge)
                c.solid(at(ellipse(20, -178, 47, 45)), fur, depth=20 * size, shadow=3, width=3, edge=edge)
                c.solid(at(ellipse(-22, -184, 13, 16)), skin, depth=5, width=2.4, edge=edge)
                c.solid(at(ellipse(36, -172, 30, 32)), skin, depth=9, width=2.2, edge=edge)
                for dx in (28, 48):
                    c.solid(at(ellipse(dx, -182, 4.6, 5.4)), "#14181d", depth=0, width=1)
                c.line(at(smooth([(30, -158), (42, -154), (52, -160)])), 2.6, edge)
                arm = at(smooth([(22, -112), (70, -78), (92, -34)] if face == 1 else [(22, -112), (64, -96), (88, -60)]))
                c.line(arm, 23 * size, edge)
                c.line(arm, 17 * size, fur)
                hx, hy = arm[-1]
                c.solid(place(ellipse(0, 0, 25, 14), hx + face * 12, hy + 6, 14 * face), "#c05a68", depth=8, shadow=2, width=2.4, edge="#6a2430")
        elif part == "goslings":                           # first moving thing seen after hatching
            c.solid(rounded(px + 40, py + 318, px + 560, py + 350, 14), "#9ac07a", depth=6, width=2.2, edge=STEM)
            for x, w in ((px + 424, 1), (px + 474, -1)):
                c.solid(smooth([(x - 22, py + 40), (x + 24, py + 40), (x + 22, py + 230), (x - 18, py + 230)], True), "#5a7fb0", depth=14, width=2.8)
                c.solid(smooth([(x - 26, py + 220), (x + 24, py + 220), (x + 28, py + 292), (x + 66, py + 312), (x + 60, py + 326), (x - 26, py + 326)], True), "#3f6e4a", depth=14, shadow=3, width=2.8)
            for k in range(4):
                x, y = px + 112 + 78 * k, py + 270 + 5 * (k % 2)
                for dx in (-7, 9):
                    c.line([(x + dx, y + 24), (x + dx, y + 50)], 4, "#d9822a")
                c.solid(ellipse(x, y, 32, 25), "#f3d85a", depth=12, shadow=3, width=2.6, edge="#8a6a14")
                c.solid(ellipse(x + 20, y - 36, 18, 17), "#f3d85a", depth=8, width=2.6, edge="#8a6a14")
                c.solid([(x + 34, y - 42), (x + 54, y - 34), (x + 34, y - 28)], "#f0902a", depth=3, width=1.8)
                c.solid(ellipse(x + 25, y - 40, 3.4, 3.4), "#14181d", depth=0, width=1)
        elif part == "birds":                              # no longer afraid of a scarecrow
            c.solid(rounded(px + 24, py + 300, px + 556, py + 380, 14), "#d9b86a", depth=6, width=2.2, edge="#8a6a24")
            for k in range(15):
                x = px + 44 + 35 * k
                c.line(smooth([(x, py + 340), (x + 4, py + 290), (x + 12, py + 256)]), 4, "#a5842a")
            c.line([(cx, py + 90), (cx, py + 340)], 15, "#7a5a30")
            c.line([(cx - 128, py + 150), (cx + 128, py + 150)], 13, "#7a5a30")
            c.solid(smooth([(cx - 60, py + 128), (cx + 60, py + 128), (cx + 52, py + 250), (cx, py + 262), (cx - 52, py + 250)], True), "#c0564a", depth=18, shadow=4, width=3)
            for s in (-1, 1):
                c.solid(smooth([(cx + s * 50, py + 130), (cx + s * 118, py + 134), (cx + s * 118, py + 166), (cx + s * 50, py + 178)], True), "#c0564a", depth=10, width=2.8)
            c.solid(ellipse(cx, py + 88, 35, 37), "#f0dcb0", depth=14, width=2.8)
            for dx in (-12, 12):
                c.solid(ellipse(cx + dx, py + 82, 4.6, 5), "#14181d", depth=0, width=1)
            c.line(smooth([(cx - 13, py + 102), (cx, py + 109), (cx + 13, py + 102)]), 3, INK)
            c.solid(smooth([(cx - 66, py + 62), (cx, py + 52), (cx + 66, py + 62), (cx, py + 72)], True), "#8a6a34", depth=6, width=2.6)
            c.solid(smooth([(cx - 30, py + 60), (cx - 20, py + 28), (cx + 20, py + 28), (cx + 30, py + 60)], True), "#a5844a", depth=9, width=2.6)
            _bird(c, cx - 100, py + 104, 0.62, "#5a5f6a", 1)
            _bird(c, cx + 104, py + 104, 0.62, "#5a5f6a", -1)
            _bird(c, cx - 180, py + 268, 0.66, "#5a5f6a", 1)
        else:                                              # web spun with no lesson
            for (ax, ay), (bx, by) in (((px + 70, py + 380), (px + 110, py + 14)), ((px + 520, py + 380), (px + 540, py + 14))):
                c.line([(ax, ay), (bx, by)], 19, "#6a4a24")
                c.tube([(ax, ay), (bx, by)], 14, "#a5784a", depth=5)
            spokes = []
            for k in range(14):
                a = 2 * math.pi * k / 14
                r = 178 + 14 * math.cos(2 * a)
                spokes.append((math.cos(a) * r * 1.05, math.sin(a) * r * 0.96))
                c.line([(cx, cy - 2), (cx + spokes[-1][0], cy - 2 + spokes[-1][1])], 2.6, "#7d8b99")
            for ring in range(1, 9):
                t = ring / 8.6
                for k in range(14):
                    (x1, y1), (x2, y2) = spokes[k], spokes[(k + 1) % 14]
                    c.line(smooth([(cx + x1 * t, cy - 2 + y1 * t), (cx + (x1 + x2) / 2 * t * 0.93, cy - 2 + (y1 + y2) / 2 * t * 0.93), (cx + x2 * t, cy - 2 + y2 * t)]), 2, "#9aa7b3")
            for s in (-1, 1):
                for k, (ex, ey) in enumerate(((54, -74), (76, -30), (74, 26), (50, 74))):
                    c.line(smooth([(cx + s * 10, cy - 12 + 8 * k), (cx + s * ex * 0.7, cy + ey * 0.9 - 14), (cx + s * ex, cy + ey)]), 5, "#3a2a1c")
            c.solid(ellipse(cx, cy + 26, 27, 33), "#8a5a34", depth=14, shadow=3, width=2.8)
            c.solid(ellipse(cx, cy - 14, 18, 17), "#6a4424", depth=8, width=2.6)
    _letters(c, corners)
    return c.save(spec.asset_id)
