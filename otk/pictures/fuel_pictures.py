"""Stomata, leaf sections, a chloroplast at work, animal guts and the glands of digestion.

Drawn with the illustration kit from ``otk.sets._support.fuel_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, place, rounded, smooth
from .process_pictures import _letters, _panels

LEAF, STEM = "#6fae4a", "#3f6e2a"


# ---- Q51: stomata -----------------------------------------------------------
def _stoma(c: Canvas, x: float, y: float, turn: float, is_open: bool) -> None:
    gap = 11 if is_open else 1.5
    c.solid(place(ellipse(0, 0, 31, 24 if is_open else 18), x, y, turn), "#33502a" if is_open else "#7fb552", depth=0, width=2.2, edge=STEM)
    for s in (-1, 1):
        c.solid(place(smooth([(-31, 0), (-18, s * 17), (0, s * (15 + gap * 0.75)), (18, s * 17), (31, 0), (16, s * gap * 0.75), (0, s * gap), (-16, s * gap * 0.75)], True), x, y, turn), "#7fc25a", depth=8, width=2.2, edge=STEM)
        for dx in (-13, 0, 13):
            c.solid(place(ellipse(dx, s * (gap * 0.9 + 6), 3, 3), x, y, turn), "#3f8a2e", depth=0, width=1)


def make_stomata_states(spec) -> Path:
    from otk.sets._support.fuel_diagrams import SURFACES
    c = Canvas(1200, 830)
    corners = _panels(c)
    few = {0, 3, 5, 8, 10}
    for part, (px, py) in zip(spec.parts, corners):
        count, is_open = SURFACES[part]
        x0, y0, x1, y1 = px + 76, py + 26, px + 556, py + 366
        c.solid(rounded(x0, y0, x1, y1, 16), "#cfe8b4", depth=10, shadow=4, width=2.8, edge=STEM)
        for row in range(4):                               # wavy walls of the skin cells
            for col in range(6):
                x, y = x0 + 40 + 80 * col, y0 + 43 + 85 * row
                pts = [(x + (34 + 4 * math.cos(6 * a)) * math.cos(a), y + (36 + 4 * math.sin(5 * a)) * math.sin(a)) for a in (2 * math.pi * k / 24 for k in range(24))]
                c.line(smooth(pts, True), 2, "#8fb86a")
        spots = [(col, row) for row in range(3) for col in range(4)]
        for k, (col, row) in enumerate(spots):
            if count < 12 and k not in few:
                continue
            _stoma(c, x0 + 66 + 116 * col + (12 if row % 2 else -8), y0 + 60 + 110 * row, (37 * k) % 50 - 25, is_open)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q52: leaf sections -----------------------------------------------------
def make_leaf_kinds(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        x0, x1 = px + 80, px + 552
        top, bottom = {"sun": (40, 366), "shade": (118, 288), "c4": (80, 326), "floating": (54, 356)}[part]
        y0, y1 = py + top, py + bottom
        c.solid(rounded(x0, y0, x1, y1, 8), "#eef6df", depth=0, shadow=4, width=2.6, edge=STEM)
        gaps_up = (4, 9) if part == "floating" else ()
        gaps_down = () if part == "floating" else (3, 8)
        for y, gaps in ((y0, gaps_up), (y1 - 26, gaps_down)):
            for k in range(13):
                x = x0 + 4 + 35.8 * k
                if k in gaps:
                    for s in (-1, 1):
                        c.solid(ellipse(x + 17 + s * 9, y + 13, 7, 11), "#8fc26a", depth=4, width=1.8, edge=STEM)
                    continue
                c.solid(rounded(x, y + 2, x + 34, y + 24, 6), "#e6f0c8", depth=5, width=1.8, edge="#8aa05a")

        def cell(x, y, rx, ry, plastids, colour="#c3e39a"):
            c.solid(ellipse(x, y, rx, ry), colour, depth=6, width=1.8, edge=STEM)
            for k in range(plastids):
                a = 2 * math.pi * k / plastids + 0.4
                c.solid(ellipse(x + (rx - 6) * 0.86 * math.cos(a), y + (ry - 6) * 0.9 * math.sin(a), 4.6, 4), "#3f8a2e", depth=0, width=1)
        if part in ("sun", "shade"):
            rows, tall = (2, 82) if part == "sun" else (1, 58)
            for row in range(rows):
                for k in range(18 if part == "sun" else 14):
                    step = 472 / (18 if part == "sun" else 14)
                    cell(x0 + step * (k + 0.5), y0 + 30 + tall * (row + 0.5), step * 0.44, tall * 0.48, 8 if part == "sun" else 6)
            for k in range(26 if part == "sun" else 13):
                row = k // 13
                x = x0 + 24 + 35.6 * (k % 13) + (15 if row else 0)
                y = y0 + 30 + tall * rows + 28 + 46 * row + 9 * math.sin(2.1 * k)
                if x < x1 - 14:
                    cell(x, y, 15, 16, 4)
        elif part == "c4":
            for col in range(3):
                x, y = x0 + 86 + 150 * col, (y0 + y1) / 2
                for k in range(14):                        # outer ring of mesophyll
                    a = 2 * math.pi * k / 14
                    cell(x + 65 * math.cos(a), y + 76 * math.sin(a), 13, 15, 3)
                for k in range(9):                         # bundle sheath, big cells full of plastids
                    a = 2 * math.pi * k / 9
                    cell(x + 37 * math.cos(a), y + 43 * math.sin(a), 15, 16, 6, "#8fc26a")
                c.solid(ellipse(x, y, 23, 27), "#d3e6f5", depth=6, width=2, edge="#4f7596")
                for dx, dy in ((-7, -8), (8, -6), (0, 6)):
                    c.solid(ellipse(x + dx, y + dy, 6, 6), "#ffffff", depth=0, width=2, edge="#4f7596")
        else:
            for k in range(14):
                cell(x0 + 472 / 14 * (k + 0.5), y0 + 62, 14, 32, 6)
            for k in range(4):                             # air spaces that keep it afloat
                a = x0 + 12 + 114 * k
                c.solid(rounded(a, y0 + 108, a + 104, y1 - 40, 30), "#ffffff", depth=0, width=2.2, edge="#8aa05a")
            for k in range(5):
                x = x0 + 6 + 114.5 * k
                for row in range(4):
                    cell(min(max(x, x0 + 9), x1 - 9), y0 + 124 + 38 * row, 8, 17, 2)
            c.shape(rounded(px + 8, y1 + 2, px + 568, py + 384, 12), "#b9dcf2", depth=0)
            for x in range(4):
                c.line(smooth([(px + 60 + 130 * x, y1 + 16), (px + 80 + 130 * x, y1 + 11), (px + 100 + 130 * x, y1 + 16)]), 3, "#6fa8cc")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q53: a chloroplast at work ---------------------------------------------
def make_light_and_calvin(spec) -> Path:
    c = Canvas(1240, 860)
    c.solid(rounded(12, 12, 1228, 848, 30), "#e6f3d8", depth=0, width=2.2, edge="#c3ced9")
    c.text(118, 54, "stroma", 28, "#4a6a3a", italic=True)
    c.solid(rounded(40, 380, 1200, 800, 60), "#8fc26a", depth=0, shadow=5, width=3, edge=STEM)
    c.solid(rounded(82, 422, 1158, 758, 34), "#fbf6da", depth=0, width=2.6, edge=STEM)
    c.text(170, 720, "lumen", 28, "#7a6a2a", italic=True)
    for k in range(40):                                    # lipid heads along the membrane
        for y in (386, 418):
            c.solid(ellipse(98 + 26.8 * k, y, 7, 7), "#cfe8b4", depth=2, width=1.2, edge=STEM)

    def body(x, w, h, colour):
        c.solid(rounded(x - w / 2, 402 - h / 2, x + w / 2, 402 + h / 2, 26), colour, depth=22, shadow=4, width=3)
    body(230, 122, 130, "#4f9a5a")
    c.text(230, 402, "PSII", 30, "#ffffff")
    body(424, 92, 104, "#c98a3a")
    body(604, 122, 130, "#3f7f8a")
    c.text(604, 402, "PSI", 30, "#ffffff")
    body(762, 92, 92, "#c0567a")
    electrons = smooth([(292, 380), (378, 372), (470, 372), (542, 380)])
    c.arrow(electrons, 6, "#e0a010", 20)
    c.arrow([(666, 380), (714, 376)], 6, "#e0a010", 20)
    for x, s in ((178, 1), (610, -1)):                     # light
        c.arrow(smooth([(x - s * 60 * (1 if s > 0 else 0.55), 236), (x - s * 24, 262), (x - s * 16, 276), (x, 298), (x + s * 4, 330)]), 7, "#f2b52a", 24)
    c.text(230, 548, "H₂O", 30)
    c.arrow([(276, 548), (334, 548)], 6, INK, 20)
    c.text(436, 548, "½ O₂ + 2H⁺", 30)
    c.line([(230, 526), (230, 470)], 6, INK)
    for x, y in ((520, 640), (610, 700), (700, 630), (790, 700), (860, 610), (400, 670), (930, 690), (960, 560)):
        c.solid(ellipse(x, y, 20, 20), "#d9543f", depth=9, shadow=2, width=2)
        c.text(x, y, "H⁺", 19, "#ffffff")
    # ATP synthase: stalk in the membrane, head in the stroma
    sx = 1040
    c.solid(rounded(sx - 48, 364, sx + 48, 440, 20), "#8c5fc0", depth=18, shadow=4, width=3)
    c.solid(rounded(sx - 13, 312, sx + 13, 368, 6), "#a98ad8", depth=6, width=2.4)
    for k in (-1, 1, 0):
        c.solid(ellipse(sx + 38 * k, 282, 31, 44), "#a98ad8", depth=16, shadow=2, width=2.8)
    c.arrow([(sx, 560), (sx, 452)], 8, "#d9543f", 28)
    c.text(sx - 6, 176, "ADP → ATP", 28)
    c.text(782, 276, "NADP⁺ → NADPH", 28)
    c.arrow(smooth([(762, 352), (764, 330), (762, 304)]), 6, INK, 20)
    ring = [(500 + 92 * math.cos(math.radians(a)), 152 + 80 * math.sin(math.radians(a))) for a in range(-60, 270, 6)]
    c.arrow(ring, 9, "#3f7f4a", 30)
    c.text(500, 140, "Calvin", 27, "#2f5f38")
    c.text(500, 172, "cycle", 27, "#2f5f38")
    c.solid(smooth([(388, 92), (412, 66), (450, 72), (462, 100), (440, 124), (404, 122)], True), "#e07a3a", depth=14, shadow=3, width=2.8)
    c.text(300, 92, "CO₂", 30)
    c.arrow([(340, 92), (382, 94)], 6, INK, 20)
    c.text(712, 152, "sugar", 28)
    c.arrow([(604, 152), (656, 152)], 6, INK, 20)
    places = {"water_split": ((230, 498), (120, 620)), "synthase": ((sx + 34, 300), (1160, 230)), "reductase": ((770, 410), (850, 520)), "rubisco": ((430, 90), (350, 44))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q54: guts --------------------------------------------------------------
GUT, GUT_EDGE = "#e8a48f", "#7a3a2c"


def _tube(c: Canvas, points, width: float, colour: str = GUT) -> None:
    c.line(points, width + 6, GUT_EDGE)
    c.tube(points, width, colour, depth=width * 0.45)


def _coil(x: float, y: float, half: float, turns: int, step: float) -> list:
    """A snake of ``turns`` rows starting at the top."""
    pts = []
    for k in range(turns):
        s = 1 if k % 2 == 0 else -1
        pts += [(x - s * half, y + step * k), (x + s * half, y + step * k)]
        if k < turns - 1:
            pts.append((x + s * (half + step * 0.42), y + step * (k + 0.5)))
    return pts


def make_gut_plans(spec) -> Path:
    c = Canvas(1200, 965)
    corners = [(12, 12), (612, 12), (12, 487), (612, 487)]
    for x, y in corners:
        c.solid(rounded(x, y, x + 576, y + 466, 24), "#f6f9fb", depth=0, edge="#c3ced9", width=2)
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 296
        if part == "human":
            _tube(c, smooth([(cx, py + 26), (cx, py + 80), (cx + 14, py + 112)]), 15)
            _tube(c, smooth([(cx - 24, py + 158), (cx - 74, py + 186), *_coil(cx - 6, py + 218, 58, 5, 32)]), 17, "#f0c0a8")
            _tube(c, smooth([(cx - 62, py + 356), (cx - 108, py + 352), (cx - 116, py + 280), (cx - 104, py + 198), (cx, py + 186), (cx + 104, py + 198), (cx + 116, py + 280), (cx + 104, py + 372), (cx + 32, py + 392), (cx + 6, py + 444)]), 30, "#cf8a78")
            _tube(c, smooth([(cx - 108, py + 366), (cx - 116, py + 384), (cx - 104, py + 398)]), 9, "#cf8a78")
            c.solid(smooth([(cx + 2, py + 96), (cx + 34, py + 84), (cx + 74, py + 102), (cx + 70, py + 146), (cx + 30, py + 172), (cx - 26, py + 168), (cx - 30, py + 148), (cx + 8, py + 136)], True), "#dc7f6d", depth=22, shadow=4, width=3, edge=GUT_EDGE)
        elif part == "rabbit":
            _tube(c, smooth([(cx - 60, py + 26), (cx - 60, py + 64), (cx - 42, py + 92)]), 13)
            _tube(c, smooth([(cx - 74, py + 124), (cx - 130, py + 130), (cx - 164, py + 150), *_coil(cx - 78, py + 168, 74, 6, 29)]), 15, "#f0c0a8")
            c.solid(smooth([(cx - 56, py + 80), (cx - 26, py + 66), (cx + 10, py + 82), (cx + 6, py + 122), (cx - 30, py + 140), (cx - 82, py + 134), (cx - 80, py + 116), (cx - 48, py + 112)], True), "#dc7f6d", depth=20, shadow=4, width=3, edge=GUT_EDGE)
            _tube(c, smooth([(cx - 10, py + 314), (cx + 60, py + 336), (cx + 140, py + 306), (cx + 176, py + 222), (cx + 146, py + 132), (cx + 84, py + 130), (cx + 66, py + 196), (cx + 104, py + 250)]), 50, "#8fae5a")
            for t in range(11):                            # bands on the caecum
                pts = smooth([(cx - 10, py + 314), (cx + 60, py + 336), (cx + 140, py + 306), (cx + 176, py + 222), (cx + 146, py + 132), (cx + 84, py + 130), (cx + 66, py + 196), (cx + 104, py + 250)])
                k = int((t + 1) * (len(pts) - 1) / 12)
                (ax, ay), (bx, by) = pts[k - 1], pts[k + 1]
                d = math.hypot(bx - ax, by - ay) or 1
                nx, ny = -(by - ay) / d, (bx - ax) / d
                c.line([(pts[k][0] - 23 * nx, pts[k][1] - 23 * ny), (pts[k][0] + 23 * nx, pts[k][1] + 23 * ny)], 3, "#5f7a34")
            _tube(c, smooth([(cx - 20, py + 334), (cx - 40, py + 376), (cx + 30, py + 384), (cx + 90, py + 380), (cx + 104, py + 412), (cx + 40, py + 420), (cx, py + 446)]), 17, "#cf8a78")
        elif part == "chicken":
            _tube(c, smooth([(cx - 10, py + 22), (cx - 10, py + 60), (cx + 4, py + 128), (cx + 24, py + 152)]), 14)
            c.solid(smooth([(cx - 14, py + 58), (cx + 34, py + 62), (cx + 62, py + 94), (cx + 40, py + 126), (cx - 2, py + 122), (cx - 22, py + 90)], True), "#eab7a0", depth=20, shadow=4, width=3, edge=GUT_EDGE)
            c.solid(place(ellipse(0, 0, 33, 21), cx + 32, py + 160, 70), "#dc7f6d", depth=14, shadow=3, width=3, edge=GUT_EDGE)
            _tube(c, smooth([(cx - 2, py + 206), (cx - 62, py + 202), (cx - 90, py + 232), *_coil(cx - 20, py + 264, 58, 4, 30)[1:]]), 16, "#f0c0a8")
            c.solid(ellipse(cx + 46, py + 210, 50, 36), "#b5564a", depth=24, shadow=4, width=3.2, edge=GUT_EDGE)
            c.solid(ellipse(cx + 46, py + 210, 21, 11), "#f3dcc8", depth=0, width=2.2, edge=GUT_EDGE)
            for dx, dy in ((-8, 0), (4, -3), (10, 3)):
                c.solid(ellipse(cx + 46 + dx, py + 210 + dy, 4, 3.4), "#8a8f96", depth=0, width=1.2)
            _tube(c, smooth([(cx - 78, py + 354), (cx - 96, py + 384), (cx - 20, py + 398), (cx + 6, py + 446)]), 21, "#cf8a78")
            for s in (-1, 1):                              # paired caeca
                _tube(c, smooth([(cx - 50, py + 394), (cx - 50 + 60 * s + 30, py + 370 + 10 * s), (cx + 60 + 40 * s, py + 368 + 26 * s)]) if s > 0 else smooth([(cx - 70, py + 392), (cx - 130, py + 400), (cx - 160, py + 360)]), 12, "#8fae5a")
        else:
            _tube(c, smooth([(cx - 150, py + 30), (cx - 142, py + 80), (cx - 110, py + 116)]), 16)
            _tube(c, smooth(_coil(cx + 84, py + 300, 74, 4, 32)), 16, "#f0c0a8")
            _tube(c, smooth([(cx + 10, py + 396), (cx - 60, py + 404), (cx - 120, py + 392), (cx - 126, py + 340), (cx - 60, py + 330), (cx - 40, py + 366), (cx - 90, py + 372), (cx - 170, py + 430)]), 20, "#cf8a78")
            c.solid(smooth([(cx - 170, py + 130), (cx - 90, py + 78), (cx + 30, py + 74), (cx + 120, py + 110), (cx + 130, py + 184), (cx + 60, py + 246), (cx - 60, py + 262), (cx - 160, py + 220)], True), "#dc9a7a", depth=44, shadow=6, width=3.4, edge=GUT_EDGE)
            c.line(smooth([(cx - 160, py + 180), (cx - 60, py + 158), (cx + 40, py + 172), (cx + 122, py + 158)]), 3.4, GUT_EDGE)
            c.solid(ellipse(cx - 164, py + 206, 38, 34), "#c98a5a", depth=18, shadow=3, width=3, edge=GUT_EDGE)
            c.solid(ellipse(cx - 96, py + 262, 40, 32), "#b9705a", depth=18, shadow=3, width=3, edge=GUT_EDGE)
            c.solid(smooth([(cx - 62, py + 266), (cx - 10, py + 246), (cx + 54, py + 258), (cx + 62, py + 288), (cx + 4, py + 304), (cx - 56, py + 296)], True), "#dc7f6d", depth=18, shadow=3, width=3, edge=GUT_EDGE)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q55: glands of digestion -----------------------------------------------
def make_bile_and_juice(spec) -> Path:
    c = Canvas(1240, 860)
    c.solid(rounded(12, 12, 1228, 848, 30), "#f8f3ee", depth=0, width=2.2, edge="#c3ced9")
    _tube(c, smooth([(560, 22), (560, 96), (590, 150)]), 26)
    duodenum = smooth([(404, 300), (330, 306), (294, 370), (290, 520), (310, 640), (380, 690), (500, 690), (590, 660), (640, 690)])
    _tube(c, duodenum, 62, "#f0c0a8")
    c.solid(smooth([(570, 130), (640, 96), (730, 130), (740, 230), (670, 320), (540, 344), (420, 334), (388, 312), (400, 278), (480, 280), (556, 240)], True), "#dc7f6d", depth=44, shadow=6, width=3.4, edge=GUT_EDGE)
    c.solid(smooth([(340, 470), (400, 430), (500, 440), (620, 410), (740, 380), (764, 408), (700, 456), (560, 492), (460, 520), (380, 540), (340, 520)], True), "#f2cf7a", depth=26, shadow=4, width=3.2, edge="#8a6414")
    for k in range(9):
        x = 390 + 38 * k
        c.line(smooth([(x, 456 - 5 * k + 8), (x + 12, 482 - 7 * k), (x + 4, 502 - 8 * k)]), 2.2, "#b58a2a")
    c.line(smooth([(352, 492), (440, 480), (560, 456), (720, 408)]), 6, "#8a6414")
    c.solid(smooth([(86, 160), (190, 76), (360, 66), (500, 104), (520, 150), (420, 206), (300, 250), (180, 296), (100, 270)], True), "#a5483a", depth=56, shadow=7, width=3.6, edge="#4f1a12")
    c.line(smooth([(352, 74), (338, 150), (300, 246)]), 3.4, "#6a2418")
    c.solid(smooth([(218, 268), (262, 262), (278, 300), (262, 346), (226, 350), (206, 312)], True), "#5f9a4a", depth=20, shadow=4, width=3.2, edge="#2f5a1e")
    duct = smooth([(330, 236), (322, 280), (326, 400), (338, 492)])
    c.line(duct, 13, "#2f5a1e")
    c.tube(duct, 8, "#8fc26a", depth=3)
    side = smooth([(262, 292), (296, 288), (322, 306)])
    c.line(side, 13, "#2f5a1e")
    c.tube(side, 8, "#8fc26a", depth=3)
    # close-up of the lining
    c.line([(604, 690), (760, 560)], 3, "#7d8b99")
    c.line([(604, 706), (760, 806)], 3, "#7d8b99")
    c.solid(rounded(760, 500, 1204, 824, 24), "#fdf8f2", depth=0, shadow=5, width=3, edge="#7d8b99")
    for col in range(3):
        x = 842 + 140 * col
        c.solid(rounded(x - 64, 636, x + 64, 806, 12), "#f3c9b4", depth=14, width=2.8, edge=GUT_EDGE)
        c.solid(ellipse(x, 740, 30, 24), "#a58ad0", depth=11, width=2.4, edge="#5f4a94")
        for k in range(9):                                 # microvilli
            u = x - 54 + 13.5 * k
            c.solid(rounded(u - 4.6, 578, u + 4.6, 642, 4), "#f3c9b4", depth=4, width=2, edge=GUT_EDGE)
            if k % 2 == 0:
                c.solid(ellipse(u, 570, 8, 8), "#3f8f8a", depth=4, width=1.6)
    for x, y in ((820, 530), (930, 540), (1040, 528), (1130, 542)):
        c.solid(place(rounded(-20, -9, 0, 9, 5), x, y, 20), "#f0a040", depth=5, width=1.8)
        c.solid(place(rounded(0, -9, 20, 9, 5), x, y, 20), "#f7d06a", depth=5, width=1.8)
    places = {"liver": ((180, 180), (70, 60)), "gall_bladder": ((236, 312), (86, 400)), "pancreas": ((610, 436), (860, 330)), "villi": ((896, 604), (1150, 430))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)
