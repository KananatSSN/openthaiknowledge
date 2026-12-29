"""Water's ways into a root, the pressure-flow model, tissue cultures, hormone tests and drought.

Drawn with the illustration kit from ``otk.sets._support.growth_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from .illustration import INK, LEADER, Canvas, blob, ellipse, place, rounded, smooth
from .plant_pictures import _soil
from .process_pictures import _letters, _panels

STALK, LEAF = "#79a653", "#5f9e48"
WATER = "#2f7fc4"


def _blade(c: Canvas, x, y, long, angle, wide=0.24, fill=LEAF) -> None:
    c.solid(place(smooth([(0, 0), (long * 0.35, -long * wide), (long, 0), (long * 0.35, long * wide)], True), x, y, angle), fill, depth=12, shadow=1, width=1.8)
    c.line(place([(long * 0.05, 0), (long * 0.88, 0)], x, y, angle), 2.2, "#3f7a30", 0.6)


# ---- Q51: two ways through a root -------------------------------------------

def make_root_paths(spec) -> Path:
    c = Canvas(1200, 720)
    y0, y1 = 130, 560
    _soil(c, 14, y0 - 20, 160, y1 + 20, 51)
    columns = [(150, 270, "#f4e3ae", "#a98e4c"), (270, 410, "#fbf5de", "#b9a262"), (410, 550, "#fbf5de", "#b9a262"), (550, 690, "#fbf5de", "#b9a262"),
               (690, 810, "#f8cf92", "#a06a22"), (810, 910, "#d5e8c4", "#5d8a43")]
    rows = 3
    tall = (y1 - y0) / rows
    c.shape(rounded(150, y0 - 8, 912, y1 + 8, 8), "#c9b06a", depth=0, shadow=5)
    for row in range(rows):
        top = y0 + tall * row
        for k, (a, b, fill, edge) in enumerate(columns):
            c.solid(rounded(a + 7, top + 7, b - 7, top + tall - 7, 20), fill, depth=16, width=3, edge=edge)
            c.solid(rounded(a + 25, top + 26, b - 25, top + tall - 58, 16), "#e3f1f9", depth=12, width=1.6, edge="#a9c6d8")
        for a, b, *_ in columns[1:]:                        # strands joining one cell to the next
            c.shape(rounded(a - 14, top + tall - 45, a + 14, top + tall - 29, 7), "#e9d79c", depth=0)
            c.line([(a - 13, top + tall - 45), (a + 13, top + tall - 45)], 2, "#a98e4c")
            c.line([(a - 13, top + tall - 29), (a + 13, top + tall - 29)], 2, "#a98e4c")
    c.solid(smooth([(160, y0 + tall + 20), (80, y0 + tall + 30), (36, y0 + tall + 46), (36, y0 + tall + 66), (80, y0 + tall + 84), (160, y0 + tall + 92)]), "#f4e3ae",
            depth=16, width=3, edge="#a98e4c")
    c.shape(rounded(150, y0 + tall + 24, 176, y0 + tall + 88, 4), "#f4e3ae", depth=0)
    for k in range(4):                                     # the waxy band in the walls of the endodermis
        yy = y0 + tall * k
        c.solid(rounded(730, yy - 12, 770, yy + 12, 5), "#a8321f", depth=8, width=2)
    c.solid(rounded(924, y0 - 10, 1050, y1 + 10, 14), "#e09a84", depth=16, shadow=5, width=3, edge="#8a3a22")
    c.shape(rounded(942, y0 - 2, 1032, y1 + 2, 8), "#e3f1fa", depth=24)
    for k in range(13):
        yy = y0 + 18 + 33 * k
        c.tube(smooth([(938, yy - 5), (965, yy + 5), (1010, yy + 5), (1036, yy - 5)], steps=6), 6, "#d08468", depth=4)
    c.arrow([(987, 470), (987, 196)], 13, WATER, 46)
    # The path in the walls (dashed), stopped at the band; the path through the cells.
    wall = y0 + tall
    for k in range(18):
        a = 178 + 30.5 * k
        c.line([(a, wall), (a + 18, wall)], 8, WATER)
    c.arrow([(690, wall), (726, wall)], 8, WATER, 26)
    c.arrow(smooth([(724, wall + 14), (728, wall + 60), (748, wall + 104)]), 6, WATER, 22)
    inside = y0 + 2 * tall - 37
    c.line(smooth([(52, y0 + tall + 56), (150, y0 + tall + 60), (210, inside), (270, inside)]) + [(912, inside)], 15, "#ffffff", 0.7)
    c.arrow(smooth([(52, y0 + tall + 56), (150, y0 + tall + 60), (210, inside), (270, inside)]) + [(934, inside)], 8, "#1f5f94", 30)
    for (a, b, *_), words in zip(((150, 270), (270, 690), (690, 810), (810, 910), (924, 1050)), ("Epidermis", "Cortex", "Endodermis", "Pericycle", "Vessel")):
        lift = 34 if words in ("Endodermis", "Epidermis") else 34
        c.text((a + b) / 2, y0 - 2 - lift - (34 if words == "Pericycle" else 0), words, 22, "#5b6876")
    tips = {"apoplast": ((478, wall), (478, 640)), "symplast": ((628, inside), (640, 640)), "casparian_strip": ((750, y0 + 3 * tall), (800, 650)),
            "xylem": ((1000, 330), (1120, 330))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q52: a model of flow in phloem -----------------------------------------

def make_flow_model(spec) -> Path:
    c = Canvas(1200, 760)
    glass = "#7d9bb0"
    left, right = 290, 910
    # The upper tube joins the two bulbs; the lower one joins the two baths.
    def pipe(points, inner):
        c.tube(smooth(points, steps=10), 54, glass, depth=12, shadow=4)
        c.tube(smooth(points, steps=10), 42, inner, depth=16)
    pipe([(left, 600), (340, 676), (600, 690), (860, 676), (right, 600)], "#cfe8f7")
    for x in (left, right):
        c.solid(rounded(x - 170, 300, x + 170, 640, 30), "#dff0fa", depth=26, shadow=6, width=4, edge=glass)
        c.shape(rounded(x - 160, 300, x + 160, 344, 10), "#f7fbfe", depth=0)
        c.line([(x - 164, 344), (x + 164, 344)], 3, "#8fbcd8")
    pipe([(left, 390), (left, 290), (left, 190), (350, 130), (600, 122), (850, 130), (right, 190), (right, 290), (right, 390)], "#f7e3b8")
    rng = Random(52)
    for x, count in ((left, 46), (right, 7)):
        c.solid(ellipse(x, 480, 108, 108), "#f9e8c4" if count > 10 else "#fdf6e6", depth=40, shadow=3, width=2)
        for k in range(48):                                # a membrane that lets only water through
            a0 = 7.5 * k
            c.line([(x + 109 * math.cos(math.radians(a)), 480 + 109 * math.sin(math.radians(a))) for a in (a0, a0 + 2.2, a0 + 4.4)], 7, "#8a6a3a")
        spots = []
        while len(spots) < count:
            a, r = rng.uniform(0, 2 * math.pi), 90 * math.sqrt(rng.random())
            p = (x + r * math.cos(a), 480 + r * math.sin(a))
            if all(math.dist(p, q) > 20 for q in spots) and math.dist(p, (x, 480)) > 36:
                spots.append(p)
        for px, py in spots:
            c.solid([(px + 9 * math.cos(math.radians(60 * j + 30)), py + 9 * math.sin(math.radians(60 * j + 30))) for j in range(6)], "#e08a3a", depth=6, width=1.4)
    for x, inward in ((left, True), (right, False)):       # water through the membrane
        for a in (150, 210, 30, -30):
            far, near = (152, 118) if inward else (100, 148)
            ends = [(x + r * math.cos(math.radians(a)), 480 + r * math.sin(math.radians(a))) for r in (far, near)]
            c.arrow(ends, 6, WATER, 22)
    c.arrow([(510, 123), (700, 123)], 10, "#a8641a", 38)
    c.arrow([(690, 690), (500, 690)], 10, WATER, 38)
    c.solid(ellipse(560, 340, 9, 9), "#e08a3a", depth=6, width=1.4)
    c.text(626, 340, "sucrose", 25)
    c.arrow([(544, 390), (578, 390)], 6, WATER, 22)
    c.text(620, 390, "water", 25)
    spots = {"source_bulb": (left, 480), "sink_bulb": (right, 480), "top_tube": (600, 64), "return_tube": (600, 626)}
    for i, part in enumerate(spec.parts):
        c.badge(*spots[part], str(i + 1), 31)
    c.line([(600, 94), (600, 104)], 3, LEADER)
    c.line([(600, 656), (600, 668)], 3, LEADER)
    return c.save(spec.asset_id)


# ---- Q58: plant tissue on four media ----------------------------------------

def make_tissue_cultures(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        x, base = px + 300, py + 360
        body = [(x - 42, py + 44), (x - 42, py + 116), (x - 160, base - 30), (x - 146, base), (x + 146, base), (x + 160, base - 30), (x + 42, py + 116), (x + 42, py + 44)]
        c.solid(body, "#eef6fa", depth=16, shadow=6, width=3.4, edge="#7d9bb0")
        c.solid([(x - 134, base - 84), (x - 158, base - 30), (x - 144, base - 3), (x + 144, base - 3), (x + 158, base - 30), (x + 134, base - 84)], "#f0e2b0", depth=18,
                width=1.8, edge="#b59a4c")
        top = base - 84
        if part == "roots":
            for dx, low, bend in ((-46, 62, -26), (-26, 72, -8), (-6, 76, 5), (16, 72, 10), (36, 66, 22), (52, 50, 34)):
                c.tube(smooth([(x + dx * 0.6, top - 8), (x + dx * 0.9, top + low * 0.5), (x + dx + bend, top + low)]), 8, "#fbf3dc", depth=5)
        if part == "shoots":
            for dx, high, lean in ((-44, 82, -16), (0, 112, 2), (42, 76, 16)):
                c.tube(smooth([(x + dx * 0.6, top - 10), (x + dx * 0.9 + lean * 0.4, top - high * 0.6), (x + dx + lean * 0.3, top - high)]), 10, STALK, depth=6)
                for side in (-1, 1):
                    _blade(c, x + dx * 0.9, top - high * 0.52, 38, -90 + side * 58, 0.26)
                    _blade(c, x + dx + lean * 0.3, top - high + 4, 40, -90 + side * 36, 0.26)
        if part == "no_growth":
            c.solid(rounded(x - 34, top - 15, x + 34, top + 5, 6), "#b9a07a", depth=8, shadow=2, width=2)
        else:
            size = 1.35 if part == "callus" else 0.72
            for dx, dy, r in ((-42, -10, 26), (-14, -26, 30), (22, -22, 31), (46, -6, 24), (4, -4, 34)):
                c.solid(blob(x + dx * size, top - 2 + dy * size, r * size, r * size * 0.86, 0.07, int(dx + 60)), "#dfe3a0", depth=18 * size, shadow=1, width=2, edge="#94964c")
        c.solid(rounded(x - 50, py + 24, x + 50, py + 60, 10), "#b9c4cf", depth=12, shadow=2, width=2.4)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q59: what each hormone does --------------------------------------------

def _pot(c: Canvas, x, base, size=1.0) -> None:
    c.solid([(x - 44 * size, base - 58 * size), (x + 44 * size, base - 58 * size), (x + 33 * size, base), (x - 33 * size, base)], "#c9764a", depth=18, shadow=4, width=2.4)
    c.solid(rounded(x - 50 * size, base - 72 * size, x + 50 * size, base - 52 * size, 6), "#d98a5c", depth=9, width=2.2)


def _banana(c: Canvas, x, y, fill, edge) -> None:
    for k, turn in enumerate((-20, 0, 20)):
        arc = smooth([(0, -96), (34, -62), (46, 0), (30, 62), (2, 92), (-8, 84), (6, 50), (10, 0), (2, -56), (-12, -88)], True)
        c.solid(place(arc, x - 26 + 26 * k, y + 6 - 3 * abs(k - 1), turn), fill, depth=16, shadow=2, width=2.2, edge=edge)
    c.solid(rounded(x - 34, y - 102, x + 8, y - 72, 8), "#7a6a34", depth=8, width=2)


def make_hormone_tests(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        one, two, base = px + 168, px + 440, py + 362
        c.arrow([(px + 278, py + 206), (px + 334, py + 206)], 8, LEADER, 30)
        if part == "auxin":                                # the tip holds back the side buds; cut it and they grow
            for x, cut in ((one, False), (two, True)):
                _pot(c, x, base)
                top = base - 236
                c.tube([(x, base - 70), (x, top)], 12, STALK, depth=8)
                for k, y in enumerate((base - 118, base - 164, base - 208)):
                    side = 1 if k % 2 else -1
                    _blade(c, x + 4 * side, y, 68, -18 if side > 0 else 198, 0.22)
                    if cut:
                        c.tube(smooth([(x + 5 * side, y - 8), (x + 26 * side, y - 28), (x + 34 * side, y - 58)]), 8, STALK, depth=5)
                        for turn in (-128, -90, -52):
                            _blade(c, x + 34 * side, y - 54, 32, turn, 0.26, "#8cc46a")
                    else:
                        c.solid(ellipse(x + 11 * side, y - 9, 6, 8), "#a9cf72", depth=4, width=1.4)
                if not cut:
                    for turn in (-122, -90, -58):
                        _blade(c, x, top + 6, 52, turn, 0.24, "#8cc46a")
                else:
                    c.solid(ellipse(x, top, 9, 4.5), "#e9dcae", depth=2, width=1.8)
        elif part == "gibberellin":                        # a dwarf grows tall
            for x, tall in ((one, 84), (two, 218)):
                _pot(c, x, base)
                c.tube([(x, base - 70), (x, base - 70 - tall)], 11, STALK, depth=8)
                for k in range(4):
                    side = 1 if k % 2 else -1
                    _blade(c, x + 4 * side, base - 82 - tall * 0.27 * k, 74, -14 if side > 0 else 194, 0.20)
                for turn in (-118, -62):
                    _blade(c, x, base - 68 - tall, 46, turn, 0.24, "#8cc46a")
        elif part == "ethylene":                           # green fruit ripens
            _banana(c, one, py + 206, "#8fb84c", "#4f6f22")
            _banana(c, two, py + 206, "#f4cf3f", "#a07c14")
        else:                                              # cut leaves: one treated spot stays green
            for x, treated in ((one, False), (two, True)):
                y = py + 330
                shape = smooth([(0, 0), (54, -60), (70, -130), (44, -210), (0, -262), (-44, -210), (-70, -130), (-54, -60)], True)
                c.tube([(x, y + 34), (x, y - 10)], 9, "#a9a052" if treated else STALK, depth=5)
                c.solid(place(shape, x, y), "#ecd05c" if treated else LEAF, depth=20, shadow=4, width=2.4)
                if treated:
                    c.solid(blob(x + 25, y - 140, 32, 42, 0.05, 9), LEAF, depth=6, width=0.1)
                for k in range(5):
                    for side in (-1, 1):
                        c.line([(x, y - 34 - 40 * k), (x + side * (46 - 5 * abs(k - 2)), y - 66 - 40 * k)], 2, "#6f8f34", 0.8)
                c.line([(x, y), (x, y - 250)], 4, "#6f8f34")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q60: abscisic acid in a dry week ---------------------------------------

def make_drought_aba(spec) -> Path:
    from otk.sets._support.growth_diagrams import ABA_DAYS, DROUGHT_STAGES
    c = Canvas(1200, 880)
    x0, x1, y0, y1 = 140, 1130, 520, 60

    def at(day, value):
        return x0 + (x1 - x0) * day / 10, y0 + (y1 - y0) * value / 108
    for a, b, fill in ((0, 2, "#e3f1fa"), (2, 7, "#fbeed6"), (7, 10, "#e3f1fa")):
        c.shape([at(a, 0), at(b, 0), at(b, 108), at(a, 108)], fill, depth=0)
    for day in range(11):
        c.line([at(day, 0), (at(day, 0)[0], y0 + 9)], 3, INK)
        c.text(at(day, 0)[0], y0 + 32, str(day), 24, "#5b6876")
    for day, words in ((1, "watered"), (4.5, "no water"), (8.5, "watered")):
        c.text(at(day, 0)[0] + (30 if day == 8.5 else 0), 92, words, 25, "#5b6876")
    c.line([at(0, 108), at(0, 0), at(10, 0)], 4, INK)
    c.text(66, 250, "ABA", 28)
    c.text(66, 284, "in leaf", 24)
    c.text(640, y0 + 74, "Day", 26)
    points = [at(k, v) for k, v in enumerate(ABA_DAYS)]
    path = points[:2] + smooth(points[1:8], steps=8) + smooth(points[7:], steps=8)
    c.line(path, 14, "#ffffff", 0.9)
    c.line(path, 8, "#b3383f")

    def height(day):
        low = int(day)
        return ABA_DAYS[low] + (ABA_DAYS[min(low + 1, 10)] - ABA_DAYS[low]) * (day - low)
    offs = {"watered": (0, -74), "drying": (-66, -44), "driest": (66, 14), "recovering": (74, -34)}
    droop = {"watered": 0, "drying": 0.45, "driest": 1.0, "recovering": 0.25}
    for part, day in DROUGHT_STAGES.items():
        tip = at(day, height(day))
        c.label(tip, (tip[0] + offs[part][0], tip[1] + offs[part][1]), str(spec.parts.index(part) + 1))
        # The same plant on that day.
        x, sag, base = at({"driest": 6.4, "recovering": 9}.get(part, day), 0)[0], droop[part], 856
        _pot(c, x, base, 0.86)
        fill = "#8f9a4a" if sag == 1 else "#84a34c" if sag > 0.4 else LEAF
        tip = (x + 44 * sag, base - 196 + 34 * sag)
        c.tube(smooth([(x, base - 60), (x - 2, base - 120), tip]), 9, STALK, depth=6)
        for k, share in enumerate((0.25, 0.55, 0.85)):
            side = 1 if k % 2 else -1
            sx, sy = x + 44 * sag * share ** 2, base - 60 + (tip[1] - base + 60) * share
            _blade(c, sx, sy, 66, (-24 + 96 * sag) if side > 0 else (204 - 96 * sag), 0.23 - 0.08 * sag, fill)
        for turn in (-116, -64):
            _blade(c, *tip, 44, turn + 120 * sag, 0.24 - 0.08 * sag, fill)
    return c.save(spec.asset_id)
