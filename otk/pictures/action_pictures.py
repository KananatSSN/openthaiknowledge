"""Cells that move, movements of the gut, cross-bridges, thyroid tissue and a hormone axis.

Drawn with the illustration kit from ``otk.sets._support.action_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from .illustration import INK, LEADER, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

NUCLEUS = "#7d55b0"


# ---- Q86: how single cells move ---------------------------------------------

def _sperm(c: Canvas, x, y) -> None:
    wave = [(x - 116 + 3.0 * k, y - 26 + (10 + 0.22 * k) * math.sin(k * 0.105)) for k in range(112)]
    c.line(wave, 11, "#4a6fa0")
    c.line(wave, 6.5, "#a9c4e4")
    c.tube(wave[:20], 21, "#e0a04a", depth=9)
    for k in range(2, 19, 3):
        c.line([(wave[k][0] - 3, wave[k][1] - 9), (wave[k][0] + 3, wave[k][1] + 9)], 2.4, "#a8641a")
    c.solid(ellipse(x - 154, y - 28, 46, 30), "#a9c4e4", depth=20, shadow=3, width=2.8, edge="#4a6fa0")
    c.solid(ellipse(x - 146, y - 28, 31, 21), NUCLEUS, depth=13, width=1.8)
    # The tail cut across: nine pairs round two, all inside the cell membrane.
    cx, cy = x + 118, y + 88
    c.line([(wave[86][0], wave[86][1]), (cx - 50, cy - 38)], 2.4, "#7d8a99")
    c.line([(wave[86][0], wave[86][1]), (cx + 40, cy - 50)], 2.4, "#7d8a99")
    c.solid(ellipse(cx, cy, 64, 64), "#eef5fc", depth=10, shadow=3, width=5, edge="#4a6fa0")
    for k in range(9):
        a = 2 * math.pi * k / 9
        for turn in (-0.13, 0.13):
            c.solid(ellipse(cx + 45 * math.cos(a + turn), cy + 45 * math.sin(a + turn), 7, 7), "#7fb88f", depth=4, width=1.8, edge="#2f6a42")
    for dx in (-9, 9):
        c.solid(ellipse(cx + dx, cy, 7.5, 7.5), "#7fb88f", depth=4, width=1.8, edge="#2f6a42")


def _slipper(c: Canvas, x, y) -> None:
    ring = smooth([(x - 190, y - 10), (x - 130, y - 78), (x + 10, y - 92), (x + 140, y - 60), (x + 196, y + 6), (x + 140, y + 62), (x + 6, y + 84), (x - 130, y + 62)], True)
    for k in range(0, len(ring) - 1, 2):
        (ax, ay), (bx, by) = ring[k], ring[k + 1]
        size = math.hypot(bx - ax, by - ay) or 1
        nx, ny = (by - ay) / size, (ax - bx) / size
        lean = 9 * math.sin(k * 0.35)
        c.line(smooth([(ax, ay), (ax + 12 * nx + lean * 0.4, ay + 12 * ny), (ax + 22 * nx + lean, ay + 22 * ny)], steps=4), 2.8, "#4f7f6a")
    c.solid(ring, "#cfe6da", depth=46, shadow=5, width=3, edge="#4f7f6a")
    c.solid(smooth([(x - 60, y - 76), (x - 6, y - 38), (x + 26, y + 6), (x + 4, y + 12), (x - 40, y - 20)], True), "#a5cbb8", depth=12, width=2)
    c.solid(ellipse(x - 64, y + 20, 42, 25, 12), NUCLEUS, depth=16, width=2)
    c.solid(ellipse(x - 14, y + 38, 11, 9), mix(NUCLEUS, "#ffffff", 0.2), depth=5, width=1.6)
    for dx, dy, r in ((74, 26, 18), (112, -14, 16), (66, -32, 14), (-126, 4, 13)):
        c.solid(ellipse(x + dx, y + dy, r, r), "#f0d58a", depth=8, width=1.8)
    c.solid(ellipse(x + 152, y + 10, 15, 15), "#ffffff", depth=4, width=1.8)


def _rod_germ(c: Canvas, x, y) -> None:
    helix = [(x + 28 + 2.0 * k, y + 26 * math.sin(k * 0.17) * min(1, k / 14)) for k in range(98)]
    c.line(helix, 8, "#6a4a2a")
    c.line(helix, 4.5, "#d9a86a")
    c.solid(rounded(x - 206, y - 56, x + 26, y + 56, 54), "#a9cf82", depth=36, shadow=5, width=4, edge="#4f7a2a")
    c.outline(rounded(x - 194, y - 44, x + 14, y + 44, 43), 2.4, "#6f9a4a")
    c.solid(smooth([(x - 150, y - 8), (x - 110, y - 26), (x - 60, y - 6), (x - 30, y - 20), (x - 44, y + 18), (x - 96, y + 10), (x - 140, y + 22)], True), "#c9b6e4", depth=8, width=2,
            edge="#6b479e")
    for dy in (-15, 0, 15):                                # the motor in the wall
        c.solid(rounded(x + 8, y + dy - 6, x + 34, y + dy + 6, 4), "#e0843a", depth=5, width=1.8)
    turn = smooth([(x + 62, y - 62), (x + 92, y - 82), (x + 116, y - 58), (x + 106, y - 34)])
    c.arrow(turn, 6, LEADER, 24)


def _amoeba(c: Canvas, x, y) -> None:
    c.line([(x - 220, y + 122), (x + 220, y + 122)], 5, "#8a98a6")
    c.solid(smooth([(x - 186, y + 116), (x - 196, y + 52), (x - 120, y - 24), (x - 40, y - 74), (x + 34, y - 46), (x + 84, y + 14), (x + 168, y + 44), (x + 214, y + 86),
                    (x + 196, y + 116), (x + 90, y + 118), (x + 30, y + 96), (x - 40, y + 117)], True), "#d9d2b0", depth=44, shadow=5, width=3, edge="#8a7f4f")
    c.solid(ellipse(x - 58, y + 10, 38, 32), NUCLEUS, depth=17, width=2)
    for dx, dy, r in ((-128, 56, 17), (-10, 58, 15), (28, -2, 13)):
        c.solid(ellipse(x + dx, y + dy, r, r), "#f0b27a", depth=8, width=1.8)
    for k in range(5):
        c.arrow([(x + 88 + 5 * k, y + 52 + 14 * k), (x + 156 + 5 * k, y + 64 + 11 * k)], 3.4, "#a8483a", 13)


def make_cell_swimmers(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    draw = {"sperm": _sperm, "paramecium": _slipper, "bacterium": _rod_germ, "amoeba": _amoeba}
    for part, (px, py) in zip(spec.parts, corners):
        draw[part](c, px + 306, py + 204)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q87: movements of the small intestine ----------------------------------

def make_gut_movements(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        y = py + 216
        x0, x1 = (px + 128, px + 460) if part == "shortening" else (px + 44, px + 536)

        def half(x):
            if part == "peristalsis":
                return 74 - 56 * math.exp(-((x - px - 196) / 46) ** 2) + 12 * math.exp(-((x - px - 334) / 70) ** 2)
            if part == "segmentation":
                return 78 - 54 * math.exp(-((math.fmod(x - px - 44, 123) - 61.5) / 19) ** 2)
            return 92 if part == "shortening" else 70
        xs = [x0 + (x1 - x0) * k / 90 for k in range(91)]
        for grow, fill, edge in ((25, "#d8705f", "#7d2f24"), (13, "#e9937f", None), (0, "#fbe3da", "#a8503f")):
            ring = [(x, y - half(x) - grow) for x in xs] + [(x, y + half(x) + grow) for x in reversed(xs)]
            c.solid(ring, fill, depth=16 if grow == 25 else 0, shadow=5 if grow == 25 else 0, width=2.4 if edge else 0.1, edge=edge or fill)
        step = 14 if part != "shortening" else 9.6
        n = int((x1 - x0) / step)
        for k in range(1, n):                              # rings of the circular muscle seen on the cut edge
            x = x0 + step * k
            for side in (-1, 1):
                squeezed = half(x) < 50
                c.solid(ellipse(x, y + side * (half(x) + 6.5), 4.6, 5.6), "#8a261a" if squeezed else "#c9604f", depth=3, width=1)
        food = "#a8803a"
        if part == "peristalsis":
            c.solid(smooth([(px + 250, y - 30), (px + 330, y - 66), (px + 424, y - 44), (px + 452, y), (px + 424, y + 44), (px + 330, y + 66), (px + 250, y + 30), (px + 238, y)], True),
                    food, depth=30, width=2.2)
            c.arrow([(px + 240, py + 60), (px + 392, py + 60)], 9, LEADER, 34)
        elif part == "segmentation":
            for k in range(5):
                x = px + 44 + 123 * k
                a, b = max(x - 38, x0 + 6), min(x + 38, x1 - 6)
                if b - a > 20:
                    c.solid(rounded(a, y - 46, b, y + 46, min(22, (b - a) / 2 - 1)), food, depth=24, width=2.2)
            for k in range(4):
                x = px + 44 + 61.5 + 123 * k
                for side in (-1, 1):
                    c.arrow([(x, y + side * 136), (x, y + side * 66)], 7, LEADER, 26)
        elif part == "shortening":
            for k in range(6):
                c.solid(ellipse(px + 176 + 47 * k, y + (22 if k % 2 else -22), 27, 23, 20 * k), food, depth=14, width=2)
            for a, b in ((px + 48, px + 112), (px + 540, px + 476)):
                c.arrow([(a, y), (b, y)], 9, LEADER, 32)
        else:
            for k in range(9):
                c.solid(ellipse(px + 84 + 51 * k, y + (19 if k % 2 else -17), 25, 20, 25 * k), food, depth=13, width=2)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q88: a myosin head on actin --------------------------------------------

def make_cross_bridges(spec) -> Path:
    from otk.sets._support.action_diagrams import BRIDGES
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        load, bound = BRIDGES[part]
        y = py + 118
        for k in range(15):                                # two twisted strands of actin
            x = px + 48 + 35 * k
            for side in (-1, 1):
                dy = side * 15 * math.cos(k * math.pi / 5)
                c.solid(ellipse(x, y + dy, 20, 19), "#8fb8e0" if side < 0 else "#6f9fd0", depth=12, shadow=1, width=2, edge="#2f5f94")
        for k in range(2):                                 # the open binding places
            c.solid(ellipse(px + 293 + 105 * (k - 0.5) * 0 + (0 if k == 0 else 140), y + 22, 9, 6), "#f0c04a", depth=3, width=1.6)
        c.solid(rounded(px + 30, py + 316, px + 548, py + 352, 17), "#d8705f", depth=16, shadow=3, width=2.8, edge="#7d2f24")
        for k in range(12):
            c.line([(px + 50 + 42 * k, py + 320), (px + 72 + 42 * k, py + 348)], 2.6, "#a8453a", 0.6)
        tilt = {"rigor": 42, "stroke": 42, "released": 28, "cocked": -8}[part]
        hx = px + 293 if part != "released" else px + 262
        hy = y + 62 if bound else y + 88
        foot = (px + 210, py + 318)
        neck = (hx - 34 * math.sin(math.radians(-tilt + 20)) * 1.0 - 14, hy + 58)
        c.line([foot, neck], 25, "#7d2f24")
        c.tube([foot, neck], 19, "#e08a78", depth=9)
        c.line([neck, (hx, hy)], 25, "#7d2f24")
        c.tube([neck, (hx, hy)], 19, "#e08a78", depth=9)
        c.solid(place(smooth([(-34, 34), (-46, 4), (-30, -32), (4, -42), (36, -24), (42, 10), (22, 38), (-6, 46)], True), hx, hy, tilt), "#e0705e", depth=28, shadow=3, width=2.8,
                edge="#7d2f24")
        colours = {"ATP": "#f0b92e", "ADP": "#f0b92e", "Pi": "#8fcf7a"}
        if load == "nothing":
            c.solid(ellipse(hx + 2, hy + 4, 15, 13), "#8a3a2c", depth=0, width=2)
            c.text(px + 450, py + 236, "no ATP", 28, "#a8321f")
        else:
            for k, word in enumerate(load.split(" + ")):
                wx = hx + (66 if k == 0 else 128)
                c.solid(rounded(wx - 34, hy - 6, wx + 34, hy + 34, 15) if word != "Pi" else ellipse(wx - 2, hy + 14, 23, 21), colours[word], depth=12, shadow=2, width=2.2)
                c.text(wx - (2 if word == "Pi" else 0), hy + 14, word, 23)
        if part == "stroke":
            c.arrow([(px + 420, py + 54), (px + 262, py + 54)], 9, LEADER, 34)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q89: thyroid tissue ----------------------------------------------------

def make_thyroid_tissue(spec) -> Path:
    c = Canvas(1200, 820)
    c.shape(rounded(20, 20, 1000, 800, 24), "#fbe9e4", depth=0, shadow=6)
    rng = Random(89)

    def follicle(x, y, rx, ry, cells, seed):
        for k in range(cells):
            a0, a1 = 2 * math.pi * k / cells, 2 * math.pi * (k + 1) / cells
            c.solid([(x + (rx + d) * math.cos(a), y + (ry + d) * math.sin(a)) for d, a in ((0, a0), (0, (a0 + a1) / 2), (0, a1), (46, a1), (46, (a0 + a1) / 2), (46, a0))],
                    "#efa3b4", depth=12, width=2.2, edge="#9c4a62")
            a = (a0 + a1) / 2
            c.solid(ellipse(x + (rx + 23) * math.cos(a), y + (ry + 23) * math.sin(a), 12, 11), NUCLEUS, depth=7, width=1.5)
        c.solid(ellipse(x, y, rx + 1, ry + 1), "#f3c97a", depth=30, width=2.4, edge="#a8702a")
        for k in range(4):
            a = seed + 1.7 * k
            c.shape(ellipse(x + rx * 0.5 * math.cos(a), y + ry * 0.5 * math.sin(a), 13, 7, 40 * k), "#fbe3b0", depth=0)
    follicle(270, 250, 126, 116, 24, 1)
    follicle(724, 236, 130, 110, 24, 2)
    follicle(226, 612, 96, 92, 20, 3)
    follicle(766, 600, 124, 104, 23, 4)
    # Capillaries between the follicles.
    for path in ([(500, 44), (506, 160), (470, 300), (500, 420), (452, 560), (468, 776)], [(500, 420), (620, 432), (820, 418), (976, 428)]):
        c.line(smooth(path), 45, "#8a3226")
        c.tube(smooth(path), 38, "#e58474", depth=16)
        for px, py in smooth(path)[4::7]:
            c.solid(ellipse(px, py, 14, 10, rng.uniform(-50, 50)), "#c0392b", depth=6, width=1.4)
    # Pale cells in the gaps, with grains of another hormone.
    for x, y in ((566, 512), (560, 590), (584, 668), (398, 456), (396, 726)):
        c.solid(blob(x, y, 40, 35, 0.05, int(x)), "#cfe3f4", depth=16, shadow=1, width=2.4, edge="#4a7aa8")
        c.solid(ellipse(x - 6, y - 3, 13, 12), NUCLEUS, depth=7, width=1.5)
        for k in range(8):
            a = 0.8 * k
            c.shape(ellipse(x - 4 + 26 * math.cos(a), y - 2 + 22 * math.sin(a), 3.6, 3.6), "#2f5fa8", depth=0)
    tips = {"follicle_cell": ((876, 214), (1100, 150)), "colloid": ((800, 270), (1100, 290)), "c_cell": ((420, 744), (324, 764)), "capillary": ((930, 424), (1100, 430))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q90: which gland is at fault -------------------------------------------

def make_hormone_axis(spec) -> Path:
    from otk.sets._support.action_diagrams import AXIS_FAULTS
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        c.text(px + 420, py + 36, "blood level (healthy = 100)", 19, "#5b6876")
        x0, scale = px + 316, 1.02
        for value in (0, 100, 200):
            x = x0 + scale * value
            c.line([(x, py + 62), (x, py + 338)], 3 if value == 100 else 1.8, "#8b98a6" if value == 100 else "#d5dbe2")
            c.text(x, py + 360, str(value), 21, "#5b6876")
        for k, (gland, hormone, colour, value) in enumerate(zip(("Hypothalamus", "Pituitary", "Thyroid"), ("TRH", "TSH", "T₄"), ("#8c6bb8", "#4f8fc4", "#d9704a"),
                                                              AXIS_FAULTS[part])):
            y = py + 112 + 94 * k
            c.solid(rounded(px + 30, y - 31, px + 206, y + 31, 16), mix(colour, "#ffffff", 0.68), depth=12, shadow=3, width=2.6, edge=mix(colour, "#101820", 0.3))
            c.text(px + 118, y, gland, 19)
            if k < 2:
                c.arrow([(px + 118, y + 34), (px + 118, y + 64)], 6, LEADER, 22)
            c.text(px + 262, y, hormone, 24, mix(colour, "#101820", 0.35))
            c.solid(rounded(x0, y - 21, x0 + scale * value, y + 21, 7), colour, depth=13, shadow=3, width=2.2)
        c.line([(x0, py + 62), (x0, py + 338)], 4, INK)
    _letters(c, corners)
    return c.save(spec.asset_id)
