"""Plant movement, hormone, structure and reproduction plates, drawn with the illustration kit.

The specs are in ``otk.sets._support.plant_diagrams``. Every picture is original.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from .body_pictures import LEAF, STEM, _leaf
from .illustration import Canvas, Point, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

FLOW = "#54606e"
SOIL = "#7a5640"
ROOT = "#f0dfb4"
XYLEM, PHLOEM = "#cf4a45", "#3f78bd"


def _soil(c: Canvas, x0: float, y0: float, x1: float, y1: float, seed: int, r: float = 22) -> None:
    c.solid(rounded(x0, y0, x1, y1, r), SOIL, depth=16, edge="#573a29")
    rng = Random(seed)
    for _ in range(int((x1 - x0) * (y1 - y0) / 1500)):
        x, y = rng.uniform(x0 + 14, x1 - 14), rng.uniform(y0 + 14, y1 - 12)
        c.shape(ellipse(x, y, rng.uniform(3, 7), rng.uniform(3, 5)),
                rng.choice(("#94705a", "#5f4130")), depth=3)


# ---- Q31: movements ---------------------------------------------------------

def _sun(c: Canvas, x: float, y: float, radius: float) -> None:
    for k in range(12):
        a = math.pi * k / 6
        c.line([(x + math.cos(a) * radius * 1.28, y + math.sin(a) * radius * 1.28),
                (x + math.cos(a) * radius * 1.66, y + math.sin(a) * radius * 1.66)], 6, "#f0a92e")
    c.solid(ellipse(x, y, radius, radius), "#f8c94d", depth=radius * 0.7, edge="#d18a1c")


def _shoot_panel(c: Canvas, x: float, y: float) -> None:
    _soil(c, x + 12, y + 314, x + 564, y + 380, 1)
    _sun(c, x + 496, y + 92, 34)
    for dy in (0, 44):
        c.arrow([(x + 440, y + 106 + dy), (x + 372, y + 124 + dy)], 5, "#e39a1f", 20)
    c.tube(smooth([(x + 176, y + 326), (x + 172, y + 250), (x + 186, y + 176), (x + 244, y + 118),
                   (x + 306, y + 98)]), 17, STEM, depth=11)
    _leaf(c, x + 176, y + 214, 112, 50, 190)
    _leaf(c, x + 180, y + 200, 104, 48, 22)
    _leaf(c, x + 300, y + 100, 76, 36, -52)
    _leaf(c, x + 300, y + 100, 76, 36, 26)


def _bean(c: Canvas, x: float, y: float) -> None:
    c.solid(smooth([(x - 62, y - 8), (x - 34, y - 38), (x + 22, y - 38), (x + 58, y - 8),
                    (x + 46, y + 26), (x + 6, y + 20), (x - 36, y + 28)], True),
            "#b5673f", depth=22, shadow=3)


def _root_panel(c: Canvas, x: float, y: float) -> None:
    _soil(c, x + 12, y + 104, x + 564, y + 380, 2)
    c.tube(smooth([(x + 196, y + 170), (x + 178, y + 140), (x + 172, y + 96), (x + 176, y + 48)]),
           15, "#b9d383", depth=10)
    _leaf(c, x + 176, y + 56, 74, 34, -24)
    _leaf(c, x + 176, y + 56, 70, 32, 204)
    path = smooth([(x + 262, y + 176), (x + 326, y + 172), (x + 376, y + 194), (x + 398, y + 246),
                   (x + 400, y + 344)])
    for k in range(18, 40, 3):          # root hairs behind the growing tip
        px, py = path[k]
        for side in (-1, 1):
            c.line([(px, py), (px + side * 20, py + 4 - side * 6)], 2, ROOT, 0.9)
    c.tube(path, 16, ROOT, depth=11)
    _bean(c, x + 218, y + 174)
    c.arrow([(x + 494, y + 196), (x + 494, y + 330)], 7, "#ffffff", 28)
    c.text(x + 526, y + 260, "g", 30, "#ffffff", italic=True)


def _tendril_panel(c: Canvas, x: float, y: float) -> None:
    _soil(c, x + 12, y + 336, x + 564, y + 380, 3)
    c.tube(smooth([(x + 128, y + 344), (x + 136, y + 250), (x + 122, y + 160), (x + 134, y + 72)]),
           17, STEM, depth=11)
    _leaf(c, x + 126, y + 250, 116, 60, 14)
    _leaf(c, x + 128, y + 132, 100, 52, 196)
    _leaf(c, x + 134, y + 76, 74, 38, -60)
    tendril = "#93c266"
    c.tube(smooth([(x + 128, y + 172), (x + 200, y + 142), (x + 280, y + 176), (x + 350, y + 236),
                   (x + 398, y + 268)]), 8, tendril, depth=5)
    c.solid(rounded(x + 392, y + 26, x + 426, y + 352, 8), "#a9764c", depth=16, shadow=4)
    for k in range(6):                  # each turn crosses in front, rising to the right
        top = y + 252 - 34 * k
        c.tube(smooth([(x + 384, top + 14), (x + 392, top + 17), (x + 410, top + 6),
                       (x + 428, top - 8), (x + 434, top - 14)]), 9, tendril, depth=6)


def _mimosa_leaf(c: Canvas, x: float, y: float, angle: float, folded: bool) -> None:
    """One leaf from its pulvinus: a stalk with paired leaflets, spread or shut."""
    length = 156
    c.tube(place([(0, 0), (length, 0)], x, y, angle), 6, "#8a6a4a", depth=4)
    for k in range(9):
        at = 32 + 14.5 * k
        for side in (-1, 1):
            lean = side * (16 if folded else 72)
            foot = place([(at, side * 2)], x, y, angle)[0]
            c.solid(place(ellipse(23, 0, 23, 6.5 if not folded else 5), *foot, angle + lean),
                    LEAF, depth=6, width=1.3)
    c.solid(ellipse(x, y, 10, 9), "#c98a5e", depth=6, width=1.6)


def _mimosa_panel(c: Canvas, x: float, y: float) -> None:
    for at, folded in ((92, False), (374, True)):
        c.tube([(x + at, y + 372), (x + at, y + 74)], 12, "#8a9a4e", depth=8)
        for foot, angle in ((126, -26), (226, -14)):
            _mimosa_leaf(c, x + at + 4, y + foot, 52 if folded else angle, folded)
    c.arrow([(x + 296, y + 250), (x + 352, y + 250)], 8, FLOW, 30)
    c.text(x + 322, y + 212, "touch", 24)


def make_plant_movements(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    draw = {"shoot": _shoot_panel, "root": _root_panel, "tendril": _tendril_panel,
            "mimosa": _mimosa_panel}
    for corner, part in zip(corners, spec.parts):
        draw[part](c, *corner)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q32: where hormones are made and go ------------------------------------

ROUTE_BADGES = {"auxin": (492, 64), "cytokinin": (764, 846), "ethylene": (1010, 250),
                "abscisic_acid": (172, 304)}


def _guard_pair(c: Canvas, x: float, y: float, size: float, opened: bool) -> None:
    """A pore seen from above between its two guard cells."""
    gap, bow = (34, 86) if opened else (3, 52)
    if opened:
        c.solid(place(smooth([(0, -92), (gap, 0), (0, 92), (-gap, 0)], True), x, y, 0, size),
                "#2f4637", depth=10 * size, edge="#24382c")
    for side in (-1, 1):
        cell = smooth([(0, -132), (side * bow * 0.72, -112), (side * (bow + 22), -40),
                       (side * (bow + 22), 40), (side * bow * 0.72, 112), (0, 132),
                       (side * gap * 0.5, 84), (side * gap, 0), (side * gap * 0.5, -84)], True)
        c.solid(place(cell, x, y, 0, size), "#8cc26a", depth=24 * size, edge="#4c7a35",
                width=2.6 * size)
        wall = smooth([(side * gap * 0.55, -80), (side * (gap + 4), 0), (side * gap * 0.55, 80)])
        c.line(place(wall, x, y, 0, size), 8 * size, "#4c7a35")
        middle = (gap + bow + 22) / 2
        for k, dy in enumerate((-82, -52, 48, 80)):
            dx = middle * (0.80 if abs(dy) > 70 else 1.0) + (-6, 6)[k % 2]
            c.solid(place(ellipse(side * dx, dy, 9, 7), x, y, 0, size), "#3f8a3a",
                    depth=5 * size, width=1.2)
        c.solid(place(ellipse(side * middle, 0, 13, 17), x, y, 0, size), "#c9b4dd",
                depth=8 * size, width=1.6)


def make_hormone_routes(spec) -> Path:
    """One plant with the four hormones' paths, each shown by a numbered arrow."""
    c = Canvas(1200, 920)
    _soil(c, 14, 640, 1186, 904, 4)
    for end_x, end_y in ((600, 876), (520, 846), (680, 850), (470, 758), (736, 762)):
        path = smooth([(600, 632), (600 + (end_x - 600) * 0.28, 632 + (end_y - 632) * 0.42),
                       (600 + (end_x - 600) * 0.78, 632 + (end_y - 632) * 0.74), (end_x, end_y)])
        c.tube(path, 12, ROOT, depth=8)
        for at in (12, 20, 28, 35):
            x, y = path[at]
            for lobe in (-1, 1):
                c.line(smooth([(x, y), (x + lobe * 16, y + 10), (x + lobe * 27, y + 27)], steps=5),
                       3, ROOT)
    c.tube(smooth([(600, 650), (604, 480), (597, 300), (600, 118)]), 26, STEM, depth=17)
    c.tube(smooth([(602, 330), (680, 304), (756, 300)]), 12, STEM, depth=8)
    for x, y, length, width, angle in ((604, 520, 236, 104, -16), (600, 250, 172, 76, -36),
                                       (598, 214, 176, 78, 206), (600, 122, 100, 44, -66),
                                       (600, 122, 100, 44, 246)):
        _leaf(c, x, y, length, width, angle)
    _leaf(c, 598, 420, 236, 92, 152, "#a9a94a")       # a leaf short of water
    # Ripe fruit giving off gas towards a green one.
    c.solid(blob(790, 330, 62, 60, 0.03, 3), "#e2703a", depth=40, shadow=5)
    c.line(smooth([(766, 284), (782, 276), (800, 284)]), 6, "#5f7f2e")
    for k, (tx, ty) in enumerate(((1008, 330), (980, 400), (962, 262))):
        start = (866, 330 + (0, 26, -26)[k])
        bend = ((start[0] + tx) / 2, (start[1] + ty) / 2 - 12)
        c.arrow(smooth([start, bend, (tx, ty)]), 6, "#b06a1e", 24)
    c.solid(blob(1090, 340, 50, 48, 0.03, 4), "#9cbc4f", depth=32, shadow=5)
    # Down from the shoot tip, and up from the root tip.
    for points, colour in (([(562, 96), (552, 300), (558, 600)], "#7a4fa3"),
                           ([(700, 862), (656, 730), (640, 560), (640, 384)], "#2f7fa8")):
        c.line(smooth(points), 13, "#ffffff", 0.85)
        c.arrow(smooth(points), 7, colour, 28)
    # The leaf's pores, enlarged.
    c.line([(420, 508), (250, 520)], 3, FLOW)
    c.line([(420, 508), (212, 366)], 3, FLOW)
    c.solid(ellipse(172, 462, 118, 118), "#d7e8bf", depth=8, shadow=6, edge="#54606e", width=4)
    _guard_pair(c, 172, 462, 0.72, False)
    for side in (-1, 1):
        c.arrow([(172 + side * 104, 462), (172 + side * 62, 462)], 6, "#b3383f", 22)
    for part, at in ROUTE_BADGES.items():
        c.badge(*at, str(spec.parts.index(part) + 1))
    return c.save(spec.asset_id)


