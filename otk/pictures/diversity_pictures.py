"""Fossil, microbe, fungus, plant-group and animal-group plates, drawn with the illustration kit.

The specs are in ``otk.sets._support.diversity_diagrams``. Every picture is original.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from otk.sets._support.diversity_diagrams import (
    ANIMAL_TREE, PERIODS, TRAIT_CLADES, VERTEBRATE_TREE, leaves,
)

from .body_pictures import LEAF, STEM
from .illustration import INK, Canvas, Point, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

FLOW = "#54606e"
NUCLEUS = "#7f5aa6"


# ---- Q51: rock layers -------------------------------------------------------

LAYER_COLOURS = ("#8fa9a0", "#7fa3a8", "#a9b6a0", "#b98a62", "#7d8a8f", "#c0705a", "#a985ad",
                 "#7fa8c9", "#a9c27c", "#e8cf82")


def make_rock_periods(spec) -> Path:
    """A cliff of rock layers, oldest at the foot, with four of them numbered."""
    c = Canvas(1200, 960)
    left, right, foot, height = 300, 900, 930, 88
    rng = Random(51)

    def edge(level: float) -> list[Point]:
        """The bedding plane at a height, a little uneven, the same for both layers it parts."""
        wave = Random(int(level * 10))
        n = 9
        return smooth([(left + (right - left) * k / (n - 1),
                        foot - height * level + (wave.uniform(-7, 7) if 0 < level < 10 else 0))
                       for k in range(n)], steps=6)
    c.shape(rounded(left - 4, foot - height * 10 - 2, right + 4, foot + 2, 8), "#5d6670", depth=0,
            shadow=10)
    for k, ((name, start, end), colour) in enumerate(zip(PERIODS, LAYER_COLOURS)):
        lower, upper = edge(k), edge(k + 1)
        c.solid([*lower, *reversed(upper)], colour, depth=18, edge=mix(colour, "#2b2a28", 0.5), width=2,
                light=0.35, shade=0.25)
        middle = foot - height * (k + 0.5)
        dark, pale = mix(colour, "#2b2a28", 0.28), mix(colour, "#ffffff", 0.35)
        if k % 3 == 0:                  # shale: short dashes
            for _ in range(46):
                x, y = rng.uniform(left + 16, right - 60), middle + rng.uniform(-30, 30)
                c.line([(x, y), (x + rng.uniform(18, 44), y + rng.uniform(-2, 2))], 2, dark, 0.6)
        elif k % 3 == 1:                # limestone: blocks
            for row in (-1, 0, 1):
                y = middle + 24 * row
                c.line([(left + 8, y + 12), (right - 8, y + 12)], 1.6, dark, 0.4)
                for n in range(8):
                    x = left + 40 + 76 * n + (38 if row == 0 else 0)
                    if x < right - 10:
                        c.line([(x, y - 11), (x, y + 11)], 1.6, dark, 0.4)
        else:                           # sandstone: grains
            for _ in range(110):
                c.shape(ellipse(rng.uniform(left + 14, right - 14), middle + rng.uniform(-31, 31),
                                rng.uniform(2, 4.5), rng.uniform(2, 3.5)), rng.choice((dark, pale)), depth=2)
        c.text(168, middle, name, 27)
        if k:
            y = foot - height * k
            c.line([(right + 8, y), (right + 26, y)], 3, INK)
            c.text(right + 66, y, str(start), 26)
    c.text(right + 124, foot - height * 10 + 14, "million years ago", 20)
    names = [p[0] for p in PERIODS]
    for i, part in enumerate(spec.parts):
        y = foot - height * (names.index(part) + 0.5)
        c.label((right - 70, y), (right + 230, y), str(i + 1))
    return c.save(spec.asset_id)


# ---- Q52: cells with and without a nucleus or chlorophyll -------------------

def _cyano_panel(c: Canvas, x: float, y: float) -> None:
    path = smooth([(x + 78, y + 296), (x + 180, y + 196), (x + 306, y + 236), (x + 424, y + 176),
                   (x + 520, y + 92)])
    span = [0.0]
    for a, b in zip(path, path[1:]):
        span.append(span[-1] + math.dist(a, b))
    count = 9
    for k in range(count):
        want = span[-1] * (k + 0.5) / count
        i = next(n for n, s in enumerate(span) if s >= want)
        px, py = path[i]
        big = k == 5
        r = 44 if big else 36
        colour = "#dfe0a0" if big else "#3f9c8c"
        c.solid(ellipse(px, py, r, r), colour, depth=20, shadow=3, edge="#1f5f56" if not big else "#8a8a44",
                width=4)
        if not big:                     # folded membranes, and loose DNA with no envelope
            for ring in (0.80, 0.64):
                c.outline(ellipse(px, py, r * ring, r * ring), 2, "#1f6f62", 0.8)
            c.line(smooth([(px - 13, py + 3), (px - 5, py - 9), (px + 3, py + 6), (px + 12, py - 5)]), 3,
                   "#e7d8f4")


def _bacterium_panel(c: Canvas, x: float, y: float) -> None:
    for start, bend in (((452, 176), -30), ((456, 200), 6), ((448, 226), 40)):
        c.line(smooth([(x + start[0], y + start[1]), (x + 486, y + start[1] + bend * 0.5 - 12),
                       (x + 516, y + start[1] + bend), (x + 552, y + start[1] + bend * 1.3 - 14)]), 4, "#9b7a52")
    c.solid(rounded(x + 122, y + 118, x + 462, y + 282, 80), "#e9c79a", depth=40, shadow=5, edge="#94683a",
            width=6)
    c.outline(rounded(x + 134, y + 130, x + 450, y + 270, 69), 2.4, "#b98a55")
    c.line(smooth([(x + 214, y + 196), (x + 244, y + 160), (x + 270, y + 206), (x + 300, y + 164),
                   (x + 322, y + 214), (x + 352, y + 172), (x + 372, y + 210), (x + 330, y + 238),
                   (x + 276, y + 232), (x + 232, y + 236), (x + 214, y + 196)]), 6, NUCLEUS)
    rng = Random(52)
    for _ in range(38):
        a, r = rng.uniform(0, 6.28), rng.uniform(0.62, 0.95)
        c.shape(ellipse(x + 292 + 148 * r * math.cos(a), y + 200 + 62 * r * math.sin(a), 4, 4), "#a8622f",
                depth=3)


def _alga_panel(c: Canvas, x: float, y: float) -> None:
    for side in (-1, 1):
        c.line(smooth([(x + 288 + side * 8, y + 96), (x + 288 + side * 60, y + 40),
                       (x + 288 + side * 132, y + 46), (x + 288 + side * 176, y + 26)]), 5, "#5f7f3a")
    c.solid(ellipse(x + 288, y + 226, 112, 138), "#e4f2c6", depth=40, shadow=5, edge="#6f9448", width=5)
    cup = smooth([(x + 196, y + 176), (x + 194, y + 252), (x + 230, y + 326), (x + 288, y + 350),
                  (x + 346, y + 326), (x + 382, y + 252), (x + 380, y + 176), (x + 348, y + 186),
                  (x + 338, y + 246), (x + 288, y + 278), (x + 238, y + 246), (x + 228, y + 186)], True)
    c.solid(cup, "#4f9d3f", depth=24)
    for k in range(3):
        c.line(smooth([(x + 214 + 9 * k, y + 224), (x + 244 + 5 * k, y + 296 - 6 * k),
                       (x + 288, y + 320 - 9 * k), (x + 332 - 5 * k, y + 296 - 6 * k),
                       (x + 362 - 9 * k, y + 224)]), 2.2, "#2f6f2a", 0.8)
    c.solid(ellipse(x + 288, y + 208, 37, 37), "#b79ad6", depth=20, edge="#5d3f86", width=4)
    c.solid(ellipse(x + 294, y + 212, 13, 13), "#6a4496", depth=7, width=1.4)
    c.solid(ellipse(x + 250, y + 142, 11, 8), "#d9573a", depth=5, width=1.4)


def _yeast_panel(c: Canvas, x: float, y: float) -> None:
    c.solid(ellipse(x + 392, y + 122, 62, 56, -30), "#f3e0b4", depth=26, shadow=4, edge="#a9843c", width=6)
    c.solid(ellipse(x + 268, y + 218, 142, 118), "#f3e0b4", depth=46, shadow=5, edge="#a9843c", width=7)
    c.shape(ellipse(x + 354, y + 156, 40, 30, -40), "#f3e0b4", depth=0)
    c.solid(ellipse(x + 210, y + 244, 58, 50), "#e6f0f2", depth=20, edge="#9ab3ba")
    c.solid(ellipse(x + 304, y + 192, 38, 36), "#b79ad6", depth=20, edge="#5d3f86", width=4)
    c.solid(ellipse(x + 310, y + 196, 13, 13), "#6a4496", depth=7, width=1.4)
    for dx, dy, tilt in ((204, 160, -30), (306, 270, 10), (356, 236, 60), (262, 306, 0)):
        c.solid(ellipse(x + dx, y + dy, 25, 13, tilt), "#e58a5a", depth=8, width=1.8)


def make_four_cells(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    draw = {"cyanobacterium": _cyano_panel, "bacterium": _bacterium_panel, "alga": _alga_panel,
            "yeast": _yeast_panel}
    for corner, part in zip(corners, spec.parts):
        draw[part](c, *corner)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q54: how protists reproduce --------------------------------------------

def _paramecium(c: Canvas, x: float, y: float, angle: float, size: float = 1.0, nuclei: bool = True) -> None:
    def at(points):
        return place(points, x, y, angle, size)
    outline = smooth([(-118, -4), (-92, -36), (-20, -48), (62, -44), (116, -16), (118, 14), (70, 38),
                      (0, 40), (-40, 26), (-80, 34)], True)
    for k in range(0, len(outline), 4):
        px, py = outline[k]
        r = math.hypot(px, py * 2.2) or 1
        c.line(at([(px, py), (px * (1 + 13 / r), py * (1 + 30 / r))]), 2, "#8a9a6a", 0.9)
    c.solid(at(outline), "#dbe7b8", depth=20 * size, shadow=3, edge="#7f9352", width=3)
    c.line(at(smooth([(-70, 24), (-34, 6), (6, 10)])), 5, "#a9b980")
    if nuclei:
        c.solid(at(ellipse(26, -8, 30, 17, 12)), NUCLEUS, depth=10 * size)
        c.solid(at(ellipse(-10, -8, 8, 8)), "#c04f7a", depth=5)
    for px in (-78, 84):
        c.solid(at(ellipse(px, -4, 10, 10)), "#f3fafc", depth=5, edge="#7fa3b0", width=1.6)


def _conjugation_panel(c: Canvas, x: float, y: float) -> None:
    for side in (-1, 1):
        _paramecium(c, x + 288, y + 204 + side * 50, 180 if side < 0 else 0, 1.45, nuclei=False)
    c.shape(rounded(x + 254, y + 178, x + 330, y + 230, 8), "#dbe7b8", depth=0)
    for side in (-1, 1):
        c.solid(ellipse(x + 288 - side * 82, y + 204 + side * 66, 40, 22), NUCLEUS, depth=12)
        c.solid(ellipse(x + 288 + side * 16, y + 204 + side * 60, 11, 11), "#c04f7a", depth=6)
        c.arrow(smooth([(x + 288 + side * 34, y + 204 + side * 58), (x + 288 + side * 40, y + 204),
                        (x + 288 + side * 26, y + 204 - side * 46)]), 5, "#c04f7a", 20)


def _fission_panel(c: Canvas, x: float, y: float) -> None:
    half = [(0, -13), (36, -26), (96, -48), (170, -44), (222, -14), (224, 16), (176, 40), (96, 44), (36, 26),
            (0, 13)]
    outline = smooth(half + [(-px, -py) for px, py in half[1:-1]], True)
    for px, py in outline[::4]:
        middle = 118 if px > 0 else -118
        r = math.hypot(px - middle, (py) * 2.2) or 1
        if abs(px) > 26:
            c.line([(x + 288 + px, y + 204 + py),
                    (x + 288 + px + (px - middle) * 13 / r, y + 204 + py + py * 30 / r)], 2, "#8a9a6a", 0.9)
    c.solid([(x + 288 + px, y + 204 + py) for px, py in outline], "#dbe7b8", depth=20, shadow=3,
            edge="#7f9352", width=3)
    c.tube([(x + 200, y + 204), (x + 376, y + 204)], 6, NUCLEUS, depth=3)
    for side in (-1, 1):
        c.solid(ellipse(x + 288 + side * 112, y + 202, 38, 19), NUCLEUS, depth=11)
        c.solid(ellipse(x + 288 + side * 62, y + 190, 9, 9), "#c04f7a", depth=5)
        c.solid(ellipse(x + 288 + side * 188, y + 202, 11, 11), "#f3fafc", depth=5, edge="#7fa3b0", width=1.6)


def _budding_panel(c: Canvas, x: float, y: float) -> None:
    """A suctorian: a stalked cell with tentacles, a small daughter growing from its side."""
    c.tube([(x + 262, y + 376), (x + 268, y + 270)], 13, "#b8a56a", depth=7)
    for k in range(9):
        a = math.radians(-160 + 17 * k)
        tip = (x + 268 + 176 * math.cos(a), y + 200 + 150 * math.sin(a))
        c.line([(x + 268 + 70 * math.cos(a), y + 200 + 60 * math.sin(a)), tip], 4, "#8a9a6a")
        c.solid(ellipse(*tip, 7, 7), "#b9c98f", depth=4, width=1.4)
    c.solid(ellipse(x + 398, y + 246, 48, 40, 20), "#dbe7b8", depth=18, shadow=3, edge="#7f9352", width=3)
    c.solid(ellipse(x + 268, y + 214, 100, 78), "#dbe7b8", depth=32, shadow=4, edge="#7f9352", width=3)
    c.shape(ellipse(x + 360, y + 234, 20, 22), "#dbe7b8", depth=0)
    c.tube(smooth([(x + 226, y + 214), (x + 290, y + 196), (x + 346, y + 226), (x + 402, y + 246)]), 23,
           NUCLEUS, depth=10)


def _schizogony_panel(c: Canvas, x: float, y: float) -> None:
    c.solid(ellipse(x + 190, y + 206, 132, 122), "#d9605a", depth=40, shadow=4, edge="#8b2723", width=3)
    c.solid(ellipse(x + 190, y + 206, 84, 80), "#f3dfe8", depth=20, edge="#a9708c")
    for k in range(13):
        a, r = 2.4 * k, 18.5 * math.sqrt(k)
        px, py = x + 190 + r * math.cos(a), y + 206 + r * 0.94 * math.sin(a)
        c.solid(ellipse(px, py, 13, 11), "#e6d3f2", depth=6, width=1.4, edge="#6a4496")
        c.solid(ellipse(px, py, 6, 6), NUCLEUS, depth=3, width=1)
    c.arrow([(x + 338, y + 206), (x + 394, y + 206)], 8, FLOW, 28)
    for k, (dx, dy) in enumerate(((440, 118), (500, 150), (438, 186), (516, 214), (452, 246), (508, 284),
                                  (430, 304))):
        c.solid(ellipse(x + dx, y + dy, 20, 13, 35 * k), "#e6d3f2", depth=8, shadow=2, edge="#6a4496")
        c.solid(ellipse(x + dx, y + dy, 7, 7), NUCLEUS, depth=4, width=1)


def make_protist_reproduction(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    draw = {"conjugation": _conjugation_panel, "fission": _fission_panel, "budding": _budding_panel,
            "schizogony": _schizogony_panel}
    for corner, part in zip(corners, spec.parts):
        draw[part](c, *corner)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q55: fungi and their spores --------------------------------------------

def _spore(c: Canvas, x: float, y: float, rx: float, ry: float, angle: float = 0,
           colour: str = "#8a5f3a") -> None:
    c.solid(ellipse(x, y, rx, ry, angle), colour, depth=min(rx, ry) * 0.7, width=1.8)


def _chytrid_panel(c: Canvas, x: float, y: float) -> None:
    for end in ((96, 372), (150, 380), (214, 378), (262, 366)):
        mid = (x + (186 + end[0]) / 2 + 8, y + 330)
        c.tube(smooth([(x + 186, y + 296), mid, (x + end[0], y + end[1])]), 6, "#e2d3b0", depth=4)
    c.solid(ellipse(x + 186, y + 208, 104, 98), "#f1e3c0", depth=34, shadow=4, edge="#a08650", width=4)
    c.shape([(x + 236, y + 116), (x + 300, y + 116), (x + 300, y + 168), (x + 262, y + 172)], "#f6f9fb",
            depth=0)
    for k in range(12):
        a, r = 2.4 * k, 22 * math.sqrt(k)
        _spore(c, x + 180 + r * math.cos(a), y + 214 + r * 0.92 * math.sin(a), 13, 13, 0, "#d6a24a")
    for px, py, turn in ((334, 130, -24), (412, 84, -8), (430, 178, 12), (356, 226, 34), (470, 268, 20)):
        tail = smooth([(0, 0), (-24, 9), (-46, -8), (-70, 8)])
        c.line(place(tail, x + px, y + py, turn), 4, "#8a6a2a")
        _spore(c, x + px, y + py, 18, 14, turn, "#d6a24a")


def _zygomycete_panel(c: Canvas, x: float, y: float) -> None:
    hypha = "#dcdfe2"
    for side in (-1, 1):
        c.tube(smooth([(x + 288 + side * 262, y + 356), (x + 288 + side * 200, y + 296),
                       (x + 288 + side * 150, y + 222), (x + 288 + side * 78, y + 206)]), 27, hypha, depth=14)
        c.solid(place([(-34, -17), (34, -42), (34, 42), (-34, 17)], x + 288 + side * 92, y + 206,
                      0 if side < 0 else 180), hypha, depth=14, edge="#8f979e")
    spikes = []
    for k in range(48):
        a, r = 2 * math.pi * k / 48, 82 if k % 2 else 70
        spikes.append((x + 288 + r * math.cos(a), y + 204 + r * math.sin(a)))
    c.solid(spikes, "#4a3a34", depth=34, shadow=5)
    for k in range(26):
        a, r = 2.4 * k, 11.5 * math.sqrt(k)
        c.shape(ellipse(x + 288 + r * math.cos(a), y + 204 + r * math.sin(a), 5, 5), "#7a6258", depth=4)


def _ascomycete_panel(c: Canvas, x: float, y: float) -> None:
    for k, (px, height) in enumerate(((150, 262), (226, 292), (302, 300), (378, 292), (454, 262))):
        if k % 2 == 0 or k == 1 or k == 3:
            top = y + 362 - height
            c.solid(rounded(x + px - 27, top, x + px + 27, y + 362, 26), "#f6e6c8", depth=15, shadow=3,
                    edge="#b0854a", width=3)
            for n in range(8):
                _spore(c, x + px, top + 24 + n * (height - 60) / 8, 15, 11, 18, "#a5562f")
    for px in (188, 264, 340, 416):
        c.tube(smooth([(x + px, y + 366), (x + px + 3, y + 230), (x + px, y + 96)]), 6, "#e0c79a", depth=4)
    c.solid(rounded(x + 96, y + 346, x + 508, y + 378, 14), "#d98a52", depth=12, shadow=3)


def _basidiomycete_panel(c: Canvas, x: float, y: float) -> None:
    for side in (-1, 1):
        c.solid(smooth([(x + 288 + side * 178 - 34, y + 376), (x + 288 + side * 178 - 38, y + 250),
                        (x + 288 + side * 178, y + 214), (x + 288 + side * 178 + 38, y + 250),
                        (x + 288 + side * 178 + 34, y + 376)]), "#ecdcc4", depth=20, shadow=3, edge="#a88a5e")
    c.solid(smooth([(x + 236, y + 376), (x + 232, y + 270), (x + 210, y + 196), (x + 236, y + 164),
                    (x + 288, y + 156), (x + 340, y + 164), (x + 366, y + 196), (x + 344, y + 270),
                    (x + 340, y + 376)]), "#f3e6d0", depth=28, shadow=4, edge="#a88a5e", width=3)
    for dx, lean in ((-62, -22), (-22, -8), (22, 8), (62, 22)):
        foot = (x + 288 + dx, y + 168 + abs(dx) * 0.10)
        tip = (x + 288 + dx + lean, y + 112 + abs(dx) * 0.12)
        c.line([foot, tip], 9, "#a88a5e")
        c.line([foot, tip], 5, "#f3e6d0")
        _spore(c, tip[0] + lean * 0.4, tip[1] - 20, 17, 24, lean)


def make_fungal_spores(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    draw = {"chytrid": _chytrid_panel, "zygomycete": _zygomycete_panel, "ascomycete": _ascomycete_panel,
            "basidiomycete": _basidiomycete_panel}
    for corner, part in zip(corners, spec.parts):
        draw[part](c, *corner)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q56: plants that spread by spores --------------------------------------

def _moss_panel(c: Canvas, x: float, y: float) -> None:
    for px, tall, stalk in ((170, 92, 128), (236, 104, 156), (304, 96, 140), (372, 108, 150), (434, 88, 122)):
        base = y + 356
        top = base - tall
        lean = (px - 304) * 0.10
        c.line(smooth([(x + px, top), (x + px + lean, top - stalk * 0.6), (x + px + lean * 1.6, top - stalk)]),
               5, "#b5643a")
        c.solid(place(ellipse(0, 0, 13, 25), x + px + lean * 1.6 + 7, top - stalk - 14, 28), "#c98a3f", depth=9)
        c.tube([(x + px, base), (x + px, top)], 7, "#6f8f3a", depth=4)
        for k in range(9):
            for side in (-1, 1):
                leaf = smooth([(0, 0), (16, -6), (36, 0), (16, 6)], True)
                c.solid(place(leaf, x + px, base - 8 - k * tall / 9.5, -90 + side * 46), LEAF, depth=4, width=1)
    for px in range(130, 480, 22):
        c.line([(x + px, y + 356), (x + px + 6, y + 378)], 2.4, "#a98a5a")
    c.solid(rounded(x + 112, y + 350, x + 492, y + 366, 8), "#7a5640", depth=7)


def _scale_shoot(c: Canvas, path: list[Point], reach: float) -> None:
    """A stem hidden by small narrow leaves."""
    c.line(path, 9, "#4f7f35")
    span = 0.0
    for a, b in zip(path, path[1:]):
        span += math.dist(a, b)
        if span < 11:
            continue
        span = 0.0
        heading = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        for side in (-1, 1):
            leaf = [(0, -3), (reach * 0.6, -3.4), (reach, 0), (reach * 0.6, 3.4), (0, 3)]
            c.solid(place(leaf, *b, heading + side * 50), mix(LEAF, "#2f6a34", 0.25), depth=3, width=0.9)


def _lycophyte_panel(c: Canvas, x: float, y: float) -> None:
    _scale_shoot(c, smooth([(x + 60, y + 350), (x + 200, y + 356), (x + 360, y + 346), (x + 520, y + 354)],
                           steps=30), 20)
    for foot, bend, tip in ((150, 140, 132), (262, 262, 276), (382, 396, 420)):
        path = smooth([(x + foot, y + 348), (x + bend, y + 264), (x + tip, y + 188)], steps=24)
        _scale_shoot(c, path, 24)
        for side in ((-1, 1) if foot == 262 else (0,)):
            top = (x + tip + side * 27, y + 84)
            c.line(smooth([(x + tip, y + 190), (x + tip + side * 16, y + 164), (top[0], top[1] + 60)]), 6,
                   "#7f9f4f")
            c.solid(rounded(top[0] - 13, top[1] - 24, top[0] + 13, top[1] + 70, 13), "#e3c465", depth=10,
                    shadow=2, edge="#9a7a28")
            for k in range(6):
                for dx in (-5, 5):
                    c.line(smooth([(top[0] + dx - 5, top[1] - 6 + 13 * k), (top[0] + dx, top[1] + 1 + 13 * k),
                                   (top[0] + dx + 5, top[1] - 6 + 13 * k)], steps=4), 1.8, "#9a7a28")


def _horsetail_panel(c: Canvas, x: float, y: float) -> None:
    def stem(px, top, whorls):
        c.tube([(x + px, y + 372), (x + px, y + top)], 17, "#8fb86a", depth=9)
        count = 7
        for k in range(count):
            at = y + top + 14 + k * (358 - top) / count
            if whorls:
                reach = 34 + 11 * k
                for a in range(-3, 4):
                    if a:
                        side = 1 if a > 0 else -1
                        lift = abs(a) * 13
                        c.line(smooth([(x + px, at + 4), (x + px + side * reach * 0.6, at + 2 - lift * 0.7),
                                       (x + px + side * reach, at - 6 - lift * 1.3)], steps=5), 4, "#5f9a46")
            c.solid(rounded(x + px - 11, at - 6, x + px + 11, at + 8, 3), "#5b4a34", depth=4, width=1.2)
    stem(206, 60, True)
    stem(424, 130, False)
    c.solid(smooth([(x + 424, y + 38), (x + 446, y + 66), (x + 446, y + 110), (x + 424, y + 132),
                    (x + 402, y + 110), (x + 402, y + 66)], True), "#d9b070", depth=16, shadow=3)
    for row in range(5):
        for k in range(-1, 2):
            c.solid(ellipse(x + 424 + 13 * k + (6 if row % 2 else 0) - 3, y + 60 + 14 * row, 6, 5), "#a9773a",
                    depth=3, width=1)


def _fern_panel(c: Canvas, x: float, y: float) -> None:
    spine = smooth([(x + 70, y + 372), (x + 130, y + 250), (x + 260, y + 130), (x + 440, y + 62)], steps=12)
    c.line(spine, 7, "#8a6a3a")
    for k in range(6, len(spine), 2):
        a, b = spine[k - 1], spine[k]
        heading = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
        share = k / len(spine)
        size = 112 * math.sin(math.pi * (0.16 + 0.80 * share)) ** 0.8 + 8
        for side in (-1, 1):
            leaf = smooth([(0, -5), (size * 0.4, -9), (size, 0), (size * 0.4, 9), (0, 5)], True)
            c.solid(place(leaf, *b, heading + side * 72), LEAF, depth=6, width=1.2)
    c.tube(smooth([(x + 82, y + 372), (x + 74, y + 300), (x + 66, y + 250), (x + 88, y + 226),
                   (x + 106, y + 246), (x + 90, y + 260)]), 13, STEM, depth=7)
    # The underside of one leaflet, enlarged.
    c.solid(ellipse(x + 452, y + 266, 106, 106), "#ffffff", depth=0, shadow=5, edge=FLOW, width=4)
    leaf = smooth([(-92, 0), (-60, -30), (0, -40), (60, -28), (94, 0), (60, 28), (0, 40), (-60, 30)], True)
    c.solid(place(leaf, x + 452, y + 266, -24), "#a4cf86", depth=16)
    c.line(place([(-88, 0), (88, 0)], x + 452, y + 266, -24), 4, "#5f8f45")
    for k in range(5):
        for side in (-1, 1):
            px, py = place([(-56 + 28 * k, side * 18)], x + 452, y + 266, -24)[0]
            for n in range(7):
                a = 2 * math.pi * n / 6
                r = 0 if n == 6 else 6.5
                c.solid(ellipse(px + r * math.cos(a), py + r * math.sin(a), 4.4, 4.4), "#9a5a2a", depth=3, width=0.9)


def make_spore_plants(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    draw = {"moss": _moss_panel, "lycophyte": _lycophyte_panel, "horsetail": _horsetail_panel,
            "fern": _fern_panel}
    for corner, part in zip(corners, spec.parts):
        draw[part](c, *corner)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q59: arthropods from above ---------------------------------------------

def _leg(c: Canvas, points: list[Point], width: float, colour: str) -> None:
    c.line(smooth(points, steps=6), width + 2.4, mix(colour, "#1c2430", 0.5))
    c.line(smooth(points, steps=6), width, colour)


def _centipede_panel(c: Canvas, x: float, y: float) -> None:
    shell, leg = "#a8502e", "#e8a53c"
    count, y0 = 13, y + 204
    places = [(x + 118 + 32 * k, y0 + 16 * math.sin(k * 0.55)) for k in range(count)]
    for k, (px, py) in enumerate(places):
        for side in (-1, 1):
            back = 30 if k < count - 1 else 56
            _leg(c, [(px, py + side * 18), (px + 6, py + side * 48), (px + back, py + side * (84 if k < count - 1 else 46))],
                 5, leg)
    for px, py in reversed(places):
        c.solid(rounded(px - 19, py - 26, px + 19, py + 26, 12), shell, depth=13, shadow=2)
    hx, hy = places[0][0] - 38, places[0][1]
    for side in (-1, 1):
        _leg(c, [(hx - 8, hy + side * 14), (hx - 46, hy + side * 46), (hx - 32, hy + side * 96)], 4, leg)
        _leg(c, [(hx + 12, hy + side * 24), (hx - 14, hy + side * 36), (hx - 34, hy + side * 12)], 8, "#6b2a16")
    c.solid(ellipse(hx, hy, 29, 26), "#8f3d20", depth=16, shadow=2)
    for side in (-1, 1):
        c.shape(ellipse(hx - 13, hy + side * 12, 5, 5), "#1f1a16", depth=2)


def _millipede_panel(c: Canvas, x: float, y: float) -> None:
    shell, leg = "#5d4636", "#c98a5a"
    count = 17
    places = [(x + 122 + 24.5 * k, y + 204 - 20 * math.sin(k * 0.36)) for k in range(count)]
    for px, py in places[2:]:
        for dx in (-6, 6):              # two pairs to a ring
            for side in (-1, 1):
                _leg(c, [(px + dx, py + side * 28), (px + dx + 3, py + side * 50), (px + dx - 4, py + side * 66)],
                     3, leg)
    for k, (px, py) in reversed(list(enumerate(places))):
        r = 36 - (7 if k in (0, count - 1) else 0)
        c.solid(rounded(px - 15, py - r, px + 15, py + r, 11), shell, depth=16, shadow=2)
        c.line([(px + 8, py - r + 8), (px + 8, py + r - 8)], 3, "#d9a26a", 0.85)
    hx, hy = places[0][0] - 22, places[0][1]
    for side in (-1, 1):
        _leg(c, [(hx - 8, hy + side * 10), (hx - 28, hy + side * 26), (hx - 46, hy + side * 22)], 5, leg)
    c.solid(ellipse(hx, hy, 24, 25), "#6d5240", depth=14, shadow=2)


def _insect_panel(c: Canvas, x: float, y: float) -> None:
    cx, cy = x + 288, y + 204
    body, leg = "#4f7f8f", "#2f4f5a"
    for (ax, ay), (bx, by), (ex, ey) in (((-56, 26), (-92, 76), (-140, 100)), ((-18, 28), (-14, 92), (-40, 142)),
                                         ((18, 26), (60, 88), (112, 138))):
        for side in (-1, 1):
            _leg(c, [(cx + ax, cy + side * ay), (cx + bx, cy + side * by), (cx + ex, cy + side * ey)], 6, leg)
    for side in (-1, 1):
        _leg(c, [(cx - 128, cy + side * 14), (cx - 168, cy + side * 38), (cx - 210, cy + side * 44)], 4, leg)
    c.solid(ellipse(cx + 86, cy, 122, 64), "#6b8f72", depth=30, shadow=4)
    c.solid(ellipse(cx - 38, cy, 50, 50), body, depth=24, shadow=3)
    c.solid(ellipse(cx - 104, cy, 34, 34), "#3d6472", depth=18, shadow=3)
    for side in (-1, 1):
        wing = smooth([(cx - 26, cy + side * 5), (cx + 40, cy + side * 62), (cx + 150, cy + side * 66),
                       (cx + 212, cy + side * 26), (cx + 150, cy + side * 3)], True)
        c.solid(wing, "#3f9c74", depth=26, shadow=3, edge="#1f5f45")
        for k in range(3):
            c.line(smooth([(cx + 16 + 12 * k, cy + side * (14 + 15 * k)), (cx + 96, cy + side * (13 + 18 * k)),
                           (cx + 184 - 12 * k, cy + side * (13 + 12 * k))]), 2, "#1f6f4f", 0.7)
        c.solid(ellipse(cx - 120, cy + side * 23, 11, 13), "#c0392b", depth=7, width=1.4)


def _spider_panel(c: Canvas, x: float, y: float) -> None:
    cx, cy = x + 270, y + 206
    leg = "#7a5a3a"
    for a, knee, foot in ((-150, (118, 74), (176, 118)), (-118, (74, 100), (92, 168)), (-72, (-46, 104), (-60, 170)),
                          (-38, (-120, 88), (-196, 142))):
        root = (32 * math.cos(math.radians(a)), 32 * math.sin(math.radians(a)))
        for side in (-1, 1):
            _leg(c, [(cx + root[0], cy + side * -root[1]), (cx - knee[0], cy + side * knee[1]),
                     (cx - foot[0], cy + side * foot[1])], 8, leg)
    for side in (-1, 1):
        _leg(c, [(cx - 38, cy + side * 14), (cx - 74, cy + side * 30), (cx - 88, cy + side * 12)], 9, "#94704a")
    c.solid(ellipse(cx + 108, cy, 82, 66), "#a9855a", depth=32, shadow=5)
    for k in range(4):
        c.line(smooth([(cx + 60 + 26 * k, cy - 30 + 4 * k), (cx + 78 + 26 * k, cy), (cx + 60 + 26 * k, cy + 30 - 4 * k)]),
               5, "#5f4326", 0.8)
    c.solid(ellipse(cx, cy, 50, 42), "#8a6540", depth=22, shadow=3)
    for px, py, r in ((-34, -8, 6), (-34, 8, 6), (-26, -20, 4.5), (-26, 20, 4.5), (-18, -9, 4), (-18, 9, 4),
                      (-10, -20, 3.6), (-10, 20, 3.6)):
        c.shape(ellipse(cx + px, cy + py, r, r), "#15110d", depth=2)


def make_arthropod_groups(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    draw = {"centipede": _centipede_panel, "millipede": _millipede_panel, "insect": _insect_panel,
            "spider": _spider_panel}
    for corner, part in zip(corners, spec.parts):
        draw[part](c, *corner)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q58 and Q60: trees -----------------------------------------------------

def tree_places(tree, x0: float, x1: float, y0: float, y1: float) -> dict:
    """Where each branching point and tip stands: tips in a column at ``x1``, forks to their left."""
    tips = leaves(tree)
    row = {name: y0 + (y1 - y0) * k / (len(tips) - 1) for k, name in enumerate(tips)}

    def depth(node):
        return 0 if isinstance(node, str) else 1 + max(map(depth, node))
    top, places = depth(tree), {}

    def visit(node):
        if isinstance(node, str):
            places[node] = (x1, row[node])
        else:
            ys = [visit(part)[1] for part in node]
            places[node] = (x1 - (x1 - x0) * depth(node) / top, sum(ys) / 2)
        return places[node]
    visit(tree)
    return places


def _tree(c: Canvas, tree, places: dict, colours: dict, label: float) -> None:
    root = places[tree]

    def colour(node):
        shades = {colours[name] for name in leaves(node)}
        return shades.pop() if len(shades) == 1 else FLOW

    def visit(node):
        if isinstance(node, str):
            return
        x, y = places[node]
        for part in node:
            px, py = places[part]
            turn = 22 if py > y else -22
            path = [(x, y), (x, py - turn), *smooth([(x, py - turn), (x + 6, py - turn * 0.27), (x + 22, py)])[1:],
                    (px, py)]
            c.tube(path, 13, colour(part), depth=8)
            visit(part)
    c.tube([(root[0] - 56, root[1]), root], 13, FLOW, depth=8)
    visit(tree)
    for node, (x, y) in places.items():
        if not isinstance(node, str):
            c.solid(ellipse(x, y, 13, 13), colour(node), depth=8, width=2)
    for name in leaves(tree):
        x, y = places[name]
        c.solid(rounded(x - 4, y - 32, x + label, y + 32, 20), mix(colours[name], "#ffffff", 0.72), depth=10,
                shadow=4, edge=colours[name], width=3)
        c.text(x + label / 2 - 2, y, name, 29)


def make_animal_tree(spec) -> Path:
    c = Canvas(1200, 760)
    places = tree_places(ANIMAL_TREE, 110, 820, 60, 700)
    colours = dict(zip(leaves(ANIMAL_TREE), ("#a9843c", "#b0609a", "#c8643c", "#c8643c", "#c8643c",
                                             "#2f7fa8", "#2f7fa8")))
    _tree(c, ANIMAL_TREE, places, colours, 320)
    return c.save(spec.asset_id)


def make_vertebrate_tree(spec) -> Path:
    c = Canvas(1200, 800)
    places = tree_places(VERTEBRATE_TREE, 100, 900, 60, 740)
    colours = dict(zip(leaves(VERTEBRATE_TREE), ("#7d8a94", "#2f7fa8", "#4f9d5a", "#c07a3c", "#8f7fc0",
                                                 "#8f7fc0", "#c0506a")))
    _tree(c, VERTEBRATE_TREE, places, colours, 250)
    parent = {part: node for node in places if not isinstance(node, str) for part in node}
    for i, trait in enumerate(spec.parts):
        clade = TRAIT_CLADES[trait]
        (x0, _), (x1, y) = places[parent[clade]], places[clade]
        x = (x0 + x1) / 2 + 8
        c.line([(x, y - 21), (x, y + 21)], 9, INK)
        c.badge(x, y + 54 if trait != "feathers" else y - 52, str(i + 1), 28)
    return c.save(spec.asset_id)
