"""Secondary tissues, cells of a leaf, four stems, year rings and cells of xylem and phloem.

Drawn with the illustration kit from ``otk.sets._support.wood_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from .illustration import INK, LEADER, Canvas, ellipse, mix, place, rounded, smooth
from .plant_pictures import _dicot_stem, _monocot_stem, _skin, _tissue
from .process_pictures import _letters, _panels

WOOD, WOOD_EDGE = "#e3b277", "#8a5a26"


def _block(c: Canvas, x0, y0, x1, y1, fill, edge, r=5, width=1.8, depth=9) -> None:
    c.solid(rounded(x0, y0, x1, y1, min(r, (x1 - x0) / 2, (y1 - y0) / 2)), fill, depth=depth, width=width, edge=edge)


# ---- Q46: what the two cambia make ------------------------------------------

def make_secondary_tissues(spec) -> Path:
    c = Canvas(1200, 800)
    x0, x1 = 90, 830
    rng = Random(46)
    c.shape(rounded(x0 - 8, 22, x1 + 8, 782, 14), "#ffffff", depth=0, shadow=6)

    def rows(top, tall, count, wide, fill, edge, r, living=False, shift=False, depth=8):
        for row in range(count):
            y = top + tall * row
            n = round((x1 - x0) / wide)
            step = (x1 - x0) / n
            for k in range(n):
                left = x0 + step * k
                _block(c, left + 0.8, y + 0.8, left + step - 0.8, y + tall - 0.8, fill, edge, r, depth=depth)
                if living:
                    cx, cy = left + step / 2, y + tall / 2
                    c.solid(ellipse(cx + rng.uniform(-9, 9), cy + rng.uniform(-5, 5), 6.5, 6.5), "#8f6bb8", depth=4, width=1.2)
                    c.shape(ellipse(cx + 15, cy + rng.uniform(-6, 6), 5, 3.6), "#5f9e48", depth=2)
                    c.shape(ellipse(cx - 16, cy + rng.uniform(-6, 6), 5, 3.6), "#5f9e48", depth=2)
    rows(30, 27, 5, 57, "#b07a4a", "#5f3a1c", 4)            # cork: empty, thick-walled, in files
    rows(165, 17, 1, 57, "#f2a65c", "#a85a14", 4)           # cork cambium
    rows(182, 37, 3, 57, "#dcebbd", "#7a9a52", 12, living=True)
    # Secondary phloem: sieve tubes with companion cells.
    c.shape([(x0, 293), (x1, 293), (x1, 440), (x0, 440)], "#cfe0f0", depth=0)
    for row in range(4):
        for k in range(17):
            cx, cy = x0 + 24 + 43.6 * k + (18 if row % 2 else 0), 312 + 36 * row
            if cx > x1 - 28:
                continue
            c.solid(ellipse(cx, cy, 15.5, 14.5), "#eef6fc", depth=8, width=2.2, edge="#3f6fae")
            c.solid(ellipse(cx + 19, cy + 9, 6.5, 8), "#8fb3dc", depth=4, width=1.5, edge="#3f6fae")
    rows(440, 17, 1, 57, "#f2a65c", "#a85a14", 4)           # vascular cambium
    # Secondary xylem: wide vessels among fibres.
    c.shape([(x0, 457), (x1, 457), (x1, 774), (x0, 774)], WOOD, depth=0)
    for row in range(17):
        for k in range(41):
            cx, cy = x0 + 9 + 18.3 * k + (9 if row % 2 else 0), 467 + 18.6 * row
            if cx < x1 - 6:
                c.solid(ellipse(cx, cy, 7.4, 7.4), "#fbe9cf", depth=3, width=2.4, edge=WOOD_EDGE)
    for cx, cy, r in ((160, 540, 39), (290, 500, 33), (392, 584, 42), (536, 516, 37), (668, 590, 41), (776, 506, 32), (246, 672, 41), (506, 700, 39), (752, 712, 36),
                      (128, 726, 32), (376, 734, 29), (632, 716, 30)):
        c.solid(ellipse(cx, cy, r, r), "#fdf7ec", depth=20, width=7, edge="#a8672c")
    c.outline(rounded(x0 - 2, 28, x1 + 2, 776, 4), 3.4, "#5f3a1c")
    for y, words in ((173, "Cork cambium"), (448, "Vascular cambium")):
        c.line([(x1 + 6, y), (x1 + 44, y)], 4, "#a85a14")
        c.text(x1 + 52 + len(words) * 8.6, y, words, 26, "#a85a14")
    tips = {"cork": ((740, 98), (910, 80)), "phelloderm": ((746, 236), (910, 262)), "phloem": ((752, 372), (910, 360)), "xylem": ((750, 640), (910, 640))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    c.arrow([(1110, 720), (1110, 540)], 7, "#7d8a99", 28)
    c.text(1110, 510, "outside", 25, "#5b6876")
    return c.save(spec.asset_id)


# ---- Q47: cells of a leaf ---------------------------------------------------

def make_leaf_cells(spec) -> Path:
    c = Canvas(1200, 820)
    x0, x1, top = 80, 1010, 190
    c.shape(rounded(x0, top, x1, 700, 10), "#eef6de", depth=0, shadow=6)
    rng = Random(47)

    def grains(cx, cy, rx, ry, count):
        for k in range(count):
            a = 2 * math.pi * k / count
            c.solid(ellipse(cx + rx * math.cos(a), cy + ry * math.sin(a), 8.5, 5.6, math.degrees(a) + 90), "#4f963c", depth=5, width=1.1)
    for x in (236, 470, 872):                               # hairs on the upper epidermis
        c.solid(smooth([(x - 17, top + 6), (x - 9, top - 40), (x + 4, top - 104), (x + 24, top - 146), (x + 12, top - 90), (x + 11, top - 34), (x + 17, top + 6)],
                       True), "#f3f0d0", depth=11, width=2.2, edge="#94a067")
    for k in range(15):
        _block(c, x0 + 62 * k + 1, top, x0 + 62 * k + 61, top + 46, "#f3f3d6", "#94a067", 12, 2.2, 12)
    c.line([(x0, top - 1), (x1, top - 1)], 6, "#d9bb58")
    for k in range(19):
        left = x0 + 49 * k
        _block(c, left + 1.5, top + 49, left + 47.5, top + 199, "#b9dc93", "#5d8a43", 15, 2.2, 13)
        grains(left + 24.5, top + 124, 13, 55, 9)
    for row in range(3):
        for k in range(12):
            cx, cy = x0 + 48 + 79 * k + 30 * (row % 2) + rng.uniform(-7, 7), top + 240 + 72 * row + rng.uniform(-6, 6)
            if math.hypot(cx - 560, cy - 480) < 150 or cx > x1 - 34 or (row == 2 and 210 < cx < 330):
                continue
            c.solid(ellipse(cx, cy, 35, 28, rng.uniform(-40, 40)), "#c5e3a4", depth=13, width=2.2, edge="#5d8a43")
            grains(cx, cy, 20, 15, 5)
    # The vein in its sheath of large cells.
    vx, vy = 560, 480
    for k in range(13):
        a = 2 * math.pi * k / 13
        c.solid(ellipse(vx + 88 * math.cos(a), vy + 88 * math.sin(a), 24, 21, math.degrees(a) + 90), "#8fcf9f", depth=12, width=2.4, edge="#2f7d4f")
    c.solid(ellipse(vx, vy, 68, 68), "#fbf6e6", depth=6, width=2)
    for dx, dy, r in ((-24, -30, 15), (9, -38, 14), (38, -20, 12), (-4, -8, 13), (24, 2, 10), (-32, 2, 10)):
        c.solid(ellipse(vx + dx, vy + dy, r, r), "#f3b6ab", depth=7, width=3.4, edge="#b3473a")
    for dx, dy in ((-34, 26), (-15, 24), (4, 24), (23, 26), (-22, 44), (-3, 44), (16, 44)):
        c.solid(ellipse(vx + dx, vy + dy, 9, 9), "#b5cff0", depth=5, width=2, edge="#3f6fae")
    # Lower epidermis with a stoma: two guard cells between two subsidiary cells.
    low = 654
    for k in range(15):
        left = x0 + 62 * k
        if 180 < left + 31 < 350:
            continue
        _block(c, left + 1, low, left + 61, low + 46, "#f3f3d6", "#94a067", 12, 2.2, 12)
    gx = 266
    for side in (-1, 1):
        c.solid(smooth([(gx + side * 44, low + 2), (gx + side * 82, low + 4), (gx + side * 82, low + 44), (gx + side * 50, low + 44), (gx + side * 40, low + 24)], True),
                "#f7dfa0", depth=11, width=2.4, edge="#b08a2e")
        c.solid(ellipse(gx + side * 26, low + 18, 17, 24, side * 12), "#6fb04e", depth=11, width=2.6, edge="#2f6a22")
        for dy in (-8, 8):
            c.shape(ellipse(gx + side * 26, low + 18 + dy, 5, 4), "#3f7a30", depth=2)
    for a, b in ((x0, gx - 14), (gx + 14, x1)):
        c.line([(a, low + 48), (b, low + 48)], 6, "#d9bb58")
    tips = {"bundle_sheath": ((vx + 88, vy + 4), (1110, 470)), "guard": ((gx + 27, low + 20), (330, 772)), "hair": ((876, 104), (1010, 70)),
            "subsidiary": ((gx - 66, low + 26), (110, 772))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q48: four stems cut across ---------------------------------------------

def _hollow_stem(c: Canvas, x: float, y: float) -> None:
    _skin(c, x, y, 168, "#cfe0a8", False)
    _tissue(c, x, y, 92, 164, 8, 9, "#a8bd80")
    c.solid(ellipse(x, y, 92, 92), "#f6f9fb", depth=0, width=3.4, edge="#7f9a55")
    for r, count, size in ((112, 13, 1.0), (145, 24, 0.7)):
        for k in range(count):
            a = 360 * k / count
            fx, fy = place([(r, 0)], x, y, a)[0]

            def at(points):
                return place(points, fx, fy, a, size)
            c.solid(at(ellipse(0, 0, 18, 15)), "#f6f9e8", depth=4, edge="#6f8f45", width=2)
            for px, py, s in ((-3, -7, 5), (-3, 7, 5)):
                c.solid(at(ellipse(px, py, s, s)), "#f3b6ab", depth=2, width=1.8, edge="#b3473a")
            for px, py in ((8, -4), (8, 5)):
                c.solid(at(ellipse(px, py, 3.4, 3.4)), "#b5cff0", depth=2, width=1.4, edge="#3f6fae")


def _woody_stem(c: Canvas, x: float, y: float) -> None:
    c.solid(ellipse(x, y, 170, 170), "#7a5236", depth=16, shadow=4, width=4)
    c.solid(ellipse(x, y, 152, 152), "#e6c79c", depth=6, width=1.8, edge="#8a5a26")
    for k in range(90):
        a = 4 * k
        c.line(place([(134, 0), (148, 0)], x, y, a), 2, "#4f7fb5", 0.7)
    c.solid(ellipse(x, y, 131, 131), "#5f9a3c", depth=0, width=0.1)
    c.solid(ellipse(x, y, 126, 126), "#efcf97", depth=8, width=1.4, edge="#8a5a26")
    rng = Random(48)
    for inner, outer in ((90, 124), (56, 89), (24, 55)):
        for r, size in ((inner + 7, 5.4), (inner + 17, 4), (outer - 6, 2.4)):
            n = int(2 * math.pi * r / (size * 3.1))
            for k in range(n):
                a = 2 * math.pi * (k + rng.uniform(-0.15, 0.15)) / n
                c.solid(ellipse(x + r * math.cos(a), y + r * math.sin(a), size, size), "#fdf6e8", depth=2, width=1.3, edge="#a8672c")
        c.outline(ellipse(x, y, outer, outer), 3, "#8a5a26")
    c.solid(ellipse(x, y, 22, 22), "#f3ead0", depth=4, width=1.8, edge="#a98e4c")


def make_stem_kinds(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    draw = {"scattered": _monocot_stem, "ring": _dicot_stem, "woody": _woody_stem, "hollow": _hollow_stem}
    for part, (px, py) in zip(spec.parts, corners):
        draw[part](c, px + 300, py + 196)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q49: wood seen through a microscope ------------------------------------

def make_year_rings(spec) -> Path:
    from otk.sets._support.wood_diagrams import RING_WIDTHS
    c = Canvas(1200, 640)
    x0, top, low = 40, 150, 480
    c.shape([(x0, top), (x0 + sum(RING_WIDTHS), top), (x0 + sum(RING_WIDTHS), low), (x0, low)], WOOD, depth=0, shadow=6)
    left, starts = x0, []
    for year, wide in enumerate(RING_WIDTHS):
        starts.append(left)
        x, end = left + 3, left + wide
        while x < end - 5:                                 # cells shrink and their walls thicken towards the ring's end
            share = (x - left) / wide
            across = max(36 * (1 - share) ** 0.75, 8.5) * (0.9 if wide < 100 else 1)
            across = min(across, end - x)
            tall = 37 - 10 * share
            n = round((low - top) / tall)
            step = (low - top) / n
            wall = 2.2 + 3.4 * share
            for k in range(n):
                y = top + step * k
                shade = mix("#fdf6e8", "#d79a5c", share * 0.75)
                _block(c, x, y + 0.6, x + across - 0.6, y + step - 0.6, shade, mix("#b0783a", "#6b3f16", share), 7 if share < 0.5 else 3, wall, 6)
            x += across
        c.line([(end, top), (end, low)], 4.5, "#5f3410")
        left = end
    for y in (244, 392):                                   # rays
        c.shape([(x0, y - 4), (left, y - 4), (left, y + 4), (x0, y + 4)], "#d9a468", depth=3, alpha=0.9)
    c.outline(rounded(x0, top, left, low, 2), 4, "#5f3410")
    c.solid([(left + 2, top), (left + 20, top), (left + 20, low), (left + 2, low)], "#6fae4a", depth=8, width=2)
    c.solid([(left + 22, top), (left + 62, top), (left + 62, low), (left + 22, low)], "#8a5f38", depth=14, width=2.4)
    c.arrow([(x0, 602), (left + 62, 602)], 6, LEADER, 28)
    c.text(x0 + 70, 566, "Pith", 27)
    c.text(left - 10, 566, "Bark", 27)

    def brace(k, y):
        a, b = starts[k] + 6, starts[k] + RING_WIDTHS[k] - 6
        c.line([(a, y + 22), (a, y), (b, y), (b, y + 22)], 4.5, INK)
        return (a + b) / 2, y - 38
    dry, wet = RING_WIDTHS.index(min(RING_WIDTHS)), RING_WIDTHS.index(max(RING_WIDTHS))
    for i, part in enumerate(spec.parts):
        if part in ("dry_year", "wet_year"):
            c.badge(*brace(dry if part == "dry_year" else wet, 112), str(i + 1))
        elif part == "early_wood":
            c.label((starts[1] + 22, 320), (starts[1] + 30, 66), str(i + 1))
        else:
            c.label((starts[4] - 9, 320), (starts[4] - 60, 66), str(i + 1))
    return c.save(spec.asset_id)


# ---- Q50: four kinds of cell ------------------------------------------------

def make_conducting_cells(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    red, edge = "#eeb09a", "#a8472c"
    for part, (px, py) in zip(spec.parts, corners):
        x, y = px + 306, py + 196
        if part == "vessel_member":                        # wide barrels, open from end to end
            for k in range(3):
                t = y - 168 + 112 * k
                c.solid(rounded(x - 62, t, x + 62, t + 110, 16), red, depth=34, shadow=3, width=5, edge=edge)
                for row in range(4):
                    for j in range(5):
                        c.solid(ellipse(x - 40 + 20 * j + (5 if row % 2 else -5), t + 28 + 19 * row, 6.5, 4), "#fbe6dc", depth=2, width=1.4, edge=edge)
            for k in range(4):
                c.solid(ellipse(x, y - 168 + 112 * k, 50, 13), "#fdf6f0", depth=5, width=3.4, edge=edge)
        elif part == "tracheid":                           # narrow, pointed, joined only through pits
            for dx, dy in ((-66, 14), (0, -14), (66, 14)):
                c.solid(smooth([(x + dx, y + dy - 168), (x + dx + 26, y + dy - 104), (x + dx + 27, y + dy + 104), (x + dx, y + dy + 168),
                                (x + dx - 27, y + dy + 104), (x + dx - 26, y + dy - 104)], True), red, depth=20, shadow=3, width=5, edge=edge)
                for row in range(9):
                    py0 = y + dy - 112 + 28 * row
                    c.solid(ellipse(x + dx, py0, 10, 10), "#f8d8cb", depth=3, width=1.8, edge=edge)
                    c.shape(ellipse(x + dx, py0, 3.6, 3.6), "#7a2c18", depth=0)
        elif part == "parenchyma":                         # living, thin-walled, with starch
            for dx, dy, seed in ((-72, -74, 1), (64, -80, 2), (-66, 74, 3), (70, 70, 4)):
                cx, cy = x + dx, y + dy
                ring = [(cx + 76 * math.cos(math.radians(60 * k + 12 * math.sin(seed + k))), cy + 74 * math.sin(math.radians(60 * k + 12 * math.sin(seed + k))))
                        for k in range(6)]
                c.solid(smooth(ring, True, 5), "#e6f0cf", depth=22, shadow=2, width=2.6, edge="#7a9a52")
                c.solid(ellipse(cx, cy, 40, 36), "#f8fbf2", depth=12, width=1.6, edge="#a9c088")
                c.solid(ellipse(cx + 46, cy + 18, 14, 14), "#8f6bb8", depth=8, width=1.8)
                for a in (100, 150, 200, 250, 310):
                    c.solid(ellipse(cx + 54 * math.cos(math.radians(a)), cy + 52 * math.sin(math.radians(a)), 9, 7, a), "#ffffff", depth=5, width=1.6, edge="#8d8468")
        else:                                              # sieve tube with its companion cells
            for k in range(2):
                t = y - 168 + 169 * k
                c.solid(rounded(x - 66, t, x + 34, t + 166, 12), "#dcebf8", depth=26, shadow=3, width=3.4, edge="#3f6fae")
                for j in range(4):
                    c.line(smooth([(x - 46 + 21 * j, t + 22), (x - 52 + 21 * j, t + 80), (x - 44 + 21 * j, t + 144)]), 2.4, "#9dbfe0")
                c.solid(rounded(x + 40, t + 10, x + 84, t + 156, 14), "#a9c8ea", depth=16, width=3, edge="#3f6fae")
                c.solid(ellipse(x + 62, t + 62, 15, 21), "#8f6bb8", depth=9, width=1.8)
                for dy in (26, 104, 134):
                    c.solid(ellipse(x + 62, t + dy, 11, 7, 24), "#e08a4f", depth=5, width=1.4)
            for ty in (y - 168, y + 0.5, y + 167):
                for j in range(8):
                    _block(c, x - 65 + 12.4 * j, ty - 6, x - 56 + 12.4 * j, ty + 6, "#3f6fae", "#28507f", 3, 1.2, 3)
    _letters(c, corners)
    return c.save(spec.asset_id)