# ---- Q33: stomata -----------------------------------------------------------

def make_stoma_change(spec) -> Path:
    c = Canvas(1200, 640)
    states = [width > 0 for width in spec.widths()]
    for x, opened in zip((290, 910), states):
        c.solid(rounded(x - 266, 24, x + 266, 616, 30), "#dcebc6", depth=0, edge="#9fb98a")
        rng = Random(33)
        cells = [(-200, -190, 120, 90), (-20, -236, 130, 60), (180, -190, 120, 92),
                 (-206, 10, 74, 126), (206, 0, 74, 130), (-184, 208, 118, 84), (10, 238, 124, 58),
                 (190, 204, 118, 88)]
        for k, (dx, dy, rx, ry) in enumerate(cells):
            shape = blob(x + dx * 0.97, 320 + dy, rx * 0.84, ry * 0.94, 0.12, 40 + k)
            shape = [(min(max(px, x - 256), x + 256), min(max(py, 34), 606)) for px, py in shape]
            c.solid(shape, "#eef6de", depth=20, edge="#9fb98a", width=2)
            c.solid(ellipse(x + dx * 0.9 + rng.uniform(-14, 14), 320 + dy * 0.98, 13, 11),
                    "#c9b4dd", depth=7, width=1.4)
        _guard_pair(c, x, 320, 1.36, opened)
    c.solid(ellipse(600, 320, 58, 58), "#ffffff", depth=0, shadow=4, edge="#9aa7b4")
    c.arrow([(562, 320), (640, 320)], 11, FLOW, 42)
    return c.save(spec.asset_id)


