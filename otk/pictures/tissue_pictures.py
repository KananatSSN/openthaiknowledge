"""Root, cell-wall, stem, organ and phloem plates, drawn with the illustration kit.

The specs are in ``otk.sets._support.tissue_diagrams``. Every picture is original.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from .illustration import Canvas, Point, ellipse, mix, place, rounded, smooth
from .plant_pictures import _dicot_stem
from .process_pictures import _letters, _panels

WALL = "#cdb684"
LUMEN = "#f7faee"
GREEN = "#8fbf6a"


# ---- Q71: where a root grows ------------------------------------------------

def _half_width(y: float) -> float:
    """Half the width of the young root at a height; it narrows into the tip."""
    return 128 * min(1.0, math.sqrt(max(0.0, 1 - ((y - 560) / 250) ** 2)) if y > 560 else 1.0)


def make_root_growth(spec) -> Path:
    """A young root tip cut lengthwise, and an old root cut across."""
    c = Canvas(1200, 900)
    x = 250
    for k in range(26):                     # root hairs, above the growing part
        side = -1 if k % 2 else 1
        y = 60 + 9 * k
        c.line(smooth([(x + side * 120, y), (x + side * 158, y - 6), (x + side * (182 + 9 * (k % 3)), y + 4)]), 6,
               "#e2cf9c")
    cap = smooth([(x - 122, 690), (x - 104, 772), (x - 52, 838), (x, 858), (x + 52, 838), (x + 104, 772),
                  (x + 122, 690), (x + 70, 716), (x, 726), (x - 70, 716)], True)
    c.solid(cap, "#d9b26a", depth=26, shadow=5, edge="#8f6a2c", width=3)
    for share, count in ((0.88, 13), (0.70, 10)):   # loose cells, in layers
        for k in range(count):
            a = math.pi * (0.10 + 0.80 * k / (count - 1))
            px, py = x + 118 * share * math.cos(a), 700 + 150 * share * math.sin(a)
            c.solid(ellipse(px, py, 13, 8, math.degrees(math.atan2(150 * math.cos(a), -118 * math.sin(a)))), "#ecd096",
                    depth=5, width=1.5, edge="#a77f3c")
    body = [(x - 128, 40), (x + 128, 40)] + [(x + _half_width(y), y) for y in range(560, 800, 8)] + [
        (x - _half_width(y), y) for y in range(792, 552, -8)]
    c.solid([p for p in body if p[1] < 779], "#f3e3b6", depth=34, edge="#a88645", width=3)
    c.shape([(x - 40, 42), (x + 40, 42), (x + 40, 560), (x + 24, 680), (x - 24, 680), (x - 40, 560)], "#e3c98c",
            depth=16)
    y, row = 772.0, 0
    while y > 46:                           # cells: small and dense at the tip, long above it
        tall = 13 if y > 640 else min(13 + (640 - y) * 0.13, 62)
        half = _half_width(y) - 3
        columns = 10
        c.line([(x - half, y), (x + half, y)], 1.6, "#b8995a", 0.9)
        for k in range(1, columns):
            px = x - half + 2 * half * k / columns
            above = _half_width(y - tall) - 3
            c.line([(px, y), (x - above + 2 * above * k / columns, max(y - tall, 44))], 1.6, "#b8995a", 0.9)
        if y > 610:
            for k in range(columns):
                c.shape(ellipse(x - half + 2 * half * (k + 0.5) / columns, y - tall / 2, 5, 4.2), "#9a5a8c", depth=3)
        y -= tall
        row += 1
    cx, cy = 780, 450
    c.arrow([(484, 116), (548, 206)], 6, "#8b98a6", 24)
    c.text(566, 84, "Older root", 27)
    c.solid(ellipse(cx, cy, 306, 306), "#7b5a43", depth=26, shadow=8, edge="#4a3325", width=3)
    for k in range(3):
        c.outline(ellipse(cx, cy, 300 - 11 * k, 300 - 11 * k), 2, "#5a3f2e", 0.8)
    for r, colour in ((268, "#7fc05a"), (256, "#ecd3a0"), (196, "#7fc05a"), (184, "#d3a267")):
        c.shape(ellipse(cx, cy, r, r), colour, depth=6, light=0.2, shade=0.18)
    for r in (212, 228, 243):
        for k in range(int(r / 3.4)):
            a = 2 * math.pi * k / int(r / 3.4)
            c.outline(ellipse(cx + r * math.cos(a), cy + r * math.sin(a), 8, 6, math.degrees(a) + 90)[::6], 1.5,
                      "#b98f55")
    rings = [(r, max(int(r / 5.5), 6)) for r in (66, 92, 118, 143, 166)]
    for r, count in rings:
        for k in range(count):
            a = 2 * math.pi * (k + 0.5 * (r % 4 == 2)) / count
            size = 9.5 if k % 2 else 6.5
            c.solid(ellipse(cx + r * math.cos(a), cy + r * math.sin(a), size, size), "#fbf0d6", depth=4, width=2.4,
                    edge="#8a5a2c")
    star = [(cx + (50 if k % 2 == 0 else 18) * math.cos(math.pi * k / 4),
             cy + (50 if k % 2 == 0 else 18) * math.sin(math.pi * k / 4)) for k in range(8)]
    c.solid(star, "#a9683a", depth=10)
    for i, part in enumerate(spec.parts):
        tip, at = {"apical_meristem": ((262, 700), (446, 640)), "root_cap": ((262, 812), (446, 812)),
                   "vascular_cambium": ((cx + 190 * math.cos(-0.5), cy + 190 * math.sin(-0.5)), (1130, 250)),
                   "cork_cambium": ((cx + 262 * math.cos(0.55), cy + 262 * math.sin(0.55)), (1130, 690))}[part]
        c.label(tip, at, str(i + 1))
    return c.save(spec.asset_id)


# ---- Q72: four kinds of wall ------------------------------------------------

def _hexagons(x0: float, y0: float, x1: float, y1: float, r: float, seed: int, jitter: float = 0.12):
    """Cells packed like a honeycomb, shaken a little; neighbours share their corners."""
    def corner(px, py):
        rng = Random(f"{seed}/{round(px)}/{round(py)}")
        return px + rng.uniform(-jitter, jitter) * r, py + rng.uniform(-jitter, jitter) * r
    row, y = 0, y0
    while y <= y1:
        x = x0 + (r * math.sqrt(3) / 2 if row % 2 else 0)
        while x <= x1:
            yield x, y, [corner(x + r * math.cos(math.radians(60 * k + 30)), y + r * math.sin(math.radians(60 * k + 30)))
                         for k in range(6)]
            x += r * math.sqrt(3)
        y += 1.5 * r
        row += 1


def _shrunk(points: list[Point], share: float) -> list[Point]:
    cx, cy = sum(p[0] for p in points) / len(points), sum(p[1] for p in points) / len(points)
    return [(cx + (px - cx) * share, cy + (py - cy) * share) for px, py in points]


def _wall_cell(c: Canvas, x: float, y: float, hexagon: list[Point], r: float, kind: str, wall: str = WALL,
               lumen: str = LUMEN) -> None:
    c.shape(_shrunk(hexagon, 1.02), wall, depth=0)
    if kind == "collenchyma":               # round hollows leave the corners thick
        c.solid(ellipse(x, y, r * 0.71, r * 0.69), lumen, depth=r * 0.22, width=1.6, edge=mix(wall, "#4a3a1c", 0.4))
        return
    c.outline(hexagon, 1.6, mix(wall, "#4a3a1c", 0.45), 0.8)
    if kind == "fiber":
        for share in (0.78, 0.58):
            c.outline(smooth(_shrunk(hexagon, share), True, 5), 1.4, mix(wall, "#4a3a1c", 0.3), 0.8)
        c.solid(ellipse(x, y, r * 0.24, r * 0.22), lumen, depth=2, width=1.6, edge=mix(wall, "#4a3a1c", 0.5))
    else:
        c.solid(smooth(_shrunk(hexagon, 0.90), True, 4), lumen, depth=r * 0.24, width=1.3,
                edge=mix(wall, "#4a3a1c", 0.4))


def _field(c: Canvas, x: float, y: float, r: float, kind: str, seed: int) -> None:
    """A torn-off piece of tissue filling a panel."""
    for px, py, hexagon in _hexagons(x + 60, y + 60, x + 530, y + 350, r, seed):
        if ((px - x - 296) / 236) ** 4 + ((py - y - 204) / 152) ** 4 < 1:
            _wall_cell(c, px, py, hexagon, r, kind)
            if kind == "parenchyma" and Random(f"{px:.0f}{py:.0f}").random() < 0.6:
                c.solid(ellipse(px + r * 0.4, py + r * 0.36, r * 0.17, r * 0.15), "#b99ad0", depth=4, width=1.2)


def make_cell_walls(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for (x, y), part in zip(corners, spec.parts):
        if part != "vessel":
            _field(c, x, y, {"collenchyma": 38, "fiber": 33, "parenchyma": 46}[part], part, len(part))
            continue
        _field(c, x, y, 19, "parenchyma-small", 5)
        for px, py, r in ((196, 146, 72), (356, 132, 66), (262, 276, 74), (420, 262, 64)):
            c.solid(ellipse(x + px, y + py, r, r * 0.95), WALL, depth=8, width=2, edge="#8a7440")
            c.solid(ellipse(x + px, y + py, r - 13, r * 0.95 - 13), LUMEN, depth=20, width=2, edge="#8a7440")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q73: what holds a stem up ----------------------------------------------

def make_stem_strength(spec) -> Path:
    """The edge of a herb's stem: skin, collenchyma, cortex, one vascular bundle and pith."""
    c = Canvas(1200, 900)
    blank = c.pixels.copy()
    cx = 560
    c.shape(rounded(40, 60, 1080, 876, 16), "#bfc592", depth=0)

    def bundle(px, py):
        return ((px - cx) / 214) ** 2 + ((py - 452) / 286) ** 2 < 1
    for px, py, hexagon in _hexagons(36, 92, 1100, 200, 21, 73):
        _wall_cell(c, px, py, hexagon, 21, "collenchyma", "#b9a56c", "#f1f6df")
    for px, py, hexagon in _hexagons(36, 222, 1112, 892, 29, 74):
        if not bundle(px, py):
            _wall_cell(c, px, py, hexagon, 29, "parenchyma", "#c3c79a", "#eef5dc" if py < 560 else "#fbfaef")
            if py < 480:
                rng = Random(int(px * 7 + py))
                for _ in range(3):
                    a = rng.uniform(0, 6.28)
                    c.shape(ellipse(px + 17 * math.cos(a), py + 17 * math.sin(a), 5, 3.6, math.degrees(a) + 90),
                            "#6aa04a", depth=3)
    c.solid(ellipse(cx, 452, 220, 292), "#d9cda0", depth=10, edge="#94834e", width=2.4)

    def inside(px, py, margin):
        return ((px - cx) / (214 - margin)) ** 2 + ((py - 452) / (286 - margin)) ** 2 < 1
    for px, py, hexagon in _hexagons(cx - 210, 184, cx + 210, 300, 14, 75):
        if inside(px, py, 8):
            _wall_cell(c, px, py, hexagon, 14, "fiber", "#b8763f", "#fbf0dc")
    for px, py, hexagon in _hexagons(cx - 212, 318, cx + 212, 412, 11, 76, 0.2):
        if inside(px, py, 8):
            _wall_cell(c, px, py, hexagon, 11, "parenchyma", "#7ba58c", "#e3f2e6")
    for row in range(4):
        y = 424 + 10 * row
        for k in range(-13, 14):
            if inside(cx + 15 * k, y, 12):
                c.solid(rounded(cx + 15 * k - 7, y - 4.5, cx + 15 * k + 7, y + 4.5, 2), "#f1e7b8", depth=2, width=1,
                        edge="#94834e")
    for px, py, hexagon in _hexagons(cx - 205, 472, cx + 205, 730, 13, 77):
        if inside(px, py, 9):
            _wall_cell(c, px, py, hexagon, 13, "parenchyma", "#cf8f72", "#fdeee4")
    for column in range(-2, 3):
        for row in range(4):
            px, py, r = cx + 72 * column, 498 + 60 * row, 28 - 3.4 * row
            if inside(px, py, r + 6):
                c.solid(ellipse(px, py, r, r), "#b5533f", depth=5, width=2)
                c.solid(ellipse(px, py, r - 6, r - 6), "#fffaf4", depth=r * 0.4, width=1.6)
    for x0, y0, x1, y1 in ((0, 0, 41, 900), (1080, 0, 1200, 900), (0, 872, 1200, 900)):
        c.restore(blank, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    c.outline([(41, 60), (1080, 60), (1080, 872), (41, 872)], 2.6, "#8d9a5e")
    for k in range(27):                     # the skin, with its waxy cuticle
        c.solid(rounded(43 + 38.4 * k, 50, 79 + 38.4 * k, 80, 9), "#dfe8c4", depth=9, width=2, edge="#7d8f52")
    c.line([(42, 46), (1080, 46)], 8, "#e8c764")
    places = {"collenchyma": ((900, 140), (1140, 140)), "fiber": ((640, 236), (1140, 310)),
              "vessel": ((632, 498), (1140, 498)), "pith": ((880, 800), (1140, 760))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q74: organs cut open ---------------------------------------------------

def leaf_section(c: Canvas, x0: float, x1: float, top: float, layers, spongy: float, seed: int) -> float:
    """A strip of leaf; ``layers`` are palisade cell heights. Returns its lower edge."""
    foot = top + 54 + sum(layers) + spongy
    c.shape(rounded(x0, top + 6, x1, foot - 6, 10), "#eef6de", depth=0)
    count = round((x1 - x0) / 38)
    step = (x1 - x0) / count
    rng = Random(seed)

    def grains(px, py, rx, ry, number):
        for k in range(number):
            a = 2 * math.pi * k / number + 0.3
            c.solid(ellipse(px + rx * math.cos(a), py + ry * math.sin(a), 6.5, 4.4, math.degrees(a) + 90), "#4f963c",
                    depth=4, width=1)
    y = top + 27
    for tall in layers:
        columns = count + 4
        wide = (x1 - x0) / columns
        for k in range(columns):
            px = x0 + wide * (k + 0.5)
            c.solid(rounded(px - wide / 2 + 1, y + 1, px + wide / 2 - 1, y + tall - 1, 11), "#b9dc93", depth=10, width=1.8,
                    edge="#5d8a43")
            grains(px, y + tall / 2, wide * 0.27, tall * 0.38, max(int(tall / 13), 5))
        y += tall
    rows = max(round(spongy / 46), 1)
    for row in range(rows):
        for k in range(count):
            px = x0 + step * (k + 0.5 + 0.35 * (row % 2)) + rng.uniform(-5, 5)
            py = y + spongy * (row + 0.5) / rows + rng.uniform(-4, 4)
            if px + 21 > x1 or (row == rows - 1 and abs(px - (x0 + x1) / 2) < 34):
                continue
            c.solid(ellipse(px, py, 21, 17, rng.uniform(-40, 40)), "#c5e3a4", depth=9, width=1.8, edge="#5d8a43")
            grains(px, py, 12, 9, 4)
    for edge, sign in ((top, 1), (foot - 27, -1)):
        for k in range(count):
            left = x0 + step * k
            if sign == -1 and abs(left + step / 2 - (x0 + x1) / 2) < 30:
                continue
            c.solid(rounded(left + 0.5, edge, left + step - 0.5, edge + 27, 8), "#f0f3d8", depth=8, width=1.8,
                    edge="#94a067")
        c.line([(x0, edge if sign == 1 else edge + 27), (x1, edge if sign == 1 else edge + 27)], 4, "#d9bb58")
    for side in (-1, 1):
        px = (x0 + x1) / 2 + side * 15
        c.solid(ellipse(px, foot - 15, 11, 15, side * 12), "#7fb95c", depth=7, width=2, edge="#3f6f2c")
    return foot


def _fruit(c: Canvas, x: float, y: float) -> None:
    cx, cy = x + 296, y + 206
    c.solid(ellipse(cx, cy, 170, 160), "#d8452f", depth=22, shadow=6, edge="#8f2417", width=3)
    c.shape(ellipse(cx, cy, 152, 142), "#ee7a58", depth=8)
    for k in range(3):
        a = math.radians(120 * k - 90)
        cavity = smooth([(cx + 26 * math.cos(a - 0.9), cy + 26 * math.sin(a - 0.9)),
                         (cx + 104 * math.cos(a - 0.78), cy + 98 * math.sin(a - 0.78)),
                         (cx + 130 * math.cos(a - 0.3), cy + 121 * math.sin(a - 0.3)),
                         (cx + 130 * math.cos(a + 0.3), cy + 121 * math.sin(a + 0.3)),
                         (cx + 104 * math.cos(a + 0.78), cy + 98 * math.sin(a + 0.78)),
                         (cx + 26 * math.cos(a + 0.9), cy + 26 * math.sin(a + 0.9))], True)
        c.solid(cavity, "#f3b25a", depth=14, width=1.8, edge="#c2582f")
        for r, off in ((62, 0), (92, -0.42), (92, 0.42), (108, 0), (66, 0.55), (66, -0.55)):
            px, py = cx + r * math.cos(a + off), cy + 0.94 * r * math.sin(a + off)
            c.solid(ellipse(px, py, 14, 9, math.degrees(a + off)), "#fbe9b4", depth=6, width=1.8, edge="#b08a3c")


def _seed(c: Canvas, x: float, y: float) -> None:
    """A bean split open: coat, two seed leaves and the embryo's axis."""
    def at(points, size=1.0):
        return smooth(place(points, x + 296, y + 206, -8, size), True)
    outline = [(-188, 0), (-160, -84), (-60, -122), (60, -118), (164, -78), (190, 6), (150, 84), (62, 104),
               (0, 74), (-62, 104), (-150, 84)]
    c.solid(at(outline), "#8f4a34", depth=16, shadow=6, edge="#5a2a1c", width=3)
    c.solid(at(outline, 0.93), "#f0dfae", depth=34, width=2, edge="#b99a5a")
    c.line(at([(-150, 10), (-60, -40), (60, -40), (152, 8)])[:44], 3, "#cdb277")
    c.solid(at([(-6, 66), (-34, 40), (-30, 6), (-4, -8), (8, 14), (0, 36), (14, 60)]), "#f8f1cf", depth=12, width=2,
            edge="#a8894a")
    for turn in (-62, -30):
        c.solid(place(smooth([(0, 0), (22, -13), (60, 0), (22, 13)], True), x + 300, y + 200, turn), "#dfe8a6", depth=8,
                width=1.8, edge="#93a055")


def make_organ_sections(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for (x, y), part in zip(corners, spec.parts):
        if part == "leaf":
            leaf_section(c, x + 96, x + 540, y + 62, (108,), 104, 74)
        else:
            {"stem": lambda c, x, y: _dicot_stem(c, x + 300, y + 195), "fruit": _fruit, "seed": _seed}[part](c, x, y)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q75: the cells beside each other in a bundle ---------------------------

def _tall_cell(c: Canvas, x0: float, x1: float, y0: float, y1: float, wall: str, fill: str, thick: float = 9) -> None:
    c.solid(rounded(x0, y0, x1, y1, 16), wall, depth=10, shadow=3, width=2.4)
    c.shape(rounded(x0 + thick, y0 + thick, x1 - thick, y1 - thick, 10), fill, depth=16, light=0.3, shade=0.16)


def make_phloem_cells(spec) -> Path:
    """A vascular bundle cut lengthwise: one water vessel, then the cells of the phloem."""
    c = Canvas(1200, 900)
    top, foot = 40, 860
    x0, x1 = 170, 330                       # the vessel: open ends and hoops of thick wall
    c.solid(rounded(x0, top, x1, foot, 10), "#c06a4c", depth=14, shadow=4, edge="#74331f", width=3)
    c.shape(rounded(x0 + 12, top + 6, x1 - 12, foot - 6, 6), "#fdf4ec", depth=30, light=0.2, shade=0.25)
    for k in range(27):
        y = 62 + 29.6 * k
        hoop = smooth([(x0 + 10, y - 7), (x0 + 50, y + 7), (x1 - 50, y + 7), (x1 - 10, y - 7)], steps=8)
        c.tube(hoop, 8, "#cf7d5e", depth=5)
    for y in (300, 580):
        for side, a in ((x0 + 6, 1), (x1 - 6, -1)):
            c.solid([(side, y - 18), (side + a * 26, y), (side, y + 18)], "#a9543a", depth=6)
    for k in range(3):                      # flat cells of the cambium
        for row in range(6):
            _tall_cell(c, 352 + 31 * k, 380 + 31 * k, 40 + 138 * row, 172 + 138 * row, "#d9cf9a", "#f8f4dc", 4)
    for y0, y1 in ((40, 250), (258, 470), (478, 690), (698, 860)):
        _tall_cell(c, 470, 566, y0, y1, "#b9c79a", "#f4f8e6")
        rng = Random(y0)
        for k in range(9):
            px, py = 518 + rng.uniform(-24, 24), y0 + 30 + (y1 - y0 - 60) * k / 8
            c.solid(ellipse(px, py, 12, 9, rng.uniform(0, 180)), "#ffffff", depth=6, width=1.6, edge="#8f9bb0")
        c.solid(ellipse(534, (y0 + y1) / 2 + 12, 13, 15), "#b99ad0", depth=7, width=1.8)
    plates = (40, 318, 596, 860)
    for y0, y1 in zip(plates, plates[1:]):
        c.solid(rounded(588, y0, 740, y1, 8), "#86b29a", depth=10, shadow=3, edge="#3d6a53", width=2.4)
        c.shape(rounded(598, y0 + 10, 730, y1 - 10, 6), "#e8f5ee", depth=26, light=0.2, shade=0.18)
        for off in (-22, 4, 26):
            c.line(smooth([(664 + off, y0 + 30), (656 + off, (y0 + y1) / 2), (668 + off, y1 - 30)]), 3, "#a9cdbb", 0.9)
    for y in plates[1:-1]:                  # sieve plates with their pores
        for k in range(8):
            c.solid(rounded(600 + 16.4 * k, y - 10, 611 + 16.4 * k, y + 10, 3), "#4f8a6c", depth=4, width=1.2)
    for y0, y1 in ((46, 312), (324, 590), (602, 854)):
        _tall_cell(c, 746, 806, y0, y1, "#6f9fb5", "#cfe5ec", 7)
        middle = (y0 + y1) / 2
        c.solid(ellipse(776, middle, 17, 30), "#8c6bb8", depth=10, width=2)
        for k in (-94, -66, 52, 80, 104):
            c.solid(ellipse(770 + 12 * (k % 3 - 1), middle + k, 8, 13, 20 * (k % 4)), "#d9764a", depth=5, width=1.3)
    for k in range(3):                      # fibres outside the phloem
        _tall_cell(c, 836 + 40 * k, 872 + 40 * k, 40, 860, "#c39a5e", "#fbf3df", 12)
    places = {"vessel": ((250, 470), (74, 470)), "parenchyma": ((500, 172), (404, 76)),
              "sieve_tube": ((664, 420), (1100, 330)), "companion": ((776, 700), (1100, 640))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)
