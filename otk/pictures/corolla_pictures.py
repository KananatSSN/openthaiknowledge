"""Floral diagrams, a cut trunk, an embryo sac, an ovary and the nerve cords of four animals.

Drawn with the illustration kit from ``otk.sets._support.corolla_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.corolla_diagrams import FLOWERS

from .illustration import INK, Canvas, blob, ellipse, place, rounded, smooth
from .process_pictures import _letters, _panels

NERVE, NERVE_EDGE = "#ffd23a", "#7a5a0a"


def _ray(cx: float, cy: float, r: float, degrees: float) -> tuple[float, float]:
    return cx + r * math.cos(math.radians(degrees)), cy + r * math.sin(math.radians(degrees))


# ---- Q24: floral diagrams --------------------------------------------------------
def _arc(c: Canvas, cx: float, cy: float, r: float, middle: float, half: float, thick: float, colour: str, edge: str) -> None:
    """A crescent: one sepal or petal seen from above."""
    outer = [_ray(cx, cy, r + thick * math.cos(math.pi * k / 24) ** 0.6, middle + half * k / 12) for k in range(-12, 13)]
    inner = [_ray(cx, cy, r - 2, middle + half * k / 12) for k in range(12, -13, -1)]
    c.solid(outer + inner, colour, depth=7, shadow=1, width=2.4, edge=edge)


def make_floral_diagrams(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfaf5")
    for part, (px, py) in zip(spec.parts, corners):
        sepals, petals, stamens, carpels = FLOWERS[part]
        cx, cy = px + 317, py + 198
        for k in range(sepals):
            _arc(c, cx, cy, 142, -90 + 360 * k / sepals, 150 / sepals, 27, "#7fb85a", "#2f5a1f")
        for k in range(petals):
            _arc(c, cx, cy, 103, -90 + 360 * (k + 0.5) / petals, 158 / petals, 29, "#f29ab8", "#8a2f54")
        for k in range(stamens):
            a = -90 + 360 * (k + (0 if stamens == 5 else 0.5)) / stamens
            for s in (-1, 1):
                q = _ray(cx, cy, 77, a + 7.6 * s)
                c.solid(place(ellipse(0, 0, 13, 10.5), *q, a), "#ffd23a", depth=6, width=2.2, edge="#7a5a0a")
        if carpels == 3:
            for k in range(3):
                q = _ray(cx, cy, 22, -90 + 120 * k)
                c.solid(place(ellipse(0, 0, 25, 23), *q, -90 + 120 * k), "#a884c8", depth=11, width=2.6, edge="#4a2f7a")
            for k in range(3):
                for s in (-1, 1):
                    c.solid(ellipse(*_ray(cx, cy, 20, -90 + 120 * k + 20 * s), 5, 5), "#ffffff", depth=2, width=1.6, edge="#4a2f7a")
        elif carpels == 1:
            c.solid(ellipse(cx, cy, 36, 30), "#a884c8", depth=14, width=2.6, edge="#4a2f7a")
            c.line([(cx + 34, cy), (cx + 10, cy)], 4, "#4a2f7a")
            for s in (-1, 1):
                c.solid(ellipse(cx + 5, cy + 9 * s, 7, 7), "#ffffff", depth=2, width=1.8, edge="#4a2f7a")
        else:
            c.solid(ellipse(cx, cy, 5, 5), "#b9b3a4", depth=0, width=1.4)
    for x, colour, edge, words, tx in ((182, "#7fb85a", "#2f5a1f", "sepal", 252), (380, "#f29ab8", "#8a2f54", "petal", 448), (574, "#ffd23a", "#7a5a0a", "stamen", 662), (784, "#a884c8", "#4a2f7a", "carpel", 860)):
        c.solid(ellipse(x, 857, 15, 13), colour, depth=6, width=2.4, edge=edge)
        c.text(tx, 857, words, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q26: a cut trunk --------------------------------------------------------------
def make_trunk_slice(spec) -> Path:
    c = Canvas(1240, 860)
    c.solid(rounded(12, 12, 1228, 848, 30), "#f6f7f1", depth=0, width=2.2, edge="#c3ced9")
    cx, cy = 620, 426
    ring = lambda r, seed=5: blob(cx, cy, r * 1.06, r, 0.012, seed)
    c.solid(ring(372, 3), "#6a4a30", depth=30, shadow=7, width=5, edge="#2f1c0e")
    for k in range(64):                                    # cracks of the cork
        a = 5.625 * k + 2 * math.sin(k * 2.1)
        x0, y0 = _ray(0, 0, 344 + 5 * (k % 3), a)
        x1, y1 = _ray(0, 0, 366, a)
        c.line([(cx + 1.06 * x0, cy + y0), (cx + 1.06 * x1, cy + y1)], 5, "#2f1c0e")
    c.solid(ring(336), "#c98a5a", depth=8, width=3, edge="#6a3f1c")
    for k in range(90):
        c.line([_ray(cx, cy, 314, 4 * k), _ray(cx, cy, 340, 4 * k)], 2.4, "#a5683a")
    c.solid(ring(304), "#5fb04a", depth=0, width=2, edge="#2f6a1f")
    c.solid(ring(290), "#f2ddb0", depth=26, width=2.4, edge="#a5824a")
    for k, r in enumerate((276, 262, 244, 228, 208, 192, 178)):
        c.outline(ring(r), 3.6, "#c9a468")
        c.outline(ring(r + 5), 2, "#e0c48a")
    c.solid(ring(166), "#8a4f2a", depth=26, width=3, edge="#4a240e")
    for r in (148, 128, 112, 92, 72, 54, 36, 20):
        c.outline(ring(r), 3.4, "#6a3818")
    for k in range(30):
        c.line([_ray(cx, cy, 24, 12 * k), _ray(cx, cy, 160, 12 * k)], 1.8, "#7a4420", 0.7)
        c.line([_ray(cx, cy, 170, 12 * k + 4), _ray(cx, cy, 286, 12 * k + 4)], 1.8, "#d9bd84", 0.8)
    c.solid(ellipse(cx, cy, 11, 10), "#4a240e", depth=3, width=1.6)
    places = {"heartwood": ((560, 380), (112, 190)), "sapwood": (_ray(cx, cy, 236, -34), (1120, 140)), "cambium": (_ray(cx, cy, 305, 22), (1130, 480)), "bark": (_ray(cx, cy, 345, 146), (116, 690))}
    places["cambium"] = ((cx + 297 * 1.06 * math.cos(math.radians(22)), cy + 297 * math.sin(math.radians(22))), (1130, 480))
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q28: cells of an embryo sac ----------------------------------------------------
def _nucleus(c: Canvas, x: float, y: float, r: float, colour: str = "#8a5ab0") -> None:
    c.solid(ellipse(x, y, r, r), colour, depth=r * 0.5, width=2.6, edge="#3f1f6a")
    c.solid(ellipse(x + r * 0.2, y - r * 0.15, r * 0.34, r * 0.34), "#e8d3f5", depth=1, width=1.2, edge="#3f1f6a")


def make_embryo_sac_cells(spec) -> Path:
    c = Canvas(1240, 960)
    c.solid(rounded(12, 12, 1228, 948, 30), "#f7f9f1", depth=0, width=2.2, edge="#c3ced9")
    # two coats that leave an opening at the bottom, around the nucellus
    for grow, tone in ((0, "#a9cf7a"), (44, "#c8e2a0")):
        for s in (-1, 1):
            c.solid(smooth([(620 + s * 26, 906 - grow * 0.62), (620 + s * (190 - grow), 856 - grow * 0.4), (620 + s * (330 - grow), 650), (620 + s * (330 - grow), 330), (620 + s * (210 - grow * 0.7), 120 + grow), (620, 72 + grow), (620, 150 + grow), (620 + s * (170 - grow * 0.6), 190 + grow), (620 + s * (270 - grow), 360), (620 + s * (270 - grow), 640), (620 + s * (150 - grow * 0.7), 800 - grow * 0.3), (620 + s * 26, 850 - grow * 0.4)], True), tone, depth=14, shadow=3 if grow == 0 else 0, width=3, edge="#4f7a2a")
    c.solid(ellipse(620, 486, 214, 318), "#eef4d8", depth=20, width=3, edge="#8aa85a")
    c.solid(ellipse(620, 486, 172, 280), "#fdf6e3", depth=28, width=4, edge="#a5843a")
    c.solid(ellipse(620, 470, 78, 60), "#f6e2b4", depth=12, width=2.2, edge="#c9a45a")
    for s in (-1, 1):
        _nucleus(c, 620 + s * 28, 470, 25, "#5a8fd0")
    for x, y in ((556, 276), (620, 246), (684, 276)):
        c.solid(ellipse(x, y, 37, 34), "#f7d3b0", depth=12, width=2.8, edge="#a5642a")
        _nucleus(c, x, y, 15, "#d08a4a")
    for s in (-1, 1):
        c.solid(smooth([(620 + s * 34, 742), (620 + s * 70, 716), (620 + s * 98, 654), (620 + s * 80, 602), (620 + s * 50, 610), (620 + s * 38, 660)], True), "#cfe6f2", depth=13, width=2.8, edge="#3f7a9a")
        _nucleus(c, 620 + s * 68, 668, 15, "#5fa8c8")
    c.solid(smooth([(620, 754), (582, 702), (578, 630), (620, 592), (662, 630), (658, 702)], True), "#f6b8c4", depth=18, width=3.2, edge="#a53a54")
    _nucleus(c, 620, 656, 23, "#d0506a")
    places = {"egg": ((620, 700), (900, 826)), "synergid": ((534, 640), (150, 760)), "central": ((592, 470), (150, 440)), "antipodal": ((694, 262), (1090, 200))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q29: from ovary to fruit ---------------------------------------------------------
def make_ovary_fates(spec) -> Path:
    c = Canvas(1240, 900)
    c.solid(rounded(12, 12, 1228, 888, 30), "#f8f9f2", depth=0, width=2.2, edge="#c3ced9")
    # ovary cut open, one ovule
    outside = smooth([(330, 60), (366, 66), (372, 190), (420, 280), (520, 400), (546, 560), (478, 730), (330, 786), (182, 730), (114, 560), (140, 400), (240, 280), (288, 190), (294, 66)], True)
    c.solid(outside, "#8fc46a", depth=36, shadow=6, width=4, edge="#2f5a1f")
    c.solid(ellipse(330, 548, 158, 186), "#e4f0cc", depth=0, width=3, edge="#5a8a3a")
    c.solid(ellipse(330, 58, 46, 22), "#d8d06a", depth=8, width=3, edge="#7a6a1a")
    c.line(smooth([(330, 734), (330, 700), (330, 676)]), 22, "#4f7a2a")
    for grow, tone in ((0, "#e8b45a"), (24, "#f4d08a")):
        c.solid(ellipse(330, 546, 122 - grow, 146 - grow), tone, depth=14, width=3.4, edge="#8a5a14")
    c.solid(ellipse(330, 546, 70, 94), "#fdf6e3", depth=16, width=3, edge="#a5843a")
    for s in (-1, 1):
        _nucleus(c, 330 + s * 20, 540, 17, "#5a8fd0")
    c.solid(ellipse(330, 474, 25, 27), "#f6b8c4", depth=9, width=2.8, edge="#a53a54")
    _nucleus(c, 330, 472, 11, "#d0506a")
    c.solid([(318, 400), (342, 400), (338, 450), (322, 450)], "#e4f0cc", depth=0, width=2.4, edge="#8a5a14")
    c.arrow([(588, 470), (690, 470)], 14, INK, 40)
    # fruit with its seed
    c.solid(smooth([(950, 178), (1050, 160), (1160, 270), (1186, 460), (1130, 670), (950, 770), (770, 670), (714, 460), (740, 270), (850, 160)], True), "#f0913a", depth=50, shadow=7, width=4, edge="#8a3f0a")
    c.solid(smooth([(950, 214), (1040, 198), (1130, 294), (1152, 462), (1104, 644), (950, 732), (796, 644), (748, 462), (770, 294), (860, 198)], True), "#fbd28a", depth=30, width=3, edge="#c97a1a")
    c.line(smooth([(950, 182), (946, 130), (968, 84)]), 24, "#4a2a10")
    c.tube(smooth([(950, 182), (946, 130), (968, 84)]), 17, "#8a5a2a", depth=6)
    c.solid(ellipse(950, 478, 122, 158), "#9a5a24", depth=22, shadow=3, width=4, edge="#4a240a")
    c.solid(ellipse(950, 478, 100, 136), "#fbf3dc", depth=20, width=3, edge="#c9a45a")
    for s in (-1, 1):
        c.solid(place(ellipse(0, 0, 21, 52), 950 + s * 20, 448, s * 10), "#b8d88a", depth=10, width=2.6, edge="#4f7a2a")
    c.solid(smooth([(938, 486), (962, 486), (958, 556), (950, 578), (942, 556)], True), "#cfe3a0", depth=7, width=2.4, edge="#4f7a2a")
    places = {"wall": ((166, 470), (92, 250)), "integument": ((440, 566), (590, 690)), "egg": ((322, 486), (80, 760)), "central": ((354, 556), (590, 250))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q30: where the nerve cord runs ------------------------------------------------------
def _nerve(c: Canvas, points, wide: float = 9) -> None:
    c.line(points, wide + 5, NERVE_EDGE)
    c.line(points, wide, NERVE)


def _knot(c: Canvas, x: float, y: float, r: float = 11, ry: float | None = None) -> None:
    c.solid(ellipse(x, y, r, ry or r), NERVE, depth=r * 0.4, width=2.4, edge=NERVE_EDGE)


def make_cord_places(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#eaf5fa")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 317, py + 200
        if part == "crab":                                 # seen from the side, cut open
            for k in range(4):
                x = cx - 44 + 50 * k
                pts = smooth([(x, cy + 62), (x + 18, cy + 98), (x + 8, cy + 150)])
                c.line(pts, 21, "#7a1f10")
                c.line(pts, 15, "#e0583a")
            arm = smooth([(cx - 118, cy + 40), (cx - 178, cy + 66), (cx - 196, cy + 6)])
            c.line(arm, 30, "#7a1f10")
            c.line(arm, 23, "#e0583a")
            c.solid(place([(0, 0), *smooth([(0, 0), (-32, -26), (-28, -70), (0, -84)])[1:], (0, -48), (18, -78), *smooth([(18, -78), (36, -46), (24, -12), (0, 0)])[1:-1]], cx - 196, cy + 6, -8), "#e8694a", depth=11, shadow=2, width=2.8, edge="#7a1f10")
            shell = smooth([(cx - 162, cy + 10), (cx - 120, cy - 62), (cx, cy - 98), (cx + 130, cy - 74), (cx + 194, cy + 4), (cx + 160, cy + 62), (cx, cy + 84), (cx - 124, cy + 62)], True)
            c.solid(shell, "#e8694a", depth=24, shadow=5, width=4, edge="#7a1f10")
            c.solid(smooth([(cx - 142, cy + 10), (cx - 106, cy - 46), (cx, cy - 78), (cx + 118, cy - 58), (cx + 172, cy + 4), (cx + 144, cy + 48), (cx, cy + 68), (cx - 110, cy + 48)], True), "#fbdccb", depth=12, width=2, edge="#b9563a")
            c.solid(ellipse(cx + 24, cy - 22, 66, 25), "#d9a07a", depth=10, width=2.2, edge="#8a5a34")
            c.line([(cx - 128, cy - 44), (cx - 146, cy - 82)], 8, "#7a1f10")
            c.solid(ellipse(cx - 148, cy - 88, 12, 12), INK, depth=3, width=1.6)
            _nerve(c, smooth([(cx - 112, cy - 14), (cx - 104, cy + 26), (cx - 60, cy + 46), (cx + 40, cy + 52), (cx + 126, cy + 40)]))
            _knot(c, cx - 112, cy - 14, 12)
            for k in range(5):
                _knot(c, cx - 58 + 42 * k, cy + 46 + (5 if k in (1, 2, 3) else 0), 11)
        elif part == "fish":
            c.solid(smooth([(cx + 148, cy), (cx + 224, cy - 82), (cx + 210, cy), (cx + 224, cy + 82)], True), "#5a8fb8", depth=9, shadow=3, width=3, edge="#1f4a6a")
            c.solid(smooth([(cx - 30, cy - 72), (cx + 14, cy - 124), (cx + 76, cy - 60)], True), "#5a8fb8", depth=7, width=2.8, edge="#1f4a6a")
            c.solid(smooth([(cx - 226, cy + 6), (cx - 150, cy - 62), (cx - 20, cy - 86), (cx + 100, cy - 46), (cx + 172, cy), (cx + 100, cy + 52), (cx - 20, cy + 90), (cx - 150, cy + 66)], True), "#7fb4d8", depth=32, shadow=5, width=4, edge="#1f4a6a")
            c.solid(smooth([(cx - 142, cy + 38), (cx - 20, cy + 14), (cx + 96, cy + 28), (cx + 40, cy + 62), (cx - 60, cy + 74)], True), "#fbe3d4", depth=9, width=2, edge="#6a94b4")
            c.solid(smooth([(cx - 108, cy + 40), (cx - 30, cy + 30), (cx + 56, cy + 36), (cx - 20, cy + 58)], True), "#d9a07a", depth=8, width=2, edge="#8a5a34")
            c.line([(cx - 126, cy - 14), (cx + 156, cy)], 8, "#ffffff")
            for k in range(14):
                c.line([(cx - 116 + 20 * k, cy - 24 + k), (cx - 116 + 20 * k, cy - 4 + k)], 3, "#ffffff")
            _nerve(c, smooth([(cx - 146, cy - 26), (cx - 60, cy - 42), (cx + 60, cy - 28), (cx + 150, cy - 7)]))
            _knot(c, cx - 158, cy - 22, 21, 14)
            c.solid(ellipse(cx - 188, cy - 6, 11, 11), "#ffffff", depth=3, width=2, edge="#1f4a6a")
            c.solid(ellipse(cx - 190, cy - 6, 5, 5), INK, depth=0, width=1)
        elif part == "star":
            pts = []
            for k in range(5):
                a = -90 + 72 * k
                pts += [_ray(cx, cy + 12, 178, a - 7), _ray(cx, cy + 12, 178, a + 7), _ray(cx, cy + 12, 70, a + 36)]
            c.solid(smooth(pts, True), "#f2a04a", depth=36, shadow=5, width=4, edge="#8a4a0e")
            for k in range(5):
                a = -90 + 72 * k
                for r in range(62, 160, 20):
                    for s in (-1, 1):
                        q = _ray(cx, cy + 12, r, a)
                        c.solid(ellipse(q[0] + s * 15 * -math.sin(math.radians(a)), q[1] + s * 15 * math.cos(math.radians(a)), 4.5, 4.5), "#fbd9a8", depth=1, width=1.2, edge="#b9742a")
                _nerve(c, [_ray(cx, cy + 12, 32, a), _ray(cx, cy + 12, 158, a)], 7)
            for wide, tone in ((14, NERVE_EDGE), (8, NERVE)):
                c.outline(ellipse(cx, cy + 12, 32, 32), wide, tone)
        else:                                              # sea squirt, rooted, with two openings
            c.solid(rounded(px + 74, cy + 142, px + 562, cy + 176, 16), "#a58a6a", depth=0, width=2, edge="#6a5034")
            body = smooth([(cx - 70, cy + 150), (cx - 116, cy + 40), (cx - 84, cy - 66), (cx - 74, cy - 132), (cx - 22, cy - 138), (cx - 8, cy - 78), (cx + 44, cy - 74), (cx + 92, cy - 110), (cx + 126, cy - 76), (cx + 104, cy - 14), (cx + 112, cy + 60), (cx + 66, cy + 150)], True)
            c.solid(body, "#c8a8e0", depth=34, shadow=5, width=4, edge="#5a3a7a")
            c.solid(smooth([(cx - 84, cy + 18), (cx - 58, cy - 62), (cx - 16, cy - 58), (cx + 14, cy + 20), (cx - 6, cy + 100), (cx - 62, cy + 98)], True), "#f3e8fa", depth=9, width=2.4, edge="#8a6aa8")
            for j in range(5):
                for i in range(3):
                    c.line([(cx - 62 + 23 * i, cy - 32 + 26 * j), (cx - 50 + 23 * i, cy - 32 + 26 * j)], 5, "#8a6aa8")
            c.solid(smooth([(cx + 18, cy + 118), (cx + 56, cy + 102), (cx + 66, cy + 30), (cx + 84, cy - 32), (cx + 100, cy - 24), (cx + 88, cy + 44), (cx + 76, cy + 122), (cx + 34, cy + 134)], True), "#d9a07a", depth=8, width=2.2, edge="#8a5a34")
            c.arrow([(cx - 52, cy - 172), (cx - 50, cy - 118)], 6, "#2f7fb8", 20)
            c.arrow([(cx + 104, cy - 92), (cx + 140, cy - 130)], 6, "#2f7fb8", 20)
            _knot(c, cx + 24, cy - 44, 15, 12)
    c.line([(470, 857), (524, 857)], 14, NERVE_EDGE)
    c.line([(473, 857), (521, 857)], 9, NERVE)
    c.text(662, 857, "nervous system", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