# ---- Q35: the life cycle ----------------------------------------------------

CYCLE_CENTRE, CYCLE_RADII = (600, 465), (400, 330)
CYCLE_ANGLES = {"sporophyte": -90, "spores": -18, "gametophyte": 54, "gametes": 126, "zygote": 198}


def _ring(angle: float) -> Point:
    a = math.radians(angle)
    return (CYCLE_CENTRE[0] + CYCLE_RADII[0] * math.cos(a),
            CYCLE_CENTRE[1] + CYCLE_RADII[1] * math.sin(a))


def _little_plant(c: Canvas, x: float, y: float) -> None:
    c.tube(smooth([(x, y + 92), (x + 4, y + 30), (x, y - 40)]), 12, STEM, depth=8)
    _leaf(c, x + 2, y + 56, 88, 38, -24)
    _leaf(c, x, y + 34, 88, 38, 204)
    for k in range(6):
        c.solid(place(ellipse(27, 0, 22, 15), x, y - 50, 60 * k + 30), "#f08fb0", depth=10,
                width=1.6)
    c.solid(ellipse(x, y - 50, 14, 14), "#f8c94d", depth=9)


def _spores(c: Canvas, x: float, y: float) -> None:
    for dx, dy in ((-29, -27), (29, -27), (-29, 27), (29, 27)):
        c.solid(ellipse(x + dx, y + dy, 32, 30), "#f2d27a", depth=18, shadow=3, edge="#a9822c")
        c.solid(ellipse(x + dx, y + dy, 11, 11), "#7f5aa6", depth=7, width=1.4)


