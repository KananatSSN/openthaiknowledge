"""Skeletons, survival curves, growing yeast, an orchard's food chain and close partners.

Drawn with the illustration kit from ``otk.sets._support.census_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, LEADER, Canvas, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels


# ---- Q111: kinds of skeleton ------------------------------------------------

def make_skeleton_kinds(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    bone, bone_edge = "#f7f0dc", "#8a7a50"
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 300, py + {"starfish": 172, "crab": 186}.get(part, 200)
        if part == "starfish":
            def star(scale, dx=0.0, dy=0.0):
                points = []
                for k in range(5):
                    for off, r in ((-26, 74), (-9, 158), (0, 176), (9, 158), (26, 74)):
                        a = math.radians(-90 + 72 * k + off)
                        points.append((cx + dx + scale * r * math.cos(a), cy + 12 + dy + scale * r * math.sin(a)))
                return smooth(points, True)
            c.solid(star(1.0), "#e8865a", depth=26, shadow=6, width=3, edge="#8a3a1a")
            c.solid(star(0.84), "#fbe3d4", depth=0, width=2.2, edge="#8a3a1a")
            for k in range(5):                             # plates under the skin
                a = math.radians(-90 + 72 * k)
                for j in range(6):
                    r = 46 + 18 * j
                    for side in ((-1, 0, 1) if j < 3 else (-0.55, 0.55) if j < 5 else (0,)):
                        x = cx + r * math.cos(a) - side * (21 - 2.4 * j) * math.sin(a)
                        y = cy + 12 + r * math.sin(a) + side * (21 - 2.4 * j) * math.cos(a)
                        c.solid(rounded(x - 8, y - 7, x + 8, y + 7, 4), bone, depth=5, width=1.8, edge=bone_edge)
            c.solid(ellipse(cx, cy + 12, 25, 25), bone, depth=8, width=2, edge=bone_edge)
        elif part == "crab":
            shell, dark = "#d9543f", "#6a1a10"
            for side in (-1, 1):
                for k in range(4):
                    knee = (cx + side * (166 + 12 * k), cy - 6 + 34 * k)
                    foot = (cx + side * (206 - 4 * k), cy + 66 + 32 * k)
                    for a, b, wide in (((cx + side * 84, cy + 14 + 14 * k), knee, 17), (knee, foot, 11)):
                        c.line([a, b], wide + 5, dark)
                        c.tube([a, b], wide, shell, depth=7)
                c.line([(cx + side * 90, cy - 20), (cx + side * 160, cy - 76)], 29, dark)
                c.tube([(cx + side * 90, cy - 20), (cx + side * 160, cy - 76)], 23, shell, depth=10)
                c.solid(smooth([(cx + side * 146, cy - 70), (cx + side * 188, cy - 84), (cx + side * 206, cy - 128), (cx + side * 186, cy - 164), (cx + side * 182, cy - 122),
                                (cx + side * 166, cy - 112), (cx + side * 152, cy - 158), (cx + side * 130, cy - 120)], True), shell, depth=16, shadow=2, width=2.8, edge=dark)
                c.line([(cx + side * 30, cy - 56), (cx + side * 34, cy - 88)], 7, dark)
                c.solid(ellipse(cx + side * 34, cy - 92, 10, 10), "#2a2f36", depth=5, width=1.6)
            c.solid(smooth([(cx - 128, cy - 14), (cx - 84, cy - 58), (cx, cy - 68), (cx + 84, cy - 58), (cx + 128, cy - 14), (cx + 92, cy + 60), (cx, cy + 82), (cx - 92, cy + 60)], True), shell,
                    depth=40, shadow=6, width=4, edge=dark)
            for dx, dy in ((-50, -14), (0, -26), (50, -14), (-26, 24), (26, 24)):
                c.solid(ellipse(cx + dx, cy + dy, 9, 7), mix(shell, "#ffffff", 0.35), depth=4, width=1)
        elif part == "earthworm":
            path = smooth([(px + 56, py + 286), (px + 140, py + 200), (px + 236, py + 214), (px + 330, py + 270), (px + 430, py + 226), (px + 520, py + 116)], steps=16)
            c.line(path, 75, "#8a4236")
            c.line(path, 69, "#dc9484")
            c.line(path, 49, "#8a4236")
            c.line(path, 45, "#d3e8f6")
            c.line(path, 17, "#8a6a34")
            c.line(path, 13, "#d9b46a")
            for k in range(4, len(path) - 3, 5):
                (ax, ay), (bx, by) = path[k - 1], path[k + 1]
                size = math.hypot(bx - ax, by - ay)
                nx, ny = -(by - ay) / size, (bx - ax) / size
                x, y = path[k]
                for side in (-1, 1):
                    c.line([(x + side * 8 * nx, y + side * 8 * ny), (x + side * 36 * nx, y + side * 36 * ny)], 3.6, "#8a4236")
            c.text(px + 190, py + 128, "fluid", 25, "#2f6f94")
            c.line([(px + 200, py + 144), (px + 226, py + 194)], 2.6, LEADER)
        else:
            c.solid(smooth([(px + 66, cy), (px + 26, cy - 72), (px + 54, cy - 4), (px + 26, cy + 72)], True), "#dbe7ef", depth=6, width=2.4, edge="#6b8496")
            c.solid(smooth([(px + 54, cy), (px + 160, cy - 62), (px + 300, cy - 98), (px + 440, cy - 78), (px + 540, cy + 4), (px + 440, cy + 76), (px + 300, cy + 92), (px + 160, cy + 54)], True),
                    "#dbe7ef", depth=14, shadow=5, width=3, edge="#6b8496")
            c.line([(px + 70, cy), (px + 400, cy)], 13, bone_edge)
            c.line([(px + 70, cy), (px + 400, cy)], 8, bone)
            for k in range(17):
                x = px + 104 + 17.5 * k
                tall = 26 + 44 * math.sin(math.pi * (k + 1) / 19)
                for side in (-1, 1):
                    line = smooth([(x, cy), (x - 10, cy + side * tall * 0.6), (x - 24, cy + side * tall)], steps=5)
                    c.line(line, 6.5, bone_edge)
                    c.line(line, 3.6, bone)
                c.solid(ellipse(x, cy, 6, 9), bone, depth=4, width=1.6, edge=bone_edge)
            c.solid(smooth([(px + 392, cy - 44), (px + 460, cy - 50), (px + 528, cy + 4), (px + 474, cy + 18), (px + 520, cy + 22), (px + 460, cy + 48), (px + 396, cy + 40)], True), bone, depth=16,
                    width=2.8, edge=bone_edge)
            c.solid(ellipse(px + 458, cy - 14, 17, 17), "#6b8496", depth=0, width=2.2)
        words = {"starfish": "plates under the skin", "crab": "shell outside the body", "earthworm": "no hard parts", "fish": "bones inside the body"}[part]
        c.text(cx, py + 366, words, 22, "#4a5765")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q113: survival curves --------------------------------------------------

def make_survival_curves(spec) -> Path:
    from otk.sets._support.census_diagrams import survivors
    c = Canvas(1200, 820)
    left, right, top, base = 150, 1090, 70, 690

    def at(age, count):
        return left + (right - left) * age / 100, base - (base - top) * math.log10(count) / 3
    for power, words in ((0, "1"), (1, "10"), (2, "100"), (3, "1,000")):
        _, y = at(0, 10 ** power)
        c.line([(left, y), (right, y)], 1.8, "#d9dfe6")
        c.text(left - 48, y, words, 26)
    for age in (0, 25, 50, 75, 100):
        x, _ = at(age, 1)
        c.line([(x, top), (x, base)], 1.8, "#d9dfe6")
        c.text(x, base + 32, str(age), 26)
    colours = {"late_loss": "#3f7fc4", "steady_loss": "#3f9a5a", "early_loss": "#d9543f", "stepped_loss": "#8c5fc0"}
    for kind, colour in colours.items():
        c.line([at(k / 4, max(1, survivors(kind, k / 4))) for k in range(401)], 7, colour)
    c.line([(left, top - 16), (left, base), (right + 16, base)], 4, INK)
    c.text(290, 30, "Survivors of 1,000 born", 27)
    c.text(620, base + 84, "Age (% of the longest life)", 27)
    tips = {"late_loss": (84, (1130, 60)), "steady_loss": (62, (650, 570)), "early_loss": (17, (300, 480)), "stepped_loss": (36, (520, 170))}
    for i, part in enumerate(spec.parts):
        age, where = tips[part]
        c.label(at(age, survivors(part, age)), where, str(i + 1))
    return c.save(spec.asset_id)


# ---- Q114: yeast in a flask -------------------------------------------------

def make_yeast_growth(spec) -> Path:
    from otk.sets._support.census_diagrams import YEAST_HOURS, YEAST_LIMIT, yeast
    c = Canvas(1200, 880)
    left, right, top, base = 140, 1130, 60, 560

    def at(hour, cells):
        return left + (right - left) * hour / 18, base - (base - top) * cells / 760
    for cells in range(0, 701, 100):
        _, y = at(0, cells)
        c.line([(left, y), (right, y)], 1.8, "#d9dfe6")
        c.text(left - 42, y, str(cells), 24)
    for hour in range(0, 19, 2):
        x, _ = at(hour, 0)
        c.text(x, base + 28, str(hour), 24)
    curve = [at(k / 10, yeast(k / 10)) for k in range(181)]
    c.shape(curve + [(right, base), (left, base)], "#f3e0b4", depth=0, alpha=0.7)
    c.line(curve, 8, "#b9791e")
    _, y = at(0, YEAST_LIMIT)
    for k in range(33):
        c.line([(left + 30 * k, y), (left + 30 * k + 17, y)], 3, "#d9543f")
    c.line([(left, top - 10), (left, base), (right, base)], 4, INK)
    c.text(250, 26, "Number of yeast cells", 26)
    c.text(932, base + 62, "Time (hours)", 25)
    for hour in YEAST_HOURS.values():                      # the flask at each marked time
        x, on = at(hour, yeast(hour))
        c.line([(x, on), (x, base)], 2.4, "#9aa7b5")
        c.line([(x, base + 46), (x, 634)], 2.4, "#9aa7b5")
        c.solid(smooth([(x - 13, 640), (x - 14, 690), (x - 62, 790), (x - 50, 820), (x + 50, 820), (x + 62, 790), (x + 14, 690), (x + 13, 640)], False) + [(x - 13, 640)], "#eef5fb", depth=12,
                shadow=4, width=3, edge="#5f7488")
        c.shape(smooth([(x - 40, 742), (x - 57, 790), (x - 47, 814), (x + 47, 814), (x + 57, 790), (x + 40, 742)]) + [(x - 40, 742)], "#f6e6b9", depth=0)
        count = max(2, round(34 * yeast(hour) / YEAST_LIMIT))
        for k in range(count):
            row = k % 4
            spot = (0.12 + 0.618 * (k // 4) + 0.29 * row) % 1
            wide = 37 + 4.5 * row
            c.solid(ellipse(x - wide + 2 * wide * spot, 756 + 15 * row, 6.4, 5.4), "#c98a2e", depth=4, width=1.2)
        c.solid(rounded(x - 21, 632, x + 21, 646, 5), "#cfdde9", depth=4, width=2.2, edge="#5f7488")
    places = {"slow_start": (-30, -110), "fastest": (-120, -60), "slowing": (100, 90), "level": (-20, 120)}
    for i, part in enumerate(spec.parts):
        hour = YEAST_HOURS[part]
        x, on = at(hour, yeast(hour))
        dx, dy = places[part]
        c.label((x, on), (x + dx, on + dy), str(i + 1))
    return c.save(spec.asset_id)


# ---- Q116: hawks in an orchard ----------------------------------------------

def _hawk(c: Canvas, x, y, s) -> None:
    brown, dark = "#9c6a3a", "#4a2c14"

    def put(points):
        return [(x + s * u, y + s * v) for u, v in points]
    for side in (-1, 1):
        c.solid(put(smooth([(side * 6, -10), (side * 40, -36), (side * 84, -34), (side * 104, -6), (side * 78, -2), (side * 70, 12), (side * 50, 6), (side * 38, 18), (side * 8, 14)], True)), brown,
                depth=9, shadow=2, width=2.2, edge=dark)
    c.solid(put([(-14, 34), (-22, 62), (0, 56), (22, 62), (14, 34)]), mix(brown, "#ffffff", 0.2), depth=6, width=2.2, edge=dark)
    c.solid(put(ellipse(0, 8, 17, 34)), mix(brown, "#ffffff", 0.35), depth=13, width=2.2, edge=dark)
    c.solid(put(ellipse(0, -28, 14, 14)), brown, depth=9, width=2.2, edge=dark)
    c.solid(put([(-5, -38), (0, -52), (6, -38)]), "#f0b93a", depth=4, width=1.6, edge=dark)


def _lizard(c: Canvas, x, y, s) -> None:
    skin, dark = "#7fa85a", "#3a5a1c"

    def put(points):
        return [(x + s * u, y + s * v) for u, v in points]
    for a, b, d in (((-26, 4), (-44, 26), (-60, 24)), ((30, 4), (22, 28), (38, 32)), ((-20, -8), (-34, -28), (-50, -26)), ((32, -8), (44, -30), (60, -26))):
        c.line(put([a, b, d]), 9 * s, dark)
        c.line(put([a, b, d]), 6 * s, skin)
    c.solid(put(smooth([(94, -4), (66, -18), (40, -14), (-10, -18), (-46, -8), (-90, 8), (-122, 2), (-88, 18), (-40, 14), (10, 16), (44, 10), (74, 12)], True)), skin, depth=14, shadow=2,
            width=2.2, edge=dark)
    c.shape(put(ellipse(74, -8, 4, 4)), "#101820", depth=0)


def _ladybird(c: Canvas, x, y, s) -> None:
    for side in (-1, 1):
        for k in range(3):
            c.line([(x + s * (-20 + 20 * k), y), (x + s * (-26 + 25 * k), y + side * s * 42)], 4 * s, "#1c2026")
    c.solid(ellipse(x + s * 34, y, 17 * s, 19 * s), "#1c2026", depth=8, width=2)
    c.solid(ellipse(x, y, 38 * s, 32 * s), "#d93a2a", depth=20, shadow=3, width=2.4, edge="#5a100a")
    c.line([(x - 38 * s, y), (x + 36 * s, y)], 3, "#1c2026")
    for dx, dy in ((-16, -15), (12, -17), (-16, 15), (12, 17)):
        c.solid(ellipse(x + s * dx, y + s * dy, 7 * s, 7 * s), "#1c2026", depth=2, width=1)


def _mealybugs(c: Canvas, x, y, s) -> None:
    c.solid(smooth([(x - 84 * s, y + 8 * s), (x - 30 * s, y - 34 * s), (x + 50 * s, y - 28 * s), (x + 96 * s, y + 2 * s), (x + 44 * s, y + 34 * s), (x - 30 * s, y + 34 * s)], True), "#6fae52", depth=12,
            shadow=3, width=2.4, edge="#2f5a24")
    c.line([(x - 84 * s, y + 8 * s), (x + 92 * s, y + 2 * s)], 3, "#2f5a24")
    for dx, dy in ((-30, -8), (12, -14), (40, 12), (-4, 16)):
        for k in range(9):
            a = 2 * math.pi * k / 9
            c.line([(x + s * dx, y + s * dy), (x + s * (dx + 19 * math.cos(a)), y + s * (dy + 13 * math.sin(a)))], 2, "#ffffff")
        c.solid(ellipse(x + s * dx, y + s * dy, 14 * s, 9 * s), "#f5f3ee", depth=6, width=1.6, edge="#8a8578")


def make_orchard_cascade(spec) -> Path:
    from otk.sets._support.census_diagrams import ORCHARD
    c = Canvas(1200, 880)
    c.shape(rounded(20, 20, 1180, 210, 22), "#eef6e8", depth=0)
    for draw, x, y, s, name in ((_mealybugs, 150, 100, 0.95, "Mealybug"), (_ladybird, 450, 100, 1.15, "Ladybird"), (_lizard, 752, 100, 1.0, "Lizard"), (_hawk, 1050, 96, 1.05, "Hawk")):
        draw(c, x, y, s)
        c.text(x, 184, name, 25)
    for x in (262, 540, 870):
        c.arrow([(x, 100), (x + 56, 100)], 8, LEADER, 28)
    left, right, top, base = 130, 1060, 290, 780

    def at(year, level):
        return left + (right - left) * year / 5, base - (base - top) * level / 200
    for level in (0, 50, 100, 150, 200):
        _, y = at(0, level)
        c.line([(left, y), (right, y)], 1.8, "#d9dfe6")
        c.text(left - 42, y, str(level), 24)
    for year in range(6):
        x, _ = at(year, 0)
        c.line([(x, top), (x, base)], 1.8, "#d9dfe6")
        c.text(x, base + 30, str(year), 24)
    colours = {"hawk": "#8a5a2a", "lizard": "#5f9a3a", "ladybird": "#d93a2a", "mealybug": "#3f7fc4"}
    ends = {"hawk": 86, "lizard": 72, "ladybird": 56, "mealybug": 48}

    def level(kind, year):
        first, way = ORCHARD[kind]
        return 100 + way * ends[kind] * (1 - math.exp(-0.95 * max(0, year - first) ** 1.25)) * (1 if first < 3 else 1.12)
    for kind, colour in colours.items():
        c.line([at(k / 20, level(kind, k / 20)) for k in range(101)], 7.5, colour)
    c.line([(left, top - 14), (left, base), (right, base)], 4, INK)
    c.text(270, 250, "Number (start = 100)", 25)
    c.text(600, base + 72, "Years since hawks were protected", 25)
    for i, part in enumerate(spec.parts):
        x, y = at(5, level(part, 5))
        c.label((x, y), (1136, y), str(i + 1))
    return c.save(spec.asset_id)


# ---- Q118: living together --------------------------------------------------

def make_close_partners(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 300
        if part == "egret_buffalo":
            c.shape([(px + 8, py + 300), (px + 568, py + 300), (px + 568, py + 374), (px + 8, py + 374)], "#b9d98a", depth=0)
            hide, dark = "#5f636b", "#24272c"
            for x, tone in ((px + 210, 0.2), (px + 372, 0.2), (px + 180, 0), (px + 344, 0)):
                c.solid(rounded(x - 17, py + 216, x + 17, py + 334, 9), mix(hide, "#101820", tone), depth=9, width=2.4, edge=dark)
            c.line(smooth([(px + 132, py + 130), (px + 108, py + 190), (px + 116, py + 246)]), 8, dark)
            c.solid(smooth([(px + 130, py + 130), (px + 200, py + 92), (px + 300, py + 96), (px + 384, py + 90), (px + 422, py + 150), (px + 396, py + 236), (px + 290, py + 256), (px + 170, py + 246),
                            (px + 128, py + 196)], True), hide, depth=40, shadow=6, width=3, edge=dark)
            c.solid(smooth([(px + 384, py + 112), (px + 440, py + 110), (px + 490, py + 160), (px + 512, py + 216), (px + 482, py + 236), (px + 436, py + 206), (px + 392, py + 196)], True), hide,
                    depth=24, width=3, edge=dark)
            c.solid(smooth([(px + 436, py + 118), (px + 400, py + 62), (px + 336, py + 44), (px + 384, py + 84), (px + 414, py + 126)], True), "#cfc8b4", depth=8, width=2.4, edge=dark)
            c.solid(ellipse(px + 408, py + 144, 25, 11, 20), hide, depth=6, width=2.2, edge=dark)
            c.shape(ellipse(px + 462, py + 158, 5, 5), "#ffffff", depth=0)
            for bx, by, s in ((px + 70, py + 262, 1.0), (px + 262, py + 60, 0.62)):
                for dx in (-5, 7):
                    c.line([(bx + s * dx, by + s * 28), (bx + s * dx, by + s * 74)], 4 * s, "#e0a02e")
                c.solid(smooth([(bx - 42 * s, by + 22 * s), (bx - 8 * s, by - 8 * s), (bx + 26 * s, by + 4 * s), (bx + 20 * s, by + 30 * s), (bx - 10 * s, by + 38 * s)], True), "#ffffff",
                        depth=10, shadow=2, width=2.2, edge="#7d8a99")
                c.line(smooth([(bx + 18 * s, by + 8 * s), (bx + 34 * s, by - 18 * s), (bx + 22 * s, by - 44 * s), (bx + 34 * s, by - 62 * s)]), 14 * s, "#7d8a99")
                c.line(smooth([(bx + 18 * s, by + 8 * s), (bx + 34 * s, by - 18 * s), (bx + 22 * s, by - 44 * s), (bx + 34 * s, by - 62 * s)]), 10 * s, "#ffffff")
                c.solid([(bx + 38 * s, by - 68 * s), (bx + 72 * s, by - 56 * s), (bx + 38 * s, by - 55 * s)], "#f0b02e", depth=3, width=1.6)
                c.shape(ellipse(bx + 34 * s, by - 63 * s, 2.6, 2.6), "#101820", depth=0)
            for x, y in ((px + 128, py + 348), (px + 236, py + 356), (px + 420, py + 350), (px + 500, py + 338)):
                c.line(smooth([(x - 13, y + 6), (x - 4, y - 5), (x + 4, y + 2), (x + 13, y - 6)], steps=4), 5, "#4f7a24")
        elif part == "lichen":
            c.solid(smooth([(px + 46, py + 94), (px + 160, py + 72), (px + 310, py + 84), (px + 450, py + 70), (px + 532, py + 94), (px + 552, py + 200), (px + 536, py + 296), (px + 290, py + 312), (px + 42, py + 296), (px + 26, py + 200)], True), "#e9efdf", depth=14,
                    shadow=5, width=3, edge="#6a7a5a")
            for y, step in ((py + 112, 25), (py + 134, 25)):   # closely packed upper layer
                for k in range(19):
                    c.solid(ellipse(px + 60 + step * k + (12 if y > py + 120 else 0), y, 13.5, 11.5), "#c9b48a", depth=6, width=1.6, edge="#7d6a3a")
            for k in range(13):
                x = px + 58 + 38 * k
                c.line(smooth([(x, py + 152), (x + 26, py + 192), (x - 10, py + 236), (x + 22, py + 288)]), 11, "#7d6a3a")
                c.line(smooth([(x, py + 152), (x + 26, py + 192), (x - 10, py + 236), (x + 22, py + 288)]), 7, "#e3d3aa")
            for k in range(26):
                x = px + 54 + 19 * k
                y = py + 178 + 17 * math.sin(2.4 * k)
                c.solid(ellipse(x, y, 13, 13), "#5fae4a", depth=8, width=1.8, edge="#22561c")
            c.solid(smooth([(px + 16, py + 312), (px + 200, py + 300), (px + 380, py + 312), (px + 562, py + 302)]) + [(px + 562, py + 374), (px + 16, py + 374)], "#9aa0a8", depth=10, width=2.4,
                    edge="#565c66")
            c.text(cx, py + 346, "rock", 24, "#ffffff")
        elif part == "ant_acacia":
            c.line(smooth([(px + 30, py + 330), (px + 200, py + 268), (px + 360, py + 226), (px + 552, py + 200)]), 35, "#5a4020")
            c.tube(smooth([(px + 34, py + 330), (px + 200, py + 268), (px + 360, py + 226), (px + 548, py + 200)]), 29, "#a87a44", depth=14)
            c.solid(smooth([(px + 372, py + 212), (px + 340, py + 130), (px + 260, py + 60), (px + 150, py + 36), (px + 206, py + 118), (px + 290, py + 184)], True), "#7fb85a", depth=18, shadow=4,
                    width=2.8, edge="#2f5a24")
            for k in range(-1, 2):
                c.line(smooth([(px + 366, py + 206), (px + 290 + 14 * k, py + 126 - 10 * k), (px + 176, py + 52)]), 2.8, "#2f5a24", 0.7)
            c.solid(ellipse(px + 392, py + 200, 25, 17, -10), "#5f9a3a", depth=10, width=2.4, edge="#2f5a24")
            c.solid(ellipse(px + 396, py + 180, 15, 17), "#f6d35a", depth=9, width=2, edge="#a8782a")
            for ax, ay, turn, s in ((px + 484, py + 172, 196, 1.15), (px + 176, py + 244, -18, 1.0)):
                a = math.radians(turn)

                def put(u, v, ax=ax, ay=ay, a=a, s=s, up=-1 if turn > 90 else 1):
                    v *= up
                    return ax + s * (u * math.cos(a) - v * math.sin(a)), ay + s * (u * math.sin(a) + v * math.cos(a))
                for k in (-1, 0, 1):
                    c.line([put(4 + 7 * k, 2), put(6 + 19 * k, 16), put(6 + 27 * k, 32)], 4.4, "#1c2026")
                c.line([put(34, -6), put(50, -20), put(66, -12)], 3.4, "#1c2026")
                for u, v, r1, r2 in ((-34, -2, 23, 15), (0, 0, 14, 9), (29, -3, 14, 12)):
                    c.solid([put(u + r1 * math.cos(t * math.pi / 12), v + r2 * math.sin(t * math.pi / 12)) for t in range(24)], "#33383f", depth=9, width=2, edge="#0c0f14")
            c.text(px + 452, py + 86, "nectar", 23, "#8a5f0c")
            c.line([(px + 436, py + 102), (px + 404, py + 166)], 2.6, LEADER)
        else:
            c.solid(ellipse(px + 118, py + 190, 41, 38), "#d98a3a", depth=20, shadow=4, width=2.6, edge="#6a3a10")
            for side in (-1, 1):
                c.line(smooth([(px + 86, py + 190 + side * 14), (px + 60, py + 190 + side * 22), (px + 52, py + 190 + side * 6)], steps=5), 7, "#6a3a10")
                c.line(smooth([(px + 98, py + 190 + side * 34), (px + 76, py + 190 + side * 62), (px + 44, py + 190 + side * 78)]), 4, "#6a3a10")
                for k in range(3):
                    x = px + 164 + 26 * k
                    c.line([(x, py + 190 + side * 26), (x - 12 + 14 * k, py + 190 + side * 70), (x - 24 + 24 * k, py + 190 + side * 92)], 6, "#6a3a10")
            c.solid(rounded(px + 146, py + 160, px + 228, py + 220, 22), "#efcf9a", depth=16, width=2.6, edge="#8a6430")
            c.solid(ellipse(px + 330, py + 190, 128, 72), "#f6e3bd", depth=30, shadow=5, width=3, edge="#8a6430")
            c.solid(ellipse(px + 336, py + 192, 86, 40), "#c9905a", depth=0, width=2.6, edge="#6a3a10")
            c.line([(px + 370, py + 172), (px + 420, py + 82)], 2.2, "#7d8a99")
            c.line([(px + 370, py + 214), (px + 420, py + 310)], 2.2, "#7d8a99")
            c.solid(ellipse(px + 462, py + 196, 98, 128), "#fbf1df", depth=12, shadow=4, width=4, edge="#7d8a99")
            for dx, dy, turn in ((-34, -58, -20), (32, -22, 25), (-30, 30, 10), (30, 72, -15)):
                x, y = px + 462 + dx, py + 196 + dy
                for k in range(7):
                    c.line(smooth([(x - 14 + 5 * k, y - 22), (x - 18 + 6 * k, y - 38), (x - 22 + 7.5 * k, y - 47)], steps=4), 2.2, "#5f4a8c")
                c.solid(ellipse(x, y, 23, 30, turn), "#c3b1e4", depth=15, shadow=1, width=2.2, edge="#5f4a8c")
                c.solid(ellipse(x, y - 8, 8, 8), "#7d55b0", depth=4, width=1.2)
                c.line([(x - 8, y + 10), (x + 9, y + 15)], 5, "#a8783a")
        words = {"egret_buffalo": "insects stirred up from the grass", "lichen": "fungus and alga", "ant_acacia": "", "termite_gut": "gut of a termite"}[part]
        if part == "termite_gut":
            c.text(px + 190, py + 340, words, 23, "#4a5765")
        elif part == "lichen":
            c.text(cx, py + 40, words, 23, "#4a5765")
    _letters(c, corners)
    return c.save(spec.asset_id)
