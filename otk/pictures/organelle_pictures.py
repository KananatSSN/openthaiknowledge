"""Cell plans, organelles of working cells, chromosomes lined up, plant cells and ploidy.

Drawn with the illustration kit from ``otk.sets._support.organelle_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

RED, BLUE = "#d9543f", "#3f7fc4"


def _mito(c: Canvas, x: float, y: float, angle: float = 0, size: float = 1.0) -> None:
    c.solid(place(ellipse(0, 0, 27, 14), x, y, angle, size), "#e8875a", depth=9 * size, shadow=2, width=2, edge="#8a3a1a")
    fold = [(-17, -5), (-11, 6), (-5, -7), (1, 7), (7, -7), (12, 6), (17, -3)]
    c.line(smooth(place(fold, x, y, angle, size)), 2.6, "#8a3a1a")


def _nucleus(c: Canvas, x: float, y: float, r: float) -> None:
    c.solid(ellipse(x, y, r, r), "#b9a5dc", depth=r * 0.5, shadow=4, width=3.4, edge="#5f4a94")
    c.solid(ellipse(x + r * 0.25, y - r * 0.12, r * 0.3, r * 0.3), "#6f56a8", depth=r * 0.2, width=1.6)


def _golgi(c: Canvas, x: float, y: float, angle: float = 0, size: float = 1.0) -> None:
    for k in range(4):
        w = 40 - 5 * abs(k - 1)
        line = smooth(place([(-w, 13 * k - 26), (0, 13 * k - 15), (w, 13 * k - 26)], x, y, angle, size))
        c.line(line, 9.6 * size, "#8a5a14")
        c.tube(line, 7 * size, "#f0b63c", depth=3)


# ---- Q15: plans of cells ----------------------------------------------------
def make_cell_plans(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 200
        if part == "bacterium":
            c.line(smooth([(cx + 196, cy + 8), (cx + 216, cy - 16), (cx + 234, cy + 18), (cx + 250, cy - 14), (cx + 262, cy + 10)]), 6, "#5a7a4a")
            c.solid(rounded(cx - 196, cy - 94, cx + 200, cy + 94, 92), "#7fae6e", depth=16, shadow=6, width=3.4, edge="#3f6334")
            c.solid(rounded(cx - 180, cy - 78, cx + 184, cy + 78, 77), "#e6f2da", depth=12, width=3, edge="#c9883a")
            loop = [(cx - 6 + (96 + 17 * math.sin(6 * t)) * math.cos(t), cy + (38 + 10 * math.cos(5 * t)) * math.sin(t)) for t in (math.tau * k / 90 for k in range(91))]
            c.line(loop, 7.5, "#5f4a94")
            for k in range(34):
                a, r = 2.4 * k, 0.92 + 0.05 * (k % 2)
                c.solid(ellipse(cx + 158 * r * math.cos(a) * (0.86 + 0.14 * (k % 3) / 2), cy + 62 * r * math.sin(a), 5, 5), "#8a5a3a", depth=3, width=1)
            continue
        if part == "plant":
            c.solid(rounded(cx - 212, cy - 166, cx + 212, cy + 166, 26), "#9cc27a", depth=16, shadow=6, width=3.4, edge="#4a6e34")
            c.solid(rounded(cx - 194, cy - 148, cx + 194, cy + 148, 20), "#eef6dc", depth=8, width=3, edge="#c9883a")
            c.solid(smooth([(cx - 60, cy - 98), (cx + 60, cy - 108), (cx + 152, cy - 60), (cx + 150, cy + 60), (cx + 66, cy + 102), (cx - 40, cy + 92), (cx - 84, cy)], True), "#cfe6f5",
                    depth=26, width=2.8, edge="#6f9ab8")
            _nucleus(c, cx - 132, cy + 20, 40)
            for x, y, a in ((-140, -98, 12), (-30, -128, 0), (92, -128, 4), (172, -8, 90), (120, 126, -4), (-20, 122, 6), (-140, 112, -14)):
                c.solid(place(ellipse(0, 0, 31, 16), cx + x, cy + y, a), "#5aa54a", depth=11, shadow=2, width=2.2, edge="#2f6a26")
                for d in (-13, 0, 13):
                    c.line(place([(d, -8), (d, 8)], cx + x, cy + y, a), 5, "#2f7a2a")
            for x, y, a in ((-166, -46, 70), (40, 126, 0), (164, 78, 60)):
                _mito(c, cx + x, cy + y, a, 0.66)
            continue
        if part == "yeast":
            for bx, by, r in ((cx + 116, cy - 74, 62), (cx - 24, cy + 14, 132)):
                c.solid(ellipse(bx, by, r, r), "#d9b46a", depth=14, shadow=6, width=3.4, edge="#8a6420")
            for bx, by, r in ((cx + 116, cy - 74, 50), (cx - 24, cy + 14, 119)):
                c.solid(ellipse(bx, by, r, r), "#fbf1d6", depth=9, width=3, edge="#c9883a")
            c.solid(ellipse(cx + 26, cy + 52, 48, 44), "#cfe6f5", depth=22, width=2.6, edge="#6f9ab8")
            _nucleus(c, cx - 50, cy - 24, 38)
            for x, y, a in ((-98, 46, 60), (-36, 92, 10), (44, -48, -30), (118, -76, 20), (-106, -46, 110)):
                _mito(c, cx + x, cy + y, a, 0.68)
        else:
            c.solid(smooth([(cx - 190, cy - 10), (cx - 150, cy - 126), (cx - 10, cy - 158), (cx + 140, cy - 128), (cx + 198, cy + 6), (cx + 136, cy + 138), (cx - 20, cy + 158), (cx - 150, cy + 120)], True),
                    "#fbe3d2", depth=26, shadow=6, width=5, edge="#c9883a")
            _nucleus(c, cx - 14, cy - 6, 62)
            for x, y, a in ((-126, -52, 50), (-104, 84, -30), (112, -78, 30), (132, 48, 80), (30, 112, 8), (4, -112, -6)):
                _mito(c, cx + x, cy + y, a, 0.9)
            _golgi(c, cx + 92, cy + 98, 30, 0.72)
            for a in (0, 90):                              # the pair of centrioles
                c.solid(place(rounded(-17, -7, 17, 7, 3), cx - 72 + (10 if a else -10), cy + 118 - (14 if a else -8), a), "#4f9a8a", depth=5, width=2)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q16: organelles of working cells ---------------------------------------
def make_organelle_mix(spec) -> Path:
    from otk.sets._support.organelle_diagrams import ORGANELLE_MIXES
    c = Canvas(1200, 912)
    corners = _panels(c)
    mitos = [(-150, -112, 30), (-60, -132, 0), (40, -134, 10), (140, -112, -30), (178, -30, 80), (176, 54, 100), (130, 122, 30), (40, 136, 0), (-50, 134, 0), (-140, 112, -30),
             (-186, 40, 90), (-186, -40, 90), (86, -70, 40), (92, 66, -40), (-130, 58, 40)]
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 198
        rough, golgi, smooth_er, mito, lysosome = ORGANELLE_MIXES[part]
        c.solid(smooth([(cx - 226, cy), (cx - 196, cy - 140), (cx, cy - 170), (cx + 200, cy - 142), (cx + 232, cy), (cx + 200, cy + 140), (cx, cy + 170), (cx - 196, cy + 140)], True), "#fbeedd",
                depth=22, shadow=6, width=5, edge="#c9883a")
        nx = cx - 96 if rough > 2 or smooth_er > 2 else cx - 4
        _nucleus(c, nx, cy, 52)
        for k in range(rough):                             # sheets studded with ribosomes
            r = 72 + 17 * k
            if rough == 1:
                r = 74
            line = [(nx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(-58, 59, 6)]
            c.line(line, 10, "#5a6fa8")
            c.line(line, 5, "#b9c7ec")
            for x, y in line:
                c.solid(ellipse(x + 5.5, y, 3.2, 3.2), "#7a3a2a", depth=2, width=0.8)
        for k in range(smooth_er):                         # a net of smooth tubes
            y0 = cy - 104 + 40 * k if smooth_er > 1 else cy + 86
            line = smooth([(cx - 8 + 32 * j + (6 if smooth_er > 1 else -90), y0 + (13 if (j + k) % 2 else -13)) for j in range(6)])
            c.line(line, 13, "#3f7a6a")
            c.tube(line, 9, "#8fd0bc", depth=4)
        spots = {"enzyme_maker": [(-170, -84, 60), (-168, 84, -60), (-60, 134, 0), (-60, -134, 0)],
                 "steroid_maker": [(-186, -60, 70), (-186, 60, -70), (-96, 116, 0), (-96, -116, 0), (-20, -142, 0)],
                 "engulfer": [(-170, 50, 70), (150, -96, 40), (30, 134, 0), (-60, -128, 0)]}.get(part, mitos)[:mito]
        for x, y, a in spots:
            _mito(c, cx + x, cy + y, a, 0.86)
        for k in range(golgi):
            _golgi(c, *{"enzyme_maker": ((cx + 118, cy - 58), (cx + 118, cy + 64)), "steroid_maker": ((cx + 196, cy - 4),) * 2, "engulfer": ((cx - 96, cy + 98),) * 2}[part][k], 90 if part != "engulfer" else 20, 0.8)
        for k in range(lysosome):
            x, y = (((82, -78), (112, -34), (104, -4), (142, 18), (84, 58), (150, 60), (112, 98), (-104, -72), (-136, -20), (-100, 34), (24, -104), (180, -30), (66, 104))[k]
                    if lysosome > 1 else (56, 138))
            c.solid(ellipse(cx + x, cy + y, 17, 17), "#b0508a", depth=10, shadow=2, width=2, edge="#6a2450")
        if part == "enzyme_maker":
            for k in range(9):                             # granules by the free side of the cell
                c.solid(ellipse(cx + 182 + 19 * (k % 2), cy - 76 + 19 * k, 9.5, 9.5), "#4f9a5a", depth=6, width=1.8)
        if part == "steroid_maker":
            for x, y in ((104, 138), (146, 126), (4, 146)):
                c.solid(ellipse(cx + x, cy + y - 6, 14, 14), "#f7dc6a", depth=8, width=1.8, edge="#a8861a")
    key = (("rough ER", 40), ("smooth ER", 262), ("Golgi", 500), ("mitochondrion", 684), ("lysosome", 984))
    for words, x in key:
        y = 868
        if words == "rough ER":
            c.line([(x, y), (x + 46, y)], 10, "#5a6fa8")
            c.line([(x, y), (x + 46, y)], 5, "#b9c7ec")
            for k in range(5):
                c.solid(ellipse(x + 3 + 10 * k, y - 7, 3.4, 3.4), "#7a3a2a", depth=2, width=0.8)
        elif words == "smooth ER":
            line = smooth([(x + 12 * k, y + (7 if k % 2 else -7)) for k in range(5)])
            c.line(line, 13, "#3f7a6a")
            c.tube(line, 9, "#8fd0bc", depth=4)
        elif words == "Golgi":
            _golgi(c, x + 24, y + 4, 0, 0.62)
        elif words == "mitochondrion":
            _mito(c, x + 24, y)
        else:
            c.solid(ellipse(x + 22, y, 16, 16), "#b0508a", depth=10, width=2, edge="#6a2450")
        c.text(x + {"rough ER": 124, "smooth ER": 134, "Golgi": 100, "mitochondrion": 164, "lysosome": 118}[words], y, words, 24)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- chromosomes for Q17 and Q19 --------------------------------------------
def _double(c: Canvas, x: float, y: float, long: float, colour: str, angle: float = 0, swap: str | None = None, wide: float = 11) -> None:
    """Two sister chromatids held at the centromere; ``swap`` recolours one tip."""
    for side in (-1, 1):
        arm = [(side * 11, -long), (side * 6, -long * 0.4), (side * 3, 0), (side * 6, long * 0.4), (side * 11, long)]
        line = smooth(place(arm, x, y, angle))
        c.line(line, wide + 3.6, mix(colour, "#1c2430", 0.5))
        c.tube(line, wide, colour, depth=4)
        if swap and side == (1 if swap == BLUE else -1):
            c.tube(line[-15:], wide, swap, depth=4)
    c.solid(ellipse(x, y, 7, 7), "#f4e3a0", depth=4, width=1.8)


def _spindle(c: Canvas, cx: float, cy: float, reach: float, ys, poles: bool = True) -> None:
    """Fibres from both ends; ``poles`` draws centrosomes, which plant cells lack."""
    for side in (-1, 1):
        for y in ys:
            c.line([(cx + side * reach, cy), (cx + side * 14, y)], 2.4, "#9ab0c4")
        if poles:
            c.solid(ellipse(cx + side * reach, cy, 9, 9), "#4f9a8a", depth=5, width=1.8)


def make_lineups(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 198
        cells = [(cx - 118, cy, 112, 150), (cx + 118, cy, 112, 150)] if part == "metaphase2" else [(cx, cy, 214, 170)]
        for x, y, rx, ry in cells:
            c.solid(ellipse(x, y, rx, ry), "#fdf0e0", depth=20, shadow=6, width=4.4, edge="#c9883a")
        if part == "prophase1":                            # pairs crossed over, scattered
            c.outline(ellipse(cx, cy, 132, 118), 3, "#a99ac8")
            for x, y, long, turn in ((cx - 44, cy - 24, 58, 24), (cx + 52, cy + 34, 38, -32)):
                for side, colour, other in ((-1, RED, BLUE), (1, BLUE, RED)):
                    t = math.radians(turn)
                    _double(c, x + side * 17 * math.cos(t), y + side * 17 * math.sin(t), long, colour, turn, other)
        elif part == "metaphase1":
            _spindle(c, cx, cy, 186, (cy - 66, cy + 72))
            for y, long in ((cy - 62, 58), (cy + 76, 36)):
                for side, colour, other in ((-1, RED, BLUE), (1, BLUE, RED)):
                    _double(c, cx + side * 18, y, long, colour, 0, other)
        elif part == "metaphase2":
            for x, y, _, _ in cells:
                _spindle(c, x, y, 88, (y - 50, y + 62))
                first = x < cx
                _double(c, x, y - 52, 50, RED if first else BLUE, 0, BLUE if first else RED)
                _double(c, x, y + 66, 33, RED if first else BLUE, 0, BLUE if first else RED)
        else:
            spots = ((cy - 104, 36, RED), (cy - 36, 27, BLUE), (cy + 36, 36, BLUE), (cy + 104, 27, RED))
            _spindle(c, cx, cy, 186, [y for y, _, _ in spots])
            for y, long, colour in spots:
                _double(c, cx, y, long * 0.86, colour)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q18: cells of a plant --------------------------------------------------
def make_plant_cell_jobs(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 198
        if part == "fibre":                                # long, thick-walled, empty
            for dy, shift in ((-74, -16), (0, 14), (74, -8)):
                y = cy + dy
                half = 226
                c.solid(smooth([(cx + shift - half, y), (cx - 130, y - 33), (cx + 130, y - 33), (cx + shift + half, y), (cx + 130, y + 33), (cx - 130, y + 33)], True), "#d9a86a", depth=17, shadow=4,
                        width=3, edge="#7a4a1c")
                c.solid(smooth([(cx + shift - half + 60, y), (cx - 110, y - 8), (cx + 110, y - 8), (cx + shift + half - 60, y), (cx + 110, y + 8), (cx - 110, y + 8)], True), "#fdf8ee", depth=0, width=2.2,
                        edge="#7a4a1c")
        elif part in ("sieve_tube", "companion"):
            # Both cells are drawn; the one asked about is in colour, its neighbour is greyed.
            tube = part == "sieve_tube"
            left = cx - 124
            c.solid(rounded(left, cy - 164, left + 150, cy + 164, 12), "#c9dca0" if tube else "#e3e6e9", depth=12, shadow=5, width=4, edge="#5a7a34" if tube else "#a9b2ba")
            c.solid(rounded(left + 15, cy - 140, left + 135, cy + 140, 8), "#f7fae8" if tube else "#f4f5f6", depth=0, width=2.2, edge="#8aa85a" if tube else "#c3cad0")
            for y in (cy - 152, cy + 152):                 # plates with pores
                for k in range(5):
                    c.solid(rounded(left + 20 + 24 * k, y - 11, left + 34 + 24 * k, y + 11, 4), "#ffffff", depth=0, width=2, edge="#5a7a34" if tube else "#b5bdc5")
            if tube:
                for k in range(4):
                    c.line(smooth([(left + 40 + 24 * k, cy - 130), (left + 34 + 24 * k, cy - 44), (left + 44 + 24 * k, cy + 44), (left + 38 + 24 * k, cy + 130)]), 3, "#b8cf8a")
                for k, (dx, dy) in enumerate(((28, -84), (118, -34), (32, 28), (116, 92))):
                    c.solid(ellipse(left + dx, cy + dy, 9, 14), "#e8d27a", depth=6, width=1.6)
            right = left + 158
            c.solid(rounded(right, cy - 130, right + 92, cy + 130, 14), "#c9dca0" if not tube else "#e3e6e9", depth=9, shadow=5, width=4, edge="#5a7a34" if not tube else "#a9b2ba")
            c.solid(rounded(right + 9, cy - 121, right + 83, cy + 121, 10), "#f3e9c4" if not tube else "#f4f5f6", depth=0, width=2, edge="#8aa85a" if not tube else "#c3cad0")
            if not tube:
                _nucleus(c, right + 46, cy - 6, 27)
                for k, (dx, dy, a) in enumerate(((28, -100, 80), (62, -92, 100), (26, -54, 70), (66, -50, 80), (26, 48, 100), (64, 44, 80), (28, 92, 80), (62, 94, 100))):
                    _mito(c, right + dx, cy + dy, a, 0.62)
        else:                                              # two guard cells round a pore
            c.solid(rounded(px + 92, py + 24, px + 552, py + 372, 20), "#e4efcf", depth=0, width=2.4, edge="#a9c080")
            for x in (cx - 118, cx + 122):
                c.line(smooth([(x, py + 26), (x + (14 if x > cx else -14), py + 90), (x - (8 if x > cx else -8), py + 150)]), 3.4, "#9ab870")
                c.line(smooth([(x - (8 if x > cx else -8), py + 250), (x + (14 if x > cx else -14), py + 310), (x, py + 370)]), 3.4, "#9ab870")
            c.shape(ellipse(cx, cy, 27, 84), "#33443a", depth=0)
            for side in (-1, 1):
                c.solid(smooth([(cx + side * 4, cy - 136), (cx + side * 74, cy - 116), (cx + side * 104, cy), (cx + side * 74, cy + 116), (cx + side * 4, cy + 136), (cx + side * 27, cy + 62), (cx + side * 33, cy),
                                (cx + side * 27, cy - 62)], True), "#b4d68c", depth=20, shadow=4, width=4, edge="#4a7a2a")
                _nucleus(c, cx + side * 70, cy, 18)
                for dx, dy, a in ((52, -86, 50), (74, -48, 70), (74, 48, 110), (52, 86, 130), (34, -108, 30), (34, 108, 150)):
                    c.solid(place(ellipse(0, 0, 15, 9), cx + side * dx, cy + dy, a if side > 0 else 180 - a), "#3f9a3a", depth=6, width=1.8, edge="#1f5a1c")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q19: ploidy ------------------------------------------------------------
def make_ploidy_cells(spec) -> Path:
    from otk.sets._support.organelle_diagrams import HAPLOID, PLOIDIES
    c = Canvas(1200, 830)
    corners = _panels(c)
    longs = (40, 34, 29, 24, 19)
    assert len(longs) == HAPLOID
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 198
        total, paired = PLOIDIES[part]
        c.solid(ellipse(cx, cy, 222, 170), "#f3f7e2", depth=20, shadow=6, width=4.4, edge="#8aa85a")
        c.outline(ellipse(cx, cy, 196, 146), 2.6, "#b9a5dc")
        if paired:
            for k, long in enumerate(longs):
                x, y = cx - 136 + 68 * k, cy + (34 if k % 2 else -34)
                for side, colour, other in ((-1, RED, BLUE), (1, BLUE, RED)):
                    _double(c, x + side * 13, y, long * 1.1, colour, 0, other, 8)
        else:
            sets = total // HAPLOID
            for row in range(sets):
                for k, long in enumerate(longs):
                    x = cx + (-124 + 62 * k + 8 * ((row + k) % 2)) * (1 if sets < 3 else 0.86)
                    y = cy + (row - (sets - 1) / 2) * 86 + (7 if k % 2 else -7)
                    squeeze = 1.0 if sets < 3 else 0.86
                    _double(c, x, y, long * squeeze, (RED, BLUE, "#4f9a5a")[row], (k * 37 + row * 50) % 60 - 30, None, 8)
    _letters(c, corners)
    return c.save(spec.asset_id)