def _gametophytes(c: Canvas, x: float, y: float) -> None:
    c.solid(ellipse(x - 58, y, 46, 46), "#f2c14f", depth=24, shadow=3, edge="#a9822c", width=5)
    c.solid(ellipse(x - 72, y - 8, 14, 14), "#7f5aa6", depth=8, width=1.4)
    c.solid(ellipse(x - 42, y + 12, 17, 10, 30), "#c08fd0", depth=7, width=1.4)
    c.solid(ellipse(x + 56, y, 44, 76), "#dff0f3", depth=20, shadow=3, edge="#5b8f9c")
    for dx, dy in ((-16, -48), (2, -56), (20, -48), (-8, 0), (10, 0), (-16, 46), (18, 46), (1, 54)):
        c.solid(ellipse(x + 57 + dx, y + dy, 8, 8), "#7f5aa6", depth=5, width=1.2)


def _gametes(c: Canvas, x: float, y: float) -> None:
    c.solid(ellipse(x + 44, y, 50, 50), "#dff0f3", depth=26, shadow=3, edge="#5b8f9c")
    c.solid(ellipse(x + 44, y, 19, 19), "#7f5aa6", depth=11, width=1.6)
    for dy in (-30, 30):
        c.solid(ellipse(x - 66, y + dy, 32, 17, dy * 0.4), "#f2c14f", depth=12, shadow=2,
                edge="#a9822c")
        c.solid(ellipse(x - 66, y + dy, 12, 10), "#7f5aa6", depth=6, width=1.2)


def _zygote(c: Canvas, x: float, y: float) -> None:
    c.solid(ellipse(x, y, 58, 58), "#cfe6b0", depth=30, shadow=3, edge="#6f8f45", width=3)
    c.solid(ellipse(x, y, 24, 24), "#7f5aa6", depth=14)


