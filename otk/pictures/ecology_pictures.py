"""Species-pair, age-structure, growth-curve, water-cycle and pyramid plates.

Drawn with the illustration kit from ``otk.sets._support.ecology_diagrams``. Every picture
is original.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from otk.sets._support.ecology_diagrams import AGE_GROUPS, CAPACITY, GROWTH_POINTS, PYRAMIDS, population

from .body_pictures import _leaf
from .illustration import INK, Canvas, Point, blob, ellipse, mix, place, rounded, smooth
from .plant_pictures import _sun
from .process_pictures import _letters, _panels
from .transport_pictures import _way

SOIL = "#8a6245"
STEM = "#6f9f4a"


# ---- Q96: two species living together ---------------------------------------

def _ground(c: Canvas, x: float, y: float, top: float) -> None:
    c.solid(rounded(x + 12, y + top, x + 564, y + 380, 16), SOIL, depth=14, edge="#5e3f2a", width=2)
    rng = Random(int(top))
    for _ in range(46):
        c.shape(ellipse(x + rng.uniform(28, 548), y + rng.uniform(top + 14, 368), rng.uniform(2, 5), rng.uniform(2, 4)),
                rng.choice(("#6d4a32", "#a77f5e")), depth=2)


def _nodules(c: Canvas, x: float, y: float) -> None:
    _ground(c, x, y, 150)
    cx = x + 300
    c.tube(smooth([(cx, y + 160), (cx - 3, y + 124), (cx + 2, y + 86)]), 13, STEM, depth=8)
    for px, py, side in ((cx, y + 142, -1), (cx, y + 118, 1), (cx, y + 88, -1)):
        tip = (px + side * 64, py - 24)
        c.tube(smooth([(px, py), (px + side * 32, py - 18), tip]), 6, STEM, depth=4)
        for turn in (-62, 0, 62):
            _leaf(c, *tip, 50, 30, (0 if side > 0 else 180) + turn - side * 12)
    roots = [[(0, 146), (4, 220), (-6, 300), (2, 364)], [(0, 176), (-60, 214), (-120, 232), (-196, 280)],
             [(2, 186), (64, 218), (130, 226), (204, 262)], [(-2, 250), (-50, 290), (-96, 336)], [(0, 258), (54, 298), (110, 342)]]
    paths = [smooth([(cx + dx, y + dy) for dx, dy in root]) for root in roots]
    for k, path in enumerate(paths):
        c.tube(path, 13 if k == 0 else 9, "#efdcb4", depth=6)
    for k, path in enumerate(paths):
        for j in range(12 if k else 20, len(path) - 2, 9):
            px, py = path[j]
            side = 1 if j % 2 else -1
            c.solid(ellipse(px + side * 6, py + side * 11, 14, 12.5), "#e58b86", depth=10, width=2, edge="#9a4744")


def _orchid(c: Canvas, x: float, y: float) -> None:
    before = c.pixels.copy()
    c.solid(smooth([(x + 176, y - 40), (x + 182, y + 120), (x + 170, y + 260), (x + 158, y + 440), (x + 322, y + 440), (x + 306, y + 260),
                    (x + 296, y + 120), (x + 302, y - 40)], True), "#8f6a4a", depth=40, width=3)
    rng = Random(9)
    for _ in range(46):
        px, py = x + rng.uniform(184, 292), y + rng.uniform(4, 360)
        c.line(smooth([(px, py), (px + rng.uniform(-5, 5), py + 16), (px + rng.uniform(-3, 3), py + 34)]), 3, "#674932", 0.75)
    c.restore(before, [(x, y - 140), (x + 580, y - 140), (x + 580, y + 2), (x, y + 2)])
    c.restore(before, [(x, y + 390), (x + 580, y + 390), (x + 580, y + 540), (x, y + 540)])
    hub = (x + 292, y + 226)
    for points in ([(0, 0), (-40, 18), (-88, 10), (-116, 28)], [(0, 4), (-30, 48), (-74, 62), (-98, 104)],
                   [(4, 6), (2, 60), (-16, 100), (-10, 142)], [(0, -4), (-46, -20), (-92, -36)]):
        c.tube(smooth([(hub[0] + dx, hub[1] + dy) for dx, dy in points]), 8, "#dfe3cf", depth=5)
    for turn, length in ((38, 150), (8, 160), (-24, 150), (66, 116)):
        _leaf(c, *hub, length, 34, turn, "#4f9a4a")
    spray = smooth([hub, (x + 336, y + 130), (x + 410, y + 74), (x + 500, y + 92)])
    c.tube(spray, 6, STEM, depth=4)
    for j in (17, 25, 33, 41):
        px, py = spray[j]
        for k in range(5):
            c.solid(place(ellipse(17, 0, 16, 10), px, py + 8, 72 * k - 90), "#d978b8", depth=7, width=1.5, edge="#93397a")
        c.solid(ellipse(px, py + 12, 7, 8), "#f6d254", depth=4, width=1.3)


def _dodder(c: Canvas, x: float, y: float) -> None:
    _ground(c, x, y, 322)
    cx = x + 300
    c.tube([(cx, y + 334), (cx, y + 82)], 22, STEM, depth=13)
    for py, side in ((270, -1), (232, 1), (184, -1), (146, 1), (104, -1)):
        _leaf(c, cx + side * 8, y + py, 132, 54, -20 if side > 0 else 200, "#8fae58")
    _leaf(c, cx, y + 86, 62, 34, -84, "#8fae58")
    gold = "#ef9a2c"
    coil = [(cx + 21 * math.cos(t), y + 308 - 4.6 * t) for t in (0.16 * k for k in range(290))]
    for a, b in zip(range(0, 289), range(1, 290)):
        if math.sin(0.16 * a) > -0.12:
            c.tube([coil[a], coil[b]], 8, gold, depth=0)
    for k in range(4):
        py = y + 274 - 52 * k
        for side in (-1, 1):
            c.solid(ellipse(cx + side * 14, py + side * 9, 7, 6), "#c96f16", depth=4, width=1.3)
    for path in ([(18, 104), (70, 74), (126, 92), (170, 56)], [(-20, 200), (-74, 226), (-120, 206), (-176, 236)]):
        c.tube(smooth([(cx + dx, y + dy) for dx, dy in path]), 7, gold, depth=4)
    for dx, dy in ((-30, 118), (26, 176), (-28, 246), (92, 78), (-96, 220)):
        for k in range(5):
            c.solid(ellipse(cx + dx + 8 * math.cos(1.26 * k), y + dy + 8 * math.sin(1.26 * k), 6, 6), "#fdf3dc", depth=4, width=1.2,
                    edge="#b9995a")


def _crowding(c: Canvas, x: float, y: float) -> None:
    _ground(c, x, y, 236)
    _sun(c, x + 508, y + 62, 26)
    for cx, size, colour, seed in ((x + 218, 1.0, "#5fa548", 1), (x + 356, 0.66, "#b5c65a", 2)):
        c.tube(smooth([(cx, y + 246), (cx - 4, y + 246 - 90 * size), (cx + 2, y + 246 - 190 * size)]), 13 * size, STEM, depth=7)
        for k, (dy, length) in enumerate(((46, 112), (100, 104), (154, 82))):
            for side in (-1, 1):
                _leaf(c, cx, y + 246 - dy * size, length * size, 46 * size, -16 - 6 * k if side > 0 else 196 + 6 * k, colour)
        _leaf(c, cx + 2, y + 246 - 186 * size, 46 * size, 26 * size, -86, colour)
        for dx in (-124, -66, 0, 66, 124):
            path = [(cx, y + 246), (cx + dx * 0.45, y + 284), (cx + dx * 0.8, y + 318 + 8 * seed), (cx + dx, y + 356 - 6 * seed)]
            c.tube(smooth(path), 7 if seed == 1 else 6, "#efdcb4" if seed == 1 else "#e0b48a", depth=4)


def make_species_pairs(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    draw = {"nodules": _nodules, "orchid": _orchid, "dodder": _dodder, "crowding": _crowding}
    for corner, part in zip(corners, spec.parts):
        draw[part](c, *corner)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q97: age structure -----------------------------------------------------

def make_age_structure(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for (x, y), part in zip(corners, spec.parts):
        cx, foot, tall = x + 312, y + 332, 34
        for percent in (5, 10, 15):
            for side in (-1, 1):
                px = cx + side * (24 + 12.4 * percent)
                c.line([(px, y + 54), (px, foot)], 1.4, "#d5dde5")
                c.text(px, foot + 20, str(percent), 19)
        for k, pair in enumerate(AGE_GROUPS[part]):
            top = foot - tall * (k + 1)
            for side, percent, colour in ((-1, pair[0], "#4f86c0"), (1, pair[1], "#d9707f")):
                a, b = sorted((cx + side * 24, cx + side * (24 + 12.4 * percent)))
                c.solid(rounded(a, top + 3, b, foot - tall * k - 3, 4), colour, depth=9, shadow=1.5, width=1.6)
            if k % 2 == 0:
                c.text(cx, top + tall / 2, f"{10 * k}+", 18)
        c.text(cx - 130, y + 34, "male", 22, "#2f5f94")
        c.text(cx + 130, y + 34, "female", 22, "#a83f50")
        c.text(cx, foot + 20, "%", 19)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q98: growth that levels off --------------------------------------------

def make_logistic_growth(spec) -> Path:
    c = Canvas(1200, 800)
    x0, x1, top, foot = 110, 1130, 60, 700

    def at(time: float) -> Point:
        return x0 + (x1 - x0) * time / 25, foot - (foot - top) * population(time) / 1160
    for k in range(1, 6):
        x = x0 + (x1 - x0) * k / 5
        c.line([(x, top), (x, foot)], 1.4, "#cfd8e1")
        c.line([(x0, foot - (foot - top) * 200 * k / 1160), (x1, foot - (foot - top) * 200 * k / 1160)], 1.4, "#cfd8e1")
    level = foot - (foot - top) * CAPACITY / 1160
    for k in range(34):
        c.line([(x0 + 30 * k, level), (x0 + 30 * k + 17, level)], 4, "#b3263a")
    c.text(x0 - 40, level, "K", 34, "#b3263a", italic=True)
    path = [at(k / 8) for k in range(201)]
    c.shape([*path, (x1, foot), (x0, foot)], "#e3f0dc", depth=0, alpha=0.75)
    c.line(path, 13, "#ffffff", 0.9)
    c.line(path, 8, "#3f8a4a")
    c.arrow([(x0, foot), (x0, 30)], 4, INK, 24)
    c.arrow([(x0 - 2, foot), (x1 + 40, foot)], 4, INK, 24)
    c.text(x0 + 192, 28, "number of individuals", 27)
    c.text((x0 + x1) / 2, foot + 50, "time", 28)
    offs = {"early": (-10, -92), "fastest": (-92, -34), "slowing": (56, 80), "level": (0, 84)}
    for i, part in enumerate(spec.parts):
        x, y = at(GROWTH_POINTS[part])
        c.label((x, y), (x + offs[part][0], y + offs[part][1]), str(i + 1))
    return c.save(spec.asset_id)


# ---- Q99: the water cycle ---------------------------------------------------

def _cloud(c: Canvas, x: float, y: float, size: float, colour: str) -> None:
    puffs = ((-104, 18, 52), (-48, -18, 64), (24, -34, 72), (88, 0, 58), (128, 26, 42), (0, 24, 66))
    for dx, dy, r in puffs:
        c.shape(ellipse(x + dx * size, y + dy * size, r * size, r * 0.82 * size), mix(colour, "#5a6b80", 0.35), depth=0, shadow=5)
    for dx, dy, r in puffs:
        c.shape(ellipse(x + dx * size, y + dy * size, r * size - 3, r * 0.82 * size - 3), colour, depth=r * 0.7 * size, shade=0.14)


def _broadleaf(c: Canvas, x: float, y: float, size: float) -> None:
    c.solid([(x - 11 * size, y), (x - 7 * size, y - 90 * size), (x + 7 * size, y - 90 * size), (x + 11 * size, y)], "#85603f",
            depth=8 * size, width=2)
    for dx, dy, r in ((-40, -104, 42), (40, -104, 42), (0, -92, 44), (-22, -146, 42), (24, -146, 42), (0, -176, 34)):
        c.solid(blob(x + dx * size, y + dy * size, r * size, r * 0.92 * size, 0.06, int(dx + r)), "#5b9f49", depth=24 * size, width=2,
                edge="#3a6f2e")


def make_water_cycle(spec) -> Path:
    c = Canvas(1200, 830)
    blank = c.pixels.copy()
    for k in range(50):
        c.shape([(20, 20 + 12 * k), (1180, 20 + 12 * k), (1180, 33 + 12 * k), (20, 33 + 12 * k)],
                mix("#a9d2ee", "#eef7fb", k / 49), depth=0)
    _sun(c, 1088, 104, 40)
    c.solid([(-60, 620), (70, 420), (130, 340), (196, 250), (246, 306), (300, 370), (352, 440), (470, 620)], "#9a9fae", depth=40, width=2.4)
    c.solid([(130, 340), (196, 250), (246, 306), (262, 326), (228, 340), (204, 318), (176, 346), (152, 330)], "#fbfdff", depth=10,
            width=1.6, edge="#b9c3d0")
    c.solid(smooth([(690, 556), (900, 548), (1100, 556), (1300, 548), (1300, 960), (560, 960)], True), "#3f8fc4", depth=16,
            edge="#2b6a96", width=2)
    for k in range(9):
        px, py = 830 + 118 * (k % 3) + 34 * (k // 3), 614 + 62 * (k // 3)
        c.line(smooth([(px - 34, py), (px - 12, py - 7), (px + 12, py + 5), (px + 34, py - 2)]), 4, "#9fd0ec")
    land = smooth([(-60, 560), (120, 548), (300, 566), (480, 560), (640, 566), (742, 600), (716, 680), (650, 760), (610, 960), (-60, 960)],
                  True)
    c.solid(land, "#93bf62", depth=18, width=2.4, edge="#54803a")
    river = smooth([(236, 480), (262, 560), (236, 624), (330, 676), (460, 690), (600, 716), (720, 706)])
    c.line(river, 30, "#2b6a96")
    c.tube(river, 25, "#5aaadb", depth=9)
    for x, y, size in ((404, 610, 0.82), (590, 604, 0.86), (498, 640, 1.08)):
        _broadleaf(c, x, y, size)
    _cloud(c, 690, 150, 1.0, "#ffffff")
    _cloud(c, 214, 128, 0.94, "#b9c4d2")
    for k in range(26):
        px, py = 112 + 36 * (k % 7) + 12 * (k // 7), 216 + 44 * (k // 7) + 9 * (k % 2)
        c.line([(px, py), (px - 7, py + 22)], 4, "#3f7fc0")
    c.arrow([(552, 140), (384, 128)], 7, "#7d8c9b", 26)
    blue = "#23639a"
    _way(c, smooth([(930, 540), (948, 470), (926, 400), (946, 326)]), blue)
    _way(c, smooth([(498, 420), (512, 372), (490, 320), (506, 262)]), "#2f7a3a")
    _way(c, [(330, 262), (330, 420)], blue)
    for x0, y0, x1, y1 in ((0, 0, 21, 830), (1180, 0, 1200, 830), (0, 0, 1200, 21), (0, 810, 1200, 830)):
        c.restore(blank, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    c.outline([(21, 21), (1180, 21), (1180, 810), (21, 810)], 3, "#8b98a6")
    places = {"evaporation": (1000, 430), "transpiration": (568, 350), "condensation": (706, 152), "precipitation": (384, 316)}
    for i, part in enumerate(spec.parts):
        c.badge(*places[part], str(i + 1), 30)
    return c.save(spec.asset_id)


# ---- Q100: ecological pyramids ----------------------------------------------

def make_pyramids(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    colours = ("#5fa548", "#e0a13a", "#d9684e", "#8c6bb8")
    for (x, y), part in zip(corners, spec.parts):
        unit, amounts = PYRAMIDS[part]
        cx, foot, tall = x + 214, y + 334, 62
        most = max(amounts)
        for k, (amount, colour) in enumerate(zip(amounts, colours)):
            half = 24 + 146 * (amount / most) ** 0.3
            top = foot - (tall + 4) * k - tall
            c.solid(rounded(cx - half, top, cx + half, top + tall, 7), colour, depth=17, shadow=3, width=2.4)
            c.text(x + 494, top + tall / 2, f"{amount:,}", 25)
        c.text(x + 494, y + 46, unit, 22, "#5b6875")
        c.line([(x + 34, foot + 5), (x + 394, foot + 5)], 3, "#8b98a6")
        c.text(cx, foot + 28, "producers", 22, "#3f7a2e")
    _letters(c, corners)
    return c.save(spec.asset_id)
