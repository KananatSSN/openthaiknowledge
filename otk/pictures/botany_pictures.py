"""Stages of the embryo sac, flowers that become fruits, pollen, meristems and a side root.

Drawn with the illustration kit from ``otk.sets._support.botany_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import LEADER, Canvas, ellipse, place, rounded, smooth
from .plant_pictures import _soil
from .process_pictures import _letters, _panels

LEAF, STALK = "#5f9e48", "#79a653"
NUCLEUS = "#6b479e"


def _nucleus(c: Canvas, x: float, y: float, r: float = 11) -> None:
    c.solid(ellipse(x, y, r, r), NUCLEUS, depth=r * 0.8, width=1.6)


def _blade(c: Canvas, x: float, y: float, long: float, angle: float, wide: float = 0.3) -> None:
    c.solid(place(smooth([(0, 0), (long * 0.35, -long * wide), (long, 0), (long * 0.35, long * wide)], True), x, y, angle), LEAF, depth=14,
            width=1.8)
    c.line(place([(long * 0.05, 0), (long * 0.9, 0)], x, y, angle), 2.2, "#3f7a30", 0.7)


# ---- Q41: how an embryo sac forms -------------------------------------------

def make_sac_stages(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        x, y = px + 316, py + 196
        c.solid(smooth([(x - 214, y), (x - 170, y - 118), (x - 20, y - 164), (x + 150, y - 126), (x + 214, y), (x + 150, y + 126), (x - 20, y + 164),
                        (x - 170, y + 118)], True), "#a9cf82", depth=34, shadow=5, width=2.6)
        c.solid(ellipse(x + 10, y, 172, 120), "#eaf4d3", depth=22, width=2)
        if part == "one_megaspore":
            c.solid(ellipse(x + 52, y, 84, 58), "#fdfefe", depth=20, width=2.4, edge="#5c93ad")
            _nucleus(c, x + 52, y, 16)
            for k in range(3):                             # the three sister megaspores that die
                c.solid(ellipse(x - 62 - 31 * k, y, 14, 25 - 3 * k), "#c9bba4", depth=8, width=1.8, edge="#8d7a5c")
        else:
            c.solid(ellipse(x + 8, y, 142, 88), "#eef8fc", depth=26, width=2.6, edge="#5c93ad")
            c.solid(ellipse(x + 8, y, 54, 44), "#cfe8f2", depth=16, width=0.1, alpha=0.8)
            left = [(-102, -26), (-84, 0), (-102, 26), (-70, 0)]
            right = [(118, -26), (102, 0), (118, 26), (88, 0)]
            if part == "four_nuclei":
                spots = [(-102, -15), (-88, 16), (118, -15), (104, 16)]
            elif part == "eight_nuclei":
                spots = [(-100, -34), (-112, 2), (-94, 34), (-74, 2), (116, -34), (128, 2), (110, 34), (90, 2)]
            else:
                spots = []
                for k, ((ax, ay), colour) in enumerate(zip(((-86, -40), (-78, 0), (-86, 40)), ("#f3d49a", "#ee9a94", "#f3d49a"))):
                    c.solid(ellipse(x + ax, y + ay, 36 if k == 1 else 28, 18), colour, depth=12, width=2)
                    _nucleus(c, x + ax + 9, y + ay, 9.5)
                for ay in (-42, 0, 42):
                    c.solid(ellipse(x + (122 if ay == 0 else 104), y + ay, 23, 19), "#a8cdb8", depth=11, width=2)
                    _nucleus(c, x + (122 if ay == 0 else 104), y + ay, 9)
                _nucleus(c, x + 4, y - 11)
                _nucleus(c, x + 19, y + 9)
            del left, right
            for ax, ay in spots:
                _nucleus(c, x + ax, y + ay)
        c.shape(ellipse(x - 196, y, 24, 9), "#eaf4d3", depth=4)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q42: from flowers to fruits --------------------------------------------

def _cut_flower(c: Canvas, x: float, y: float, pistils: int, size: float = 1.0) -> None:
    """A flower cut lengthwise: petals behind, stamens, and one or many pistils."""
    def at(points):
        return place(points, x, y, 0, size)
    c.line(at([(0, 22), (0, 104)]), 11 * size, STALK)
    for side in (-1, 1):
        for turn, long in ((24, 104), (56, 98)):
            c.solid(place(smooth([(0, 0), (-25, -long * 0.55), (0, -long), (25, -long * 0.55)], True), x, y + 14 * size, side * turn, size), "#f3a9bd",
                    depth=14 * size, width=1.8, edge="#b3637c")
    c.solid(at(smooth([(-38, 6), (0, -10), (38, 6), (22, 30), (0, 36), (-22, 30)], True)), "#9cc77a", depth=10, width=2)
    for side in (-1, 1):
        c.line(at(smooth([(side * 26, 4), (side * 36, -28), (side * 40, -52)])), 3.4 * size, "#d9c46a")
        c.solid(at(ellipse(side * 41, -58, 7, 10)), "#e9b23a", depth=5, width=1.4)
    if pistils == 1:
        c.solid(at(smooth([(-5, -72), (-6, -34), (-19, -12), (-15, 12), (15, 12), (19, -12), (6, -34), (5, -72)], True)), "#6fa84e", depth=10, width=2)
        c.solid(at(ellipse(0, -74, 11, 6)), "#d3b23a", depth=5, width=1.6)
        c.solid(at(ellipse(0, -2, 6, 7)), "#fdfbe8", depth=4, width=1.4)
    else:
        c.solid(at(ellipse(0, 0, 27, 20)), "#cfe2ae", depth=10, width=1.8)
        for k in range(9):
            a = math.radians(-168 + 19.5 * k)
            foot = (24 * math.cos(a), -2 + 19 * math.sin(a))
            tip = (42 * math.cos(a) * 0.8, -2 + 46 * math.sin(a))
            c.line(at([foot, tip]), 4 * size, "#6fa84e")
            c.solid(at(ellipse(*foot, 6, 6)), "#6fa84e", depth=4, width=1.3)
            c.solid(at(ellipse(*tip, 4, 3.4)), "#d3b23a", depth=2, width=1.1)


def _spike(c: Canvas, x: float, y: float) -> None:
    """An inflorescence of many small flowers."""
    c.tube([(x, y - 88), (x, y + 118)], 11, STALK, depth=6)
    for row in range(6):
        for side in (-1, 1) if row else (0,):
            fx, fy = x + side * (22 + 5 * min(row, 4)), y - 96 + 34 * row
            if side:
                c.line([(x, fy + 12), (fx, fy)], 5, STALK)
            for k in range(5):
                c.solid(place(ellipse(0, -11, 6.5, 10), fx, fy, 72 * k), "#f3a9bd", depth=5, width=1.3, edge="#b3637c")
            c.solid(ellipse(fx, fy, 5.5, 5.5), "#6fa84e", depth=4, width=1.2)


def make_fruit_origins(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        x, y = px + 178, py + 206
        fx, fy = px + 446, py + 206
        if part in ("simple", "aggregate"):
            _cut_flower(c, x, y + 10, 1 if part == "simple" else 9, 1.25)
        else:
            _spike(c, x, y - 4)
        c.arrow([(px + 284, y), (px + 328, y)], 9, LEADER, 32)
        if part == "simple":                               # a plum
            c.line(smooth([(fx, fy - 84), (fx + 6, fy - 112), (fx + 24, fy - 138)]), 8, "#8a6a3a")
            c.solid(smooth([(fx, fy - 82), (fx + 66, fy - 88), (fx + 92, fy - 6), (fx + 58, fy + 84), (fx, fy + 104), (fx - 58, fy + 84),
                            (fx - 92, fy - 6), (fx - 66, fy - 88)], True), "#8c4fa3", depth=52, shadow=6)
            c.line(smooth([(fx, fy - 80), (fx - 14, fy), (fx, fy + 100)]), 3, "#5f2f74", 0.6)
        elif part == "aggregate":                          # a raspberry
            for row, count in enumerate((4, 5, 6, 5, 4, 3, 2)):
                for k in range(count):
                    c.solid(ellipse(fx + 33 * (k - (count - 1) / 2), fy - 74 + 29 * row, 19, 18), "#d23a55", depth=16, shadow=1, width=1.8)
            for a in (-70, -35, 0, 35, 70):
                c.solid(place([(-9, 0), (0, -46), (9, 0)], fx, fy - 84, a), LEAF, depth=6, width=1.5)
            c.line([(fx, fy - 90), (fx, fy - 140)], 8, STALK)
        elif part == "multiple":                           # a pineapple
            for a in (-52, -30, -10, 10, 30, 52):
                _blade(c, fx, fy - 74, 96 - abs(a) * 0.5, a - 90, 0.13)
            c.solid(smooth([(fx, fy - 82), (fx + 62, fy - 56), (fx + 74, fy + 30), (fx + 44, fy + 118), (fx, fy + 132), (fx - 44, fy + 118),
                            (fx - 74, fy + 30), (fx - 62, fy - 56)], True), "#d9902f", depth=40, shadow=6)
            for row in range(7):
                wide = (50, 62, 68, 68, 62, 52, 34)[row]
                count = 4 if row % 2 else 3
                for k in range(count):
                    ex, ey = fx + 2 * wide * ((k + 0.5) / count - 0.5), fy - 58 + 28.5 * row
                    c.solid(place([(-wide / count * 0.95, 0), (0, -15), (wide / count * 0.95, 0), (0, 15)], ex, ey), "#eeb04a", depth=9, width=1.6)
                    c.line([(ex, ey), (ex, ey - 9)], 2.6, "#7a4a14")
        else:                                              # a bunch of grapes: one fruit from each flower, not joined
            c.tube(smooth([(fx, fy - 138), (fx + 4, fy - 60), (fx, fy + 70)]), 8, "#8a7a3a", depth=4)
            for row, count in enumerate((3, 4, 3, 2, 1)):
                for k in range(count):
                    gx, gy = fx + 45 * (k - (count - 1) / 2), fy - 78 + 43 * row
                    c.line([(gx, gy - 14), (fx, gy - 26)], 4, "#8a7a3a")
                    c.solid(ellipse(gx, gy, 20, 21), "#7a4aa0", depth=18, shadow=3, width=1.8)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q43: from mother cell to sperm -----------------------------------------

def make_pollen_steps(spec) -> Path:
    c = Canvas(1200, 680)
    grain, wall = "#f4cf74", "#a8741e"
    c.solid(ellipse(132, 170, 78, 78), "#cfe6ae", depth=26, shadow=5, width=3)
    _nucleus(c, 132, 170, 31)
    c.text(132, 278, "2n", 30)
    for dx, dy in ((-36, -34), (36, -34), (-36, 36), (36, 36)):
        c.solid(ellipse(488 + dx, 170 + dy, 38, 38), "#e3e8ae", depth=16, shadow=2, width=2.4)
        _nucleus(c, 488 + dx, 170 + dy, 14)
    c.text(488, 278, "n", 30)
    # A pollen grain of two cells: the small one floats in the tube cell.
    def pollen(x, y, r):
        for k in range(18):
            a = 20 * k
            c.solid(place([(-7, 0), (0, -13), (7, 0)], x + (r - 2) * math.sin(math.radians(a)), y - (r - 2) * math.cos(math.radians(a)), a), wall,
                    depth=0, width=1)
        c.solid(ellipse(x, y, r, r), grain, depth=26, shadow=4, width=5, edge=wall)
    pollen(884, 170, 84)
    _nucleus(c, 912, 146, 21)
    c.solid(ellipse(858, 194, 38, 24, -24), "#e88f5a", depth=12, width=2.2)
    _nucleus(c, 858, 194, 13)
    c.text(884, 292, "n + n", 30)
    # On the stigma the tube grows, and the small cell makes two sperm.
    def tube(points):
        c.tube(smooth(points), 58, wall, depth=8, shadow=3)
        c.tube(smooth(points), 48, "#f8e2a6", depth=22)
    tube([(1010, 560), (900, 580), (800, 556), (712, 572)])
    pollen(1036, 556, 70)
    _nucleus(c, 760, 564, 15)
    c.solid(ellipse(890, 578, 32, 17, 4), "#e88f5a", depth=10, width=2)
    _nucleus(c, 890, 578, 10.5)
    tube([(468, 560), (350, 580), (240, 556), (110, 572)])
    pollen(494, 556, 70)
    _nucleus(c, 146, 566, 15)
    for x, y in ((232, 556), (306, 568)):
        c.solid(ellipse(x, y, 30, 16, 5), "#e88f5a", depth=10, width=2)
        _nucleus(c, x, y, 10)
    arrows = {"meiosis": ([(232, 170), (392, 170)], (312, 118)), "first_mitosis": ([(590, 170), (776, 170)], (684, 118)),
              "tube_growth": ([(1010, 220), (1076, 300), (1060, 448)], (1122, 330)), "second_mitosis": ([(672, 566), (588, 562)], (630, 504))}
    for i, part in enumerate(spec.parts):
        path, at = arrows[part]
        c.arrow(smooth(path) if len(path) > 2 else path, 10, LEADER, 36)
        c.badge(*at, str(i + 1), 31)
    return c.save(spec.asset_id)


# ---- Q44: where a grass and a tree grow -------------------------------------

def make_meristem_places(spec) -> Path:
    c = Canvas(1200, 900)
    _soil(c, 14, 640, 1186, 886, 44)
    # A grass: jointed stem, long leaves, thin roots.
    gx = 300
    for k, (dx, low) in enumerate(((-120, 800), (-70, 850), (-20, 868), (36, 856), (88, 838), (132, 790))):
        c.tube(smooth([(gx, 640), (gx + dx * 0.4, 700), (gx + dx, low)]), 7, "#f0dfb4", depth=4)
    for top, low in ((470, 648), (300, 470), (150, 300)):
        c.solid(smooth([(gx - 17, low), (gx - 14, (top + low) / 2), (gx - 13, top), (gx + 13, top), (gx + 14, (top + low) / 2), (gx + 17, low)]) + [(gx - 17, low)],
                "#a4cd72", depth=13, width=2)
    for y in (470, 300):
        c.solid(rounded(gx - 21, y - 9, gx + 21, y + 13, 9), "#5f8f3a", depth=8, width=2)
        c.shape(rounded(gx - 17, y - 24, gx + 17, y - 9, 6), "#e98a4a", depth=5)
    for y, side, long in ((462, 1, 230), (292, -1, 220), (152, 1, 190), (150, -1, 160)):
        path = [(gx + side * 10, y), (gx + side * long * 0.35, y - 92), (gx + side * long * 0.75, y - 74), (gx + side * long, y + 24),
                (gx + side * long * 0.72, y - 52), (gx + side * long * 0.36, y - 64)]
        c.solid(smooth(path, True), "#74b04e", depth=11, width=1.8)
    # A young tree with a window cut into its trunk.
    tx = 820
    for side, low, far in ((-1, 780, 150), (1, 772, 160), (-1, 846, 76), (1, 850, 84)):
        c.tube(smooth([(tx, 640), (tx + side * far * 0.5, 700), (tx + side * far, low)]), 18 if far > 100 else 12, "#b98a5a", depth=9)
    c.tube([(tx, 630), (tx, 858)], 24, "#b98a5a", depth=12)
    c.solid(ellipse(tx, 862, 15, 18), "#e98a4a", depth=8, width=1.8)
    for ends in (((tx, 330), (tx - 110, 240), (tx - 170, 160)), ((tx, 290), (tx + 110, 210), (tx + 176, 140)), ((tx, 250), (tx + 10, 130), (tx, 78))):
        c.tube(smooth(list(ends)), 24, "#94683f", depth=12)
    c.solid(smooth([(tx - 38, 648), (tx - 30, 470), (tx - 24, 260), (tx + 24, 260), (tx + 30, 470), (tx + 38, 648)]) + [(tx - 38, 648)], "#94683f", depth=26,
            width=2.4)
    for x, y, turn in ((tx - 170, 160, -120), (tx - 130, 214, 170), (tx - 96, 246, -100), (tx + 176, 140, -60), (tx + 128, 198, 10), (tx + 84, 226, -84),
                       (tx - 4, 128, 196), (tx + 4, 118, -14), (tx - 168, 162, 190), (tx + 172, 142, -4), (tx, 170, 160), (tx + 6, 180, 20)):
        _blade(c, x, y, 92, turn, 0.3)
    for turn in (-128, -52):
        _blade(c, tx, 84, 58, turn, 0.26)
    c.solid(ellipse(tx, 74, 10, 13), "#e98a4a", depth=6, width=1.6)
    c.line([(tx + 34, 470), (1000, 372)], 2.6, "#7d8a99")
    c.line([(tx + 34, 530), (1000, 588)], 2.6, "#7d8a99")
    c.solid(ellipse(1046, 480, 118, 118), "#8a5f38", depth=16, shadow=5, width=3)
    c.solid(ellipse(1046, 480, 101, 101), "#e9c79a", depth=8, width=1.6)
    c.solid(ellipse(1046, 480, 84, 84), "#e98a4a", depth=0, width=1.8)
    c.solid(ellipse(1046, 480, 76, 76), "#f3dcae", depth=8, width=1.6)
    for r in (54, 32, 12):
        c.outline(ellipse(1046, 480, r, r), 2.4, "#c79a5c", 0.9)
    tips = {"shoot_tip": ((820, 70), (930, 44)), "intercalary": ((314, 454), (470, 560)), "vascular_cambium": ((1046, 560), (1130, 666)),
            "root_tip": ((822, 866), (960, 836))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    c.text(110, 600, "Grass", 30)
    c.text(660, 600, "Tree", 30)
    return c.save(spec.asset_id)


# ---- Q45: where a side root begins ------------------------------------------

def make_side_root(spec) -> Path:
    c = Canvas(1200, 800)
    x, y = 470, 400

    def ring(r0, r1, count, colour, edge, seed, skip=None):
        for k in range(count):
            a0, a1 = 2 * math.pi * k / count, 2 * math.pi * (k + 1) / count
            middle = math.degrees((a0 + a1) / 2)
            if skip and (middle < skip or middle > 360 - skip):
                continue
            corners = [(x + r * math.cos(a), y + r * math.sin(a)) for r, a in
                       ((r0, a0), (r0, a1), ((r0 + r1) / 2, a1 + 0.01), (r1, a1), (r1, a0), ((r0 + r1) / 2, a0 + 0.01))]
            c.solid(corners, colour, depth=9, width=1.8, edge=edge)
    c.solid(ellipse(x, y, 352, 352), "#e2cd95", depth=0, shadow=6, width=2)
    for k in range(40):                                    # root hairs
        a = 2 * math.pi * (k + 0.5) / 40
        if 26 < math.degrees(a) < 334:
            c.line([(x + 350 * math.cos(a), y + 350 * math.sin(a)), (x + (374 + 5 * (k % 3)) * math.cos(a), y + (374 + 5 * (k % 3)) * math.sin(a))], 5, "#e2cd95")
    ring(320, 352, 60, "#f4e3ae", "#a98e4c", 1)
    for r0, r1, count in ((278, 319, 44), (234, 277, 38), (190, 233, 32)):
        ring(r0, r1, count, "#fbf5de", "#c4ad6e", 2)
    ring(160, 189, 34, "#f0b35c", "#94601c", 3)
    ring(134, 159, 32, "#a5cf8d", "#4d7a38", 4)
    c.solid(ellipse(x, y, 134, 134), "#fbf6e6", depth=6, width=2, edge="#4d7a38")
    for arm in range(4):
        a = math.pi / 2 * arm + math.pi / 4
        for r, size in ((40, 27), (80, 20), (111, 13)):
            c.solid(ellipse(x + r * math.cos(a), y + r * math.sin(a), size, size), "#f3b6ab", depth=11, width=4, edge="#b3473a")
        b = a + math.pi / 4
        for r, turn in ((86, -0.2), (86, 0.2), (110, 0), (108, 0.28), (108, -0.28)):
            c.solid(ellipse(x + r * math.cos(b + turn), y + r * math.sin(b + turn), 11, 11), "#b5cff0", depth=6, width=2.4, edge="#3f6fae")
    c.solid(ellipse(x, y, 20, 20), "#f3b6ab", depth=9, width=4, edge="#b3473a")
    # The side root pushes out through every layer outside the one it began in.
    out = smooth([(x + 142, y - 62), (x + 230, y - 64), (x + 330, y - 60), (x + 430, y - 48), (x + 478, y), (x + 430, y + 48), (x + 330, y + 60),
                  (x + 230, y + 64), (x + 142, y + 62), (x + 156, y)], True)
    c.solid(out, "#a5cf8d", depth=34, shadow=5, width=3, edge="#4d7a38")
    for row in range(-3, 4):
        for k in range(16):
            px, py = x + 172 + 18.5 * k + (9 if row % 2 else 0), y + 15.5 * row
            if abs(py - y) < 52 - max(0, px - x - 330) * 0.30:
                c.outline(rounded(px - 8, py - 6.5, px + 8, py + 6.5, 4), 1.5, "#5f8f48")
    tips = {"epidermis": ((x - 238, y - 238), (112, 70)), "cortex": ((x - 214, y + 140), (60, 660)), "endodermis": ((x + 60, y + 164), (720, 740)),
            "pericycle": ((x + 62, y - 132), (742, 72))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    c.arrow([(976, 400), (1066, 400)], 9, LEADER, 34)
    return c.save(spec.asset_id)