def make_life_cycle(spec) -> Path:
    c = Canvas(1200, 910)
    order = tuple(CYCLE_ANGLES)
    for k, name in enumerate(order):
        start = CYCLE_ANGLES[name]
        path = [_ring(start + 22 + t) for t in range(0, 27, 2)]
        c.arrow(path, 9, FLOW if k < 4 else "#a9b3bd", 36)
    draw = {"sporophyte": _little_plant, "spores": _spores, "gametophyte": _gametophytes,
            "gametes": _gametes, "zygote": _zygote}
    captions = {"sporophyte": 122, "spores": 92, "gametophyte": 108, "gametes": 84, "zygote": 90}
    for name in order:
        x, y = _ring(CYCLE_ANGLES[name])
        if name == "sporophyte":
            y -= 10
        draw[name](c, x, y)
        c.text(x, y + captions[name], name.capitalize(), 30)
    for part, k in zip(("meiosis", "growth", "gametes", "fertilisation"), range(4)):
        x, y = _ring(CYCLE_ANGLES[order[k]] + 36)
        dx, dy = CYCLE_CENTRE[0] - x, CYCLE_CENTRE[1] - y
        reach = math.hypot(dx, dy)
        c.badge(x + dx / reach * 62, y + dy / reach * 62, str(spec.parts.index(part) + 1), 31)
    return c.save(spec.asset_id)


# ---- Q36: wood and bark -----------------------------------------------------

WOOD_PLACES = {"phloem": ((301, 266), (70, 160)), "cambium": ((285, 377), (70, 330)),
               "sapwood": ((346, 471), (70, 500)), "heartwood": ((470, 500), (70, 680))}


