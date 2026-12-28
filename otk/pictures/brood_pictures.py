"""Where eggs meet sperm, a cuckoo chick, gastrulas, fruit-fly chromosomes and a sea otter's food.

Drawn with the illustration kit from ``otk.sets._support.brood_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from .illustration import INK, LEADER, Canvas, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels


# ---- Q95: where the eggs are fertilised -------------------------------------

def _sperm(c: Canvas, x, y, turn, size=1.0) -> None:
    a = math.radians(turn)
    tail = [(x - (6 + 5 * k) * size * math.cos(a) - 3 * size * math.sin(k * 1.5) * math.sin(a), y - (6 + 5 * k) * size * math.sin(a) + 3 * size * math.sin(k * 1.5) * math.cos(a))
            for k in range(6)]
    c.line(smooth(tail, steps=3), 2.2 * size, "#2f4f80")
    c.solid(ellipse(x, y, 6.5 * size, 4.5 * size, turn), "#3f6fb4", depth=3, width=1)


def _egg(c: Canvas, x, y, r=10) -> None:
    c.solid(ellipse(x, y, r, r), "#f3a24a", depth=r * 0.7, width=1.6, edge="#9c5a14")


def _fish(c: Canvas, x, y, size, colour, facing=1, turn=0.0, shark=False) -> None:
    dark, a = mix(colour, "#101820", 0.42), math.radians(turn)

    def put(points):
        return [(x + size * facing * (u * math.cos(a) - v * math.sin(a)), y + size * (u * math.sin(a) + v * math.cos(a))) for u, v in points]
    if shark:
        c.solid(put(smooth([(-128, 0), (-196, -58), (-172, -6), (-184, 36), (-130, 10)], True)), colour, depth=9, width=2.4, edge=dark)
        c.solid(put([(-6, -44), (-26, -96), (44, -40)]), colour, depth=7, width=2.4, edge=dark)
        c.solid(put(smooth([(178, -6), (120, -42), (20, -54), (-80, -26), (-140, -4), (-80, 26), (20, 48), (120, 32)], True)), colour, depth=30, shadow=5, width=2.8, edge=dark)
        c.solid(put([(62, 28), (30, 82), (92, 36)]), mix(colour, "#101820", 0.12), depth=6, width=2.4, edge=dark)
        for k in range(4):
            c.line(put(smooth([(100 - 9 * k, -16), (96 - 9 * k, 0), (100 - 9 * k, 14)], steps=4)), 2.6, dark)
        c.solid(put(ellipse(138, -12, 6, 6)), "#101820", depth=2, width=1)
    else:
        c.solid(put(smooth([(-62, 0), (-108, -40), (-98, 0), (-108, 40)], True)), mix(colour, "#ffffff", 0.2), depth=8, width=2.2, edge=dark)
        c.solid(put(smooth([(34, -34), (-6, -66), (-50, -48), (-46, -20)], True)), mix(colour, "#ffffff", 0.2), depth=7, width=2.2, edge=dark)
        c.solid(put(smooth([(84, 0), (50, -32), (0, -44), (-50, -22), (-74, 0), (-50, 22), (0, 42), (50, 30)], True)), colour, depth=26, shadow=4, width=2.6, edge=dark)
        c.solid(put(smooth([(16, 6), (-14, 28), (-24, 8)], True)), mix(colour, "#ffffff", 0.3), depth=5, width=2, edge=dark)
        c.solid(put(ellipse(54, -8, 8, 8)), "#ffffff", depth=3, width=1.6)
        c.shape(put(ellipse(56, -8, 4, 4)), "#101820", depth=0)


def make_fertilising_places(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        rng = Random(95)
        c.shape(rounded(px + 6, py + 6, px + 570, py + 385, 16), "#dff0f8", depth=0)
        if part == "seahorse":
            body, dark = "#e9b84a", "#94680f"
            x, y = px + 236, py + 10
            c.solid(smooth([(x - 22, y + 134), (x - 66, y + 140), (x - 62, y + 188), (x - 24, y + 194)], True), "#f6dc9a", depth=8, width=2.2, edge=dark)
            tail = smooth([(x + 26, y + 250), (x + 44, y + 306), (x + 16, y + 350), (x - 32, y + 340), (x - 36, y + 306), (x - 8, y + 302)])
            for k in range(len(tail) - 1):
                c.line(tail[k:k + 2], 37 - 24 * k / len(tail), dark)
            for k in range(len(tail) - 1):
                c.line(tail[k:k + 2], 31 - 23 * k / len(tail), body)
            c.solid(smooth([(x + 22, y + 60), (x + 56, y + 100), (x + 66, y + 160), (x + 54, y + 226), (x + 40, y + 268), (x + 6, y + 262), (x - 30, y + 200), (x - 34, y + 140), (x - 14, y + 90)],
                           True), body, depth=28, shadow=5, width=2.8, edge=dark)
            c.solid(smooth([(x - 26, y + 60), (x - 4, y + 32), (x + 34, y + 36), (x + 46, y + 70), (x + 90, y + 84), (x + 122, y + 82), (x + 124, y + 100), (x + 84, y + 106), (x + 40, y + 112),
                            (x - 2, y + 106)], True), body, depth=24, shadow=3, width=2.8, edge=dark)
            for dx in (-8, 8, 24):
                c.solid([(x + dx - 6, y + 40), (x + dx - 3, y + 18), (x + dx + 7, y + 38)], body, depth=4, width=2, edge=dark)
            c.solid(ellipse(x + 34, y + 68, 11, 11), "#ffffff", depth=4, width=2)
            c.shape(ellipse(x + 36, y + 68, 5, 5), "#101820", depth=0)
            for k in range(4):
                c.line(smooth([(x - 26, y + 126 + 22 * k), (x + 10, y + 134 + 22 * k), (x + 48, y + 122 + 22 * k)], steps=5), 2.4, dark, 0.65)
            c.solid(smooth([(x + 44, y + 150), (x + 112, y + 156), (x + 142, y + 212), (x + 110, y + 270), (x + 42, y + 272), (x + 26, y + 212)], True), "#f6dc9a", depth=16, shadow=4,
                    width=6, edge="#b98a2a")
            for k, (dx, dy) in enumerate(((60, 180), (92, 180), (54, 212), (86, 210), (116, 206), (62, 244), (96, 242))):
                _egg(c, x + dx, y + dy, 12)
                if k % 2:
                    _sperm(c, x + dx - 4, y + dy + 18, 60 * k, 0.9)
        elif part == "open_water":
            _fish(c, px + 156, py + 268, 0.95, "#5f9fd0", 1, -16)
            _fish(c, px + 418, py + 268, 0.95, "#e0785a", -1, -16)
            for _ in range(26):
                _egg(c, px + 288 + rng.gauss(0, 88), py + 118 + rng.gauss(0, 32), 7)
            for _ in range(80):
                _sperm(c, min(px + 548, max(px + 88, px + 288 + rng.gauss(0, 118))), max(py + 26, py + 122 + rng.gauss(0, 40)), rng.uniform(0, 360), 0.7)
        elif part == "nest":
            c.solid(smooth([(px + 8, py + 330), (px + 120, py + 318), (px + 190, py + 344), (px + 380, py + 346), (px + 450, py + 316), (px + 568, py + 328)]) +
                    [(px + 566, py + 380), (px + 10, py + 380)], "#e6cf9a", depth=10, width=2.2, edge="#a8894a")
            for k in range(26):
                _egg(c, px + 206 + 13.6 * (k % 13) + 6 * (k // 13), py + 336 - 14 * (k // 13), 9)
            for k in range(14):
                x = px + 176 + 18 * k + (0 if k < 7 else 6)
                if k in (0, 1, 12, 13):
                    c.line(smooth([(x, py + 344), (x + (-12 if k < 7 else 12), py + 290), (x + (4 if k < 7 else -4), py + 236)]), 7, "#4f9a5a")
            _fish(c, px + 296, py + 176, 1.25, "#c0584a", 1, 12)
            for _ in range(16):
                _sperm(c, px + 292 + rng.gauss(0, 60), py + 280 + rng.gauss(0, 12), rng.uniform(40, 140), 0.8)
        else:
            _fish(c, px + 306, py + 208, 1.32, "#8a9cb0", 1, 0, True)
            c.solid(smooth([(px + 208, py + 190), (px + 290, py + 166), (px + 384, py + 178), (px + 400, py + 214), (px + 340, py + 242), (px + 240, py + 236)], True), "#fbe0d8", depth=0,
                    width=3, edge="#a8604c")
            for dx, dy in ((330, 204), (364, 206), (298, 200)):
                _egg(c, px + dx, py + dy, 14)
            for dx, dy, turn in ((236, 206, 10), (256, 222, -12), (262, 194, 5), (286, 226, -20), (318, 226, -40)):
                _sperm(c, px + dx, py + dy, turn, 0.9)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q96: what sets off a cuckoo chick --------------------------------------

def _nest(c: Canvas, cx, cy, front: bool) -> None:
    rng = Random(7 if front else 8)
    if not front:
        c.solid(ellipse(cx, cy, 196, 46), "#6a4a2a", depth=0, width=3, edge="#3f2a14")
        return
    bowl = smooth([(cx - 200, cy), (cx - 100, cy + 36), (cx, cy + 46), (cx + 100, cy + 36), (cx + 200, cy)]) + smooth([(cx + 200, cy), (cx + 160, cy + 80), (cx, cy + 118), (cx - 160, cy + 80),
                                                                                                                (cx - 200, cy)])
    c.solid(bowl, "#a87a44", depth=30, shadow=5, width=3, edge="#5a3c18")
    for _ in range(46):
        x = cx + rng.uniform(-168, 150)
        room = 1 - ((x - cx) / 200) ** 2
        y = cy + 44 * room + rng.uniform(6, 58 * room + 7)
        tilt = rng.uniform(-11, 11)
        c.line(smooth([(x - 24, y), (x, y + tilt * 0.6), (x + 26, y + tilt)], steps=4), 3.2, rng.choice(("#7d5626", "#cfa56a", "#5a3c18")), 0.85)


def _chick(c: Canvas, x, y, gape=False, flip=1, size=1.0, colour="#e9a090") -> None:
    dark = mix(colour, "#3a1410", 0.5)

    def put(points):
        return [(x + flip * size * u, y + size * v) for u, v in points]
    c.solid(put(smooth([(-84, 24), (-88, -14), (-50, -34), (-4, -20), (34, -36), (60, -10), (52, 34), (0, 52), (-56, 48)], True)), colour, depth=28, shadow=3, width=2.6, edge=dark)
    head = (72, -52) if gape else (76, -28)
    c.line(put([(40, -8), head]), 41 * size, dark)
    c.line(put([(40, -8), head]), 35 * size, colour)
    if gape:
        c.solid(put([(62, -76), (56, -138), (92, -92), (134, -124), (102, -66)]), "#f0803a", depth=9, width=2.4, edge=dark)
        c.solid(put([(70, -80), (66, -122), (92, -84), (120, -112), (98, -70)]), "#c0282a", depth=0, width=1.4)
    else:
        c.solid(put([(96, -40), (134, -26), (98, -14)]), "#e0a04a", depth=6, width=2, edge=dark)
    c.solid(put(ellipse(head[0], head[1], 31, 28)), colour, depth=18, width=2.4, edge=dark)
    c.solid(put(ellipse(head[0] + 6, head[1] - 4, 11, 9)), mix(colour, "#40306a", 0.45), depth=4, width=1.4)
    c.line(put(smooth([(head[0] - 5, head[1] - 3), (head[0] + 6, head[1] + 1), (head[0] + 16, head[1] - 3)], steps=4)), 2.4, dark)
    c.solid(put(smooth([(-6, -6), (-44, 6), (-72, -14), (-52, -26), (-14, -20)], True)), mix(colour, "#ffffff", 0.18), depth=8, width=2, edge=dark)


def make_cuckoo_tests(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 296, py + 226
        _nest(c, cx, cy, False)
        if part == "touch":
            _chick(c, cx - 6, cy - 22)
            c.solid(ellipse(cx - 30, cy - 76, 47, 35, -10), "#8fc4d9", depth=24, shadow=3, width=2.6, edge="#3f7488")
            for dx, dy in ((-46, -84), (-20, -92), (-14, -66), (-38, -62), (0, -78)):
                c.shape(ellipse(cx + dx, cy + dy, 4, 3), "#4f7f94", depth=0)
        elif part == "sight":
            _chick(c, cx - 78, cy - 14)
            c.line([(cx + 128, py + 34), (cx + 128, cy - 118)], 3, "#7d8a99")
            c.solid(ellipse(cx + 128, cy - 90, 35, 45), "#5b6876", depth=12, shadow=3, width=2.6)
            for k in range(5):
                c.line([(cx + 34 + 13 * k, cy - 62 - 4 * k), (cx + 41 + 13 * k, cy - 64 - 4 * k)], 4, LEADER)
        elif part == "sound":
            _chick(c, cx - 78, cy - 14)
            c.solid(rounded(cx + 146, py + 86, cx + 236, py + 170, 10), "#5b6876", depth=14, shadow=4, width=2.6)
            c.solid(ellipse(cx + 191, py + 128, 29, 29), "#cfd8e0", depth=9, width=2.4)
            c.solid(ellipse(cx + 191, py + 128, 11, 11), "#3a4654", depth=5, width=1.6)
            for r in (34, 58, 82):
                c.line([(cx + 142 - r * math.cos(t), py + 130 + r * math.sin(t)) for t in (-0.7, -0.35, 0, 0.35, 0.7)], 5, "#d9704a")
        else:
            _chick(c, cx - 40, cy - 14, True)
        _nest(c, cx, cy, True)
        words = {"touch": "egg on its back", "sight": "round shape in view", "sound": "sound of chicks", "hunger": "hungry, nothing near"}[part]
        c.text(cx + 10, py + 368, words, 23, "#4a5765")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q97: gastrulas ---------------------------------------------------------

BLUE, RED, YELLOW = "#6fa8dc", "#e07a6a", "#f0c85a"


def _beads(c: Canvas, path, r, colour) -> None:
    """Cells side by side along a path."""
    left, last = 0.0, path[0]
    c.solid(ellipse(*last, r, r), colour, depth=r * 0.6, width=1.5)
    for point in path[1:]:
        gap = math.dist(last, point)
        while gap and left + gap >= 1.72 * r:
            t = (1.72 * r - left) / gap
            last = (last[0] + t * (point[0] - last[0]), last[1] + t * (point[1] - last[1]))
            c.solid(ellipse(*last, r, r), colour, depth=r * 0.6, width=1.5)
            left, gap = 0.0, math.dist(last, point)
        left, last = left + gap, point


def _arc(cx, cy, rx, ry, start, stop, n=70):
    return [(cx + rx * math.cos(math.radians(start + (stop - start) * k / n)), cy + ry * math.sin(math.radians(start + (stop - start) * k / n))) for k in range(n + 1)]


def make_gastrula_kinds(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 300, py + 200
        if part == "urchin":
            c.solid(ellipse(cx, cy, 150, 150), "#eaf4fb", depth=0, width=1)
            _beads(c, _arc(cx, cy, 146, 146, 106, 434), 14, BLUE)
            gut = smooth([(cx - 40, cy + 138), (cx - 34, cy + 80), (cx - 40, cy + 10), (cx - 22, cy - 38), (cx, cy - 48), (cx + 22, cy - 38), (cx + 40, cy + 10), (cx + 34, cy + 80), (cx + 40, cy + 138)])
            _beads(c, gut, 12, YELLOW)
            for dx, dy in ((-78, 84), (-92, 40), (80, 82), (94, 36), (-30, -84), (26, -88)):
                c.solid(ellipse(cx + dx, cy + dy, 11, 11), RED, depth=6, width=1.5)
        elif part == "frog":
            c.solid(ellipse(cx, cy, 162, 158), "#fdf6e0", depth=0, width=1)
            rng = Random(3)
            for k in range(46):                            # large yolky cells below
                a, r = rng.uniform(0.02, math.pi - 0.02), 132 * math.sqrt(rng.random())
                c.solid(ellipse(cx + r * math.cos(a), cy + 14 + 0.84 * r * math.sin(a), 21, 19), mix(YELLOW, "#d9a03a", rng.random() * 0.4), depth=9, width=1.6)
            c.solid(smooth([(cx - 104, cy + 6), (cx - 96, cy - 58), (cx - 30, cy - 104), (cx + 56, cy - 96), (cx + 112, cy - 36), (cx + 136, cy + 40), (cx + 118, cy + 46), (cx + 84, cy - 8),
                            (cx + 10, cy - 26), (cx - 60, cy + 2)], True), "#ffffff", depth=0, width=2.6, edge="#a8782a")
            _beads(c, _arc(cx, cy, 122, 118, 196, 372), 11, RED)
            _beads(c, _arc(cx, cy, 154, 150, 62, 382), 13, BLUE)
            for dx, dy in ((134, 78), (116, 104), (150, 98)):   # the plug
                c.solid(ellipse(cx + dx, cy + dy, 21, 19), YELLOW, depth=9, width=1.8)
        elif part == "bird":
            c.solid(smooth([(px + 14, py + 270), (cx - 150, py + 212), (cx, py + 196), (cx + 150, py + 212), (px + 562, py + 270)]) + [(px + 562, py + 376), (px + 14, py + 376)], "#f6c440",
                    depth=24, width=2.6, edge="#a8782a")
            c.text(cx, py + 320, "yolk", 27, "#7a5208")
            for side in (-1, 1):
                _beads(c, smooth([(cx + side * 226, py + 176), (cx + side * 120, py + 118), (cx + side * 40, py + 104), (cx + side * 14, py + 128)]), 14, BLUE)
                _beads(c, smooth([(cx + side * 30, py + 164), (cx + side * 90, py + 152), (cx + side * 160, py + 172)]), 10, RED)
                c.arrow(smooth([(cx + side * 120, py + 78), (cx + side * 50, py + 66), (cx + side * 8, py + 96)]), 6, LEADER, 24)
            _beads(c, smooth([(cx - 210, py + 210), (cx - 100, py + 186), (cx, py + 180), (cx + 100, py + 186), (cx + 210, py + 210)]), 10, YELLOW)
        else:
            c.solid(rounded(px + 10, py + 10, px + 566, py + 381, 16), "#f0b3ae", depth=0, width=1)
            for k in range(9):
                x = px + 112 + 53 * k
                for y in (py + 34, py + 360):
                    c.solid(ellipse(x, y, 16, 10), "#c0483a", depth=5, width=1.6)
            c.solid(ellipse(cx, cy, 178, 142), "#fdf0ec", depth=0, width=2)
            _beads(c, _arc(cx, cy, 172, 136, 0, 356), 13, "#c9a5dc")
            c.solid(ellipse(cx, cy - 44, 88, 52), "#dff0f8", depth=0, width=4, edge=BLUE)
            c.solid(ellipse(cx, cy + 52, 80, 46), "#fdf3cf", depth=0, width=4, edge="#c99a2a")
            _beads(c, [(cx - 80, cy - 8), (cx + 80, cy - 8)], 12, BLUE)
            _beads(c, [(cx - 72, cy + 14), (cx + 72, cy + 14)], 9, YELLOW)
            c.text(cx, cy - 54, "amnion", 22, "#2f5f94")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q99: chromosomes of the fruit fly --------------------------------------

def make_fly_cells(spec) -> Path:
    from otk.sets._support.brood_diagrams import FLY_CELLS
    c = Canvas(1200, 830)
    corners = _panels(c)
    first, second = "#3f7fc4", "#d9704a"

    def strand(points, colour):
        c.line(smooth(points), 21, mix(colour, "#101820", 0.45))
        c.tube(smooth(points), 16, colour, depth=7)
    for part, (px, py) in zip(spec.parts, corners):
        others, sexes = FLY_CELLS[part]
        copies = others // 3
        cx, cy = px + 300, py + 198
        c.solid(ellipse(cx, cy, 236, 176), "#eef6ee", depth=26, shadow=6, width=3, edge="#6f9a7a")
        for j in range(copies):
            colour = (first, second)[j]
            off = (24 * j - 12) if copies == 2 else 0
            strand([(cx - 170 + off, cy - 78), (cx - 118 + off, cy - 40), (cx - 66 + off, cy - 84)], colour)           # 2
            strand([(cx + 52 + off, cy - 84), (cx + 118 + off, cy - 38), (cx + 178 + off, cy - 76)], colour)           # 3
            c.solid(ellipse(cx - 12 + 30 * j, cy + 2, 10, 10), colour, depth=5, width=2.2)                             # 4
        c.text(cx - 118, cy + 4, "2", 25, "#4a5765")
        c.text(cx + 124, cy + 8, "3", 25, "#4a5765")
        c.text(cx + (3 if copies == 2 else -12), cy + 34, "4", 25, "#4a5765")
        for j, name in enumerate(sexes):
            x = cx + (-66 + 132 * j if len(sexes) == 2 else 0)
            colour = (first, second)[j if part != "y_gamete" else 1]
            if name == "X":
                strand([(x - 50, cy + 84), (x, cy + 90), (x + 50, cy + 82)], colour)
            else:
                strand([(x - 34, cy + 70), (x - 20, cy + 92), (x + 14, cy + 92), (x + 34, cy + 82)], colour)
            c.text(x, cy + 124, name, 28, INK)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q100: which clam pays best ---------------------------------------------

def make_clam_energy(spec) -> Path:
    from otk.sets._support.brood_diagrams import CLAMS
    c = Canvas(1200, 860)
    left, base, scale = 120, 560, 4.6
    green, orange = "#4f9a5a", "#e0843a"
    for value in range(0, 101, 20):
        y = base - scale * value
        c.line([(left, y), (1160, y)], 1.8, "#d9dfe6")
        c.text(left - 36, y, str(value), 25)
    c.text(112, 44, "Energy (kJ)", 26)
    for x, colour, words in ((330, green, "energy in the flesh"), (690, orange, "energy spent finding and opening")):
        c.solid(rounded(x - 40, 28, x - 8, 60, 6), colour, depth=7, width=2)
        c.text(x + 8 + 7.0 * len(words), 44, words, 24)
    for k, (name, (food, cost)) in enumerate(CLAMS.items()):
        x = 256 + 256 * k
        for dx, value, colour in ((-42, food, green), (42, cost, orange)):
            c.solid(rounded(x + dx - 34, base - scale * value, x + dx + 34, base, 9), colour, depth=18, shadow=4, width=2.6)
            c.text(x + dx, base - scale * value - 20, str(value), 27)
        size = 26 + 19 * k
        cy = 672
        shell = [(x + size * 1.25 * math.cos(math.radians(a)), cy + 26 - size * 0.95 * math.sin(math.radians(a))) for a in range(0, 181, 6)]
        c.solid(shell + smooth([(x - size * 1.25, cy + 26), (x, cy + 26 + size * 0.36), (x + size * 1.25, cy + 26)]), "#c9a27a", depth=size * 0.4, shadow=4, width=2.8, edge="#6a4a2a")
        for a in range(30, 151, 20):
            t = math.radians(a)
            c.line([(x, cy + 26 + size * 0.1), (x + size * 1.08 * math.cos(t), cy + 26 - size * 0.8 * math.sin(t))], 2.4, "#8a6238", 0.7)
        c.badge(x, 800, str(spec.parts.index(name) + 1), 32)
    c.line([(left, 90), (left, base), (1160, base)], 4, INK)
    return c.save(spec.asset_id)