def make_wood_section(spec) -> Path:
    """A cut log, its end showing the bark, the thin growing layer and two kinds of wood."""
    c = Canvas(1200, 860)
    x, y, rx, ry = 560, 430, 340, 372
    body = ([(x, y - ry + 12), (x + 360, y - ry + 14)]
            + [(x + 360 + 170 * math.cos(math.radians(a)), y + (ry - 14) * math.sin(math.radians(a)))
               for a in range(-88, 89, 4)] + [(x + 360, y + ry - 14), (x, y + ry - 12)])
    c.solid(body, "#7b5a43", depth=60, shadow=10, edge="#4a3325")
    rng = Random(36)
    for k in range(120):                # furrows of the bark
        a = rng.uniform(-80, 80)
        px = x + rng.uniform(170, 470)
        py = y + (ry - 10) * math.sin(math.radians(a))
        reach = rng.uniform(26, 70)
        if px + reach < x + 344 + 170 * math.cos(math.radians(a)) and (
                px > x + rx * math.cos(math.radians(a)) + 14):
            c.line(smooth([(px, py), (px + reach / 2, py + rng.uniform(-6, 6)), (px + reach, py)],
                          steps=4), rng.uniform(3, 6), rng.choice(("#5a3f2e", "#98755b")), 0.8)
    c.solid(blob(x, y, rx, ry, 0.012, 7, 40), "#6b4a35", depth=12, edge="#3f2a1d", width=3)
    layers = ((0.925, "#c98a5c"), (0.835, "#7fb04d"), (0.808, "#f0d9a8"), (0.475, "#a9683a"))
    for share, colour in layers:
        c.shape(ellipse(x, y, rx * share, ry * share), colour, depth=6, light=0.2, shade=0.18)
    for share in (0.905, 0.88, 0.857):  # phloem in short rows
        c.line(ellipse(x, y, rx * share, ry * share), 2, "#a66a40", 0.8)
    for k in range(1, 15):              # year rings, a little uneven
        share = 0.055 * k
        dark = share < 0.475
        ring = blob(x, y, rx * share, ry * share, 0.008, 60 + k, 24)
        c.outline(ring, 2.4 if k % 3 else 3.6, "#7a4522" if dark else "#c79f60", 0.85)
    for k in range(54):                 # rays
        a = 2 * math.pi * k / 54 + rng.uniform(-0.03, 0.03)
        inner = rng.uniform(0.10, 0.6)
        c.line([(x + rx * inner * math.cos(a), y + ry * inner * math.sin(a)),
                (x + rx * 0.80 * math.cos(a), y + ry * 0.80 * math.sin(a))], 1.4, "#b88a50", 0.6)
    c.solid(ellipse(x, y, 11, 12), "#5a3018", depth=6)
    for i, part in enumerate(spec.parts):
        c.label(*WOOD_PLACES[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q37: sections of roots and stems ---------------------------------------

def _tissue(c: Canvas, x: float, y: float, inner: float, outer: float, size: float, seed: int,
            colour: str = "#b9c79a") -> None:
    """Rings of thin-walled cells between two radii."""
    rng = Random(seed)
    r = inner + size
    while r < outer - size * 0.6:
        n = int(2 * math.pi * r / (size * 2.05))
        turn = rng.uniform(0, 1)
        for k in range(n):
            a = 2 * math.pi * (k + turn) / n
            c.outline(ellipse(x + r * math.cos(a), y + r * math.sin(a), size, size)[::10], 1.1, colour)
        r += size * 1.9


def _skin(c: Canvas, x: float, y: float, r: float, colour: str, hairs: bool) -> None:
    if hairs:
        for k in range(44):
            a = 2 * math.pi * k / 44
            c.line([(x + r * math.cos(a), y + r * math.sin(a)),
                    (x + (r + 15 + 5 * (k % 3)) * math.cos(a + 0.03),
                     y + (r + 15 + 5 * (k % 3)) * math.sin(a + 0.03))], 3, "#d9c48c")
    c.solid(ellipse(x, y, r, r), colour, depth=12, shadow=4, edge=mix(colour, "#40351c", 0.5), width=4)


def _vessel_cell(c: Canvas, x: float, y: float, r: float, colour: str) -> None:
    c.solid(ellipse(x, y, r, r), mix(colour, "#ffffff", 0.35), depth=r * 0.5, edge=colour,
            width=max(1.6, r * 0.22))


def _dicot_root(c: Canvas, x: float, y: float) -> None:
    _skin(c, x, y, 160, "#f6ecd0", True)
    _tissue(c, x, y, 74, 156, 9, 1, "#d3c08c")
    c.solid(ellipse(x, y, 74, 74), "#fbf4e0", depth=6, edge="#c48a3a", width=6)
    for arm in range(4):
        a = math.pi / 2 * arm
        for r, size in ((22, 13), (41, 9.5), (56, 6.5)):
            for side in ((-1, 1) if r == 22 else (0,)):
                turn = a + side * 0.36
                _vessel_cell(c, x + r * math.cos(turn), y + r * math.sin(turn), size, XYLEM)
        b = a + math.pi / 4
        for r, turn in ((46, -0.2), (46, 0.2), (56, 0)):
            _vessel_cell(c, x + r * math.cos(b + turn), y + r * math.sin(b + turn), 7, PHLOEM)
    _vessel_cell(c, x, y, 14, XYLEM)


def _monocot_root(c: Canvas, x: float, y: float) -> None:
    _skin(c, x, y, 160, "#f6ecd0", True)
    _tissue(c, x, y, 104, 156, 8.5, 2, "#d3c08c")
    c.solid(ellipse(x, y, 104, 104), "#fbf4e0", depth=6, edge="#c48a3a", width=6)
    _tissue(c, x, y, -8, 58, 8.5, 3, "#d3c08c")
    for k in range(14):
        a = 2 * math.pi * k / 14
        _vessel_cell(c, x + 70 * math.cos(a), y + 70 * math.sin(a), 10.5, XYLEM)
        _vessel_cell(c, x + 88 * math.cos(a), y + 88 * math.sin(a), 6, XYLEM)
        b = a + math.pi / 14
        _vessel_cell(c, x + 88 * math.cos(b), y + 88 * math.sin(b), 6.5, PHLOEM)


def _dicot_stem(c: Canvas, x: float, y: float) -> None:
    _skin(c, x, y, 168, "#d5e6b4", False)
    _tissue(c, x, y, 138, 166, 7, 4, "#9fb878")
    _tissue(c, x, y, -10, 72, 11, 5, "#a9bf84")
    for k in range(10):
        a = 36 * k
        local = lambda points: place(points, x, y, a)  # noqa: E731
        c.solid(local(smooth([(78, 0), (92, -17), (118, -22), (142, -16), (148, 0), (142, 16),
                              (118, 22), (92, 17)], True)), "#f6f9e8", depth=5, edge="#8fa866",
                width=1.6)
        for px, py, r in ((88, 0, 6), (99, -8, 6.5), (99, 8, 6.5), (111, 0, 7), (111, -14, 5.5),
                          (111, 14, 5.5)):
            _vessel_cell(c, *local([(px, py)])[0], r, XYLEM)
        c.line(local([(122, -20), (122, 20)]), 3.4, "#5f9a3c")
        for px, py in ((131, -11), (131, 0), (131, 11), (140, -5), (140, 6)):
            _vessel_cell(c, *local([(px, py)])[0], 4.8, PHLOEM)


def _monocot_stem(c: Canvas, x: float, y: float) -> None:
    _skin(c, x, y, 168, "#d5e6b4", False)
    _tissue(c, x, y, -10, 164, 9, 6, "#b3c98d")
    for ring, count, size in ((0, 1, 1.0), (52, 6, 1.0), (96, 12, 0.9), (138, 22, 0.72)):
        for k in range(count):
            a = 360 * (k + (0.5 if ring == 96 else 0.15)) / count
            r = ring + (6 if k % 2 else -5) * (ring > 0)
            foot = place([(r, 0)], x, y, a)[0]
            local = lambda points: place(points, *foot, a, size)  # noqa: E731
            c.solid(local(ellipse(0, 0, 21, 17)), "#f6f9e8", depth=4, edge="#6f8f45", width=2)
            for px, py, s in ((-2, -8, 5.6), (-2, 8, 5.6), (-13, 0, 4.6)):
                _vessel_cell(c, *local([(px, py)])[0], s * size, XYLEM)
            for px, py in ((10, -4), (10, 5), (3, 0)):
                _vessel_cell(c, *local([(px, py)])[0], 3.8 * size, PHLOEM)


def make_plant_sections(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    draw = {"dicot_root": _dicot_root, "monocot_root": _monocot_root, "dicot_stem": _dicot_stem,
            "monocot_stem": _monocot_stem}
    for (x, y), part in zip(corners, spec.parts):
        draw[part](c, x + 300, y + 195)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q38: the embryo sac ----------------------------------------------------

SAC_PLACES = {"synergid": ((436, 366), (300, 60)), "egg": ((534, 424), (560, 800)),
              "polar": ((652, 408), (720, 60)), "antipodal": ((850, 474), (940, 800))}


def make_embryo_sac(spec) -> Path:
    """An ovule cut lengthways, its opening to the left where a pollen tube arrives."""
    c = Canvas(1200, 860)
    c.tube(smooth([(990, 560), (1062, 634), (1096, 720), (1104, 790)]), 74, "#a9cf7c", depth=34)
    outer = smooth([(258, 398), (300, 270), (450, 160), (680, 122), (900, 180), (1040, 330),
                    (1050, 510), (930, 650), (700, 720), (460, 680), (310, 570), (258, 450)])
    c.solid(outer + [(330, 442), (330, 406)], "#a9cf7c", depth=34, shadow=8, edge="#5f8a3a")
    inner = smooth([(300, 402), (350, 300), (480, 216), (680, 182), (870, 228), (980, 350),
                    (986, 498), (886, 604), (690, 660), (490, 626), (360, 545), (300, 446)])
    c.solid(inner + [(350, 438), (350, 410)], "#c9e3a4", depth=22, edge="#6f9a48")
    c.solid(ellipse(662, 420, 300, 212), "#e9f2cf", depth=22, edge="#8fac62")
    for k in range(64):                 # nucellus cells between the coat and the sac
        a = 2 * math.pi * k / 64
        c.outline(ellipse(662 + 280 * math.cos(a), 420 + 192 * math.sin(a), 13, 12)[::10], 1.4,
                  "#a9c07c", 0.9)
    c.solid(ellipse(650, 420, 256, 160), "#f3fafb", depth=30, edge="#5b8f9c", width=3.4)
    c.shape(ellipse(660, 420, 116, 96), "#dbeef2", depth=22)

    def cell(points, colour, nucleus):
        c.solid(smooth(points, True), colour, depth=18, shadow=2, edge="#5b7f8c")
        c.solid(ellipse(*nucleus, 15, 15), "#7f5aa6", depth=9, width=1.5)
    cell([(410, 400), (416, 350), (470, 320), (520, 342), (506, 392), (450, 410)], "#f7d9a0", (462, 362))
    cell([(410, 440), (416, 492), (470, 522), (520, 500), (506, 448), (450, 430)], "#f7d9a0", (462, 486))
    cell([(404, 420), (440, 396), (510, 390), (552, 420), (510, 452), (440, 446)], "#f4a9a0", (516, 420))
    for x, y in ((652, 408), (686, 432)):
        c.solid(ellipse(x, y, 21, 21), "#7f5aa6", depth=13, shadow=2)
    for y, x in ((346, 838), (420, 866), (494, 838)):
        cell([(x - 34, y - 26), (x + 14, y - 34), (x + 34, y), (x + 14, y + 34), (x - 34, y + 26)],
             "#bcdcc6", (x, y))
    # The pollen tube with its two sperm.
    tube = smooth([(46, 470), (120, 452), (200, 424), (330, 424)])
    c.tube(tube, 38, "#f2c14f", depth=17, shadow=3)
    for k in (18, 26):
        c.solid(ellipse(*tube[k], 15, 9, -12), "#7f5aa6", depth=7, width=1.4)
    for i, part in enumerate(spec.parts):
        c.label(*SAC_PLACES[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q39: a fruit and its seed ----------------------------------------------

FRUIT_PLACES = {"pericarp": ((330, 330), (70, 250)), "seed_coat": ((473, 520), (70, 560)),
                "endosperm": ((668, 350), (1130, 250)), "embryo": ((622, 545), (1130, 560))}


def make_fruit_section(spec) -> Path:
    """A fleshy fruit cut through its single seed."""
    c = Canvas(1200, 860)
    c.tube([(600, 24), (600, 130)], 30, "#7d6a3c", depth=18)
    c.solid(smooth([(600, 128), (760, 96), (930, 170), (1010, 350), (985, 560), (850, 750),
                    (600, 822), (350, 750), (215, 560), (190, 350), (270, 170), (440, 96)], True),
            "#e2703a", depth=44, shadow=12, edge="#a3431b", width=3)
    c.shape(smooth([(600, 150), (752, 120), (908, 190), (982, 356), (958, 550), (832, 728),
                    (600, 796), (368, 728), (242, 550), (218, 356), (292, 190), (448, 120)], True),
            "#f6a95c", depth=40, light=0.4, shade=0.2)
    for k in range(40):                 # fibres of the flesh
        a = 2 * math.pi * k / 40
        c.line([(600 + 236 * math.cos(a), 455 + 270 * math.sin(a)),
                (600 + 330 * math.cos(a), 455 + 306 * math.sin(a))], 3, "#fbc98c", 0.55)
    for side in (-1, 1):
        for lift, reach in ((34, 176), (4, 118)):
            c.solid(smooth([(600, 116), (600 + side * reach * 0.5, 92 - lift * 0.6),
                            (600 + side * reach, 108 - lift * 0.4), (600 + side * reach * 0.6, 142),
                            (600, 146)], True), "#6d9440", depth=14, shadow=3)
    seed = [(600, 216), (690, 262), (736, 400), (728, 560), (668, 690), (600, 722), (532, 690),
            (472, 560), (464, 400), (510, 262)]
    c.solid(smooth(seed, True), "#7a4526", depth=18, shadow=6, edge="#46230f", width=3)
    c.solid(smooth([(600 + (px - 600) * 0.86, 468 + (py - 468) * 0.905) for px, py in seed], True),
            "#eef0e2", depth=30, edge="#a9a88c")
    leaf = "#a9cf7c"
    for side in (-1, 1):
        c.solid(smooth([(600 + side * 3, 526), (600 + side * 34, 470), (600 + side * 40, 390),
                        (600 + side * 12, 324), (600 + side * 3, 400)], True), leaf, depth=14,
                shadow=2, edge="#5f8a3a")
    c.solid(smooth([(578, 520), (600, 508), (622, 520), (620, 600), (600, 664), (580, 600)], True),
            "#c9e3a4", depth=16, shadow=2, edge="#5f8a3a")
    for i, part in enumerate(spec.parts):
        c.label(*FRUIT_PLACES[part], str(i + 1))
    return c.save(spec.asset_id)
