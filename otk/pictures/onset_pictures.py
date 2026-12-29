"""Dividing cells, organelles of a seedling, chromosome sets, bonds and routes across a membrane.

Drawn with the illustration kit from ``otk.sets._support.onset_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

WINE, BLUE, RED = "#7a2f6a", "#3f6fc0", "#d9483f"
FIBRE = "#c9a0bd"


def _rod(c: Canvas, points, colour: str, wide: float = 13) -> None:
    c.line(points, wide + 5, mix(colour, "#1c2430", 0.55))
    c.tube(points, wide, colour, depth=wide * 0.35)


# ---- Q1: dividing cells -----------------------------------------------------
def make_division_cells(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fdf4f8")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 200
        plant = part in ("plant_anaphase", "plate")
        if plant:                                          # box with a thick wall, no asters
            c.solid(rounded(cx - 232, cy - 130, cx + 232, cy + 130, 18), "#d6b7c8", depth=0, shadow=4, width=3, edge="#8a4a6a")
            c.solid(rounded(cx - 217, cy - 115, cx + 217, cy + 115, 12), "#fbeaf1", depth=18, width=2.2, edge="#8a4a6a")
        elif part == "animal_anaphase":
            c.solid(ellipse(cx, cy, 236, 152), "#fbeaf1", depth=30, shadow=5, width=3, edge="#8a4a6a")
        else:                                              # pinched in the middle
            c.solid(smooth([(cx - 236, cy), (cx - 200, cy - 98), (cx - 110, cy - 136), (cx - 40, cy - 92), (cx, cy - 34), (cx + 40, cy - 92), (cx + 110, cy - 136), (cx + 200, cy - 98), (cx + 236, cy), (cx + 200, cy + 98), (cx + 110, cy + 136), (cx + 40, cy + 92), (cx, cy + 34), (cx - 40, cy + 92), (cx - 110, cy + 136), (cx - 200, cy + 98)], True), "#fbeaf1", depth=30, shadow=5, width=3, edge="#8a4a6a")
        if part in ("plant_anaphase", "animal_anaphase"):
            reach = 178 if plant else 168
            for k in range(-4, 5):                         # spindle from pole to pole
                c.line(smooth([(cx - reach, cy + (6 * k if plant else 0)), (cx, cy + 25 * k), (cx + reach, cy + (6 * k if plant else 0))]), 2.4, FIBRE)
            if not plant:
                for s in (-1, 1):
                    for k in range(18):
                        a = 2 * math.pi * k / 18
                        c.line([(cx + s * reach + 13 * math.cos(a), cy + 13 * math.sin(a)), (cx + s * reach + 50 * math.cos(a), cy + 50 * math.sin(a))], 2.4, FIBRE)
                    c.solid(ellipse(cx + s * reach, cy, 10, 10), "#e0a02e", depth=4, width=1.8)
            for s in (-1, 1):
                for k, y in enumerate((-66, -24, 20, 64)):
                    tip = cx + s * 112
                    c_line = smooth([(cx + s * 56, cy + y * 1.08 - 13), (tip, cy + y * 0.74), (cx + s * 52, cy + y * 1.08 + 14)])
                    _rod(c, c_line, WINE, 10)
        elif part == "plate":                              # vesicles line up across the middle
            for s in (-1, 1):
                c.solid(ellipse(cx + s * 134, cy, 53, 62), "#d9b3cf", depth=18, width=2.6, edge=WINE)
                for k in range(7):
                    a = 0.9 * k
                    c.line(smooth([(cx + s * 134 + 27 * math.cos(a), cy + 32 * math.sin(a)), (cx + s * 134 + 12 * math.cos(a + 1), cy + 14 * math.sin(a + 1)), (cx + s * 134 + 32 * math.cos(a + 2), cy + 38 * math.sin(a + 2))]), 4, WINE)
            for k in range(-4, 5):
                if k:
                    c.line([(cx - 66, cy + 15 * k), (cx + 66, cy + 15 * k)], 2, FIBRE)
            c.line([(cx, cy - 76), (cx, cy + 76)], 13, "#8a6a2a")
            c.line([(cx, cy - 74), (cx, cy + 74)], 8, "#f0d48a")
            for y in (-98, -86, 86, 98):
                c.solid(ellipse(cx, cy + y, 7, 6), "#f0d48a", depth=3, width=1.6)
        else:
            for s in (-1, 1):
                c.solid(ellipse(cx + s * 130, cy, 50, 56), "#d9b3cf", depth=18, width=2.6, edge=WINE)
                for k in range(7):
                    a = 0.9 * k + 0.4
                    c.line(smooth([(cx + s * 130 + 25 * math.cos(a), cy + 29 * math.sin(a)), (cx + s * 130 + 11 * math.cos(a + 1), cy + 13 * math.sin(a + 1)), (cx + s * 130 + 30 * math.cos(a + 2), cy + 34 * math.sin(a + 2))]), 4, WINE)
                c.solid(ellipse(cx + s * 200, cy - 14, 8, 8), "#e0a02e", depth=3, width=1.6)
                c.arrow([(cx, cy + s * 112), (cx, cy + s * 52)], 7, INK, 22)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q2: organelles of a seedling -------------------------------------------
def make_seedling_organelles(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6f8ee")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 200
        if part == "glyoxysome":                           # one membrane, beside oil drops
            for dx, dy, r in ((-196, -70, 42), (-186, 74, 50), (190, -84, 47), (200, 66, 39)):
                c.solid(ellipse(cx + dx, cy + dy, r, r), "#f7dc7a", depth=r * 0.5, shadow=2, width=2.6, edge="#a5801a")
            c.solid(ellipse(cx, cy, 122, 116), "#b9d3c4", depth=34, shadow=5, width=6, edge="#2f6a54")
            c.solid(rounded(cx - 46, cy - 38, cx + 46, cy + 38, 5), "#8ab39c", depth=9, width=2.4, edge="#2f6a54")
            for k in range(1, 5):
                c.line([(cx - 46 + 18.4 * k, cy - 36), (cx - 46 + 18.4 * k, cy + 36)], 1.8, "#4f8a70")
                if k < 4:
                    c.line([(cx - 44, cy - 38 + 19 * k), (cx + 44, cy - 38 + 19 * k)], 1.8, "#4f8a70")
            continue
        colour, edge = {"etioplast": ("#f5efc4", "#8a7a2a"), "chloroplast": ("#a9d57e", "#2f6a24"), "mitochondrion": ("#f0b48a", "#8a3f1c")}[part]
        c.solid(ellipse(cx, cy, 236, 136), colour, depth=16, shadow=5, width=4, edge=edge)
        c.solid(ellipse(cx, cy, 218, 119), mix(colour, "#ffffff", 0.35), depth=24, width=3.4, edge=edge)
        if part == "etioplast":                            # lattice instead of stacks
            for i in range(-3, 4):
                for j in range(-2, 3):
                    x, y = cx + 26 * i + (13 if j % 2 else 0), cy + 25 * j
                    for dx, dy in ((26, 0), (13, 25), (-13, 25)):
                        if abs(x + dx - cx) < 96 and y + dy <= cy + 50:
                            c.line([(x, y), (x + dx, y + dy)], 4, "#b59a2a")
            for i in range(-3, 4):
                for j in range(-2, 3):
                    c.solid(ellipse(cx + 26 * i + (13 if j % 2 else 0), cy + 25 * j, 6, 6), "#e8cf4a", depth=2, width=1.6)
            for s in (-1, 1):
                for y in (-30, 0, 30):
                    c.line(smooth([(cx + s * 100, cy + y * 0.7), (cx + s * 146, cy + y * 1.3), (cx + s * 190, cy + y)]), 5, "#b59a2a")
        elif part == "chloroplast":
            for x, count in ((-140, 5), (-52, 7), (40, 6), (132, 5)):
                for k in range(count):
                    y = cy + 13 * count / 2 - 14 * k + (10 if x in (-52, 132) else -8)
                    c.solid(rounded(cx + x - 31, y - 7, cx + x + 31, y + 5, 6), "#4f9f3a", depth=4, width=1.8, edge="#24511a")
            for a, b, y in ((-109, -83, -20), (-21, 9, 12), (71, 101, -14), (-109, -83, 14), (71, 101, 18)):
                c.line([(cx + a, cy + y), (cx + b, cy + y)], 5, "#4f9f3a")
            c.solid(ellipse(cx - 4, cy + 80, 33, 12), "#ffffff", depth=5, width=2, edge="#8a94a0")
        else:
            for k in range(8):                             # folds of the inner membrane
                x, s = cx - 168 + 48 * k, 1 if k % 2 else -1
                h = 118 * math.sqrt(max(0, 1 - ((x - cx) / 218) ** 2))
                fold = [(x, cy + s * h), (x - 6, cy + s * h * 0.3), (x + 5, cy - s * h * 0.42)]
                c.line(smooth(fold), 21, edge)
                c.line(smooth(fold), 15, "#f7d3b8")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q7: chromosome sets ----------------------------------------------------
def make_paired_chromosomes(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f4f6fb")
    sizes = (86, 62, 42)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 200
        c.solid(ellipse(cx, cy, 176, 174), "#eef1f9", depth=30, shadow=5, width=3.2, edge="#7d8bb0")

        def chromatid(x, y, size, turn, offset, colour):
            _rod(c, place(smooth([(-size, offset * 1.5), (-size * 0.4, offset), (0, offset * 0.6), (size * 0.5, offset), (size, offset * 1.6)]), x, y, turn), colour, 9)
        if part == "pachytene":                            # homologues side by side, one crossover each
            for (dx, dy, turn), size in zip(((-10, -88, 14), (-62, 42, -58), (84, 50, 40)), sizes):
                for offset, colour in ((-24, BLUE), (-9, BLUE), (9, RED), (24, RED)):
                    chromatid(cx + dx, cy + dy, size, turn, offset, colour)
                for off in (-17, 17):
                    c.solid(ellipse(*place([(0, off * 0.6)], cx + dx, cy + dy, turn)[0], 8, 8), INK, depth=3, width=1)
                a, b = place([(size * 0.45, -9), (size * 0.72, 11)], cx + dx, cy + dy, turn)
                c.line([a, b], 9, BLUE)
        else:
            spots = {"mitosis": ((-84, -76, 20), (-92, 56, -50), (16, 6, 70), (70, -92, -24), (92, 40, 60), (8, 112, 8)),
                     "second_division": ((-56, -62, 24), (64, -26, 70), (-34, 76, -20)), "gamete": ((-56, -62, 24), (64, -26, 70), (-34, 76, -20))}[part]
            for k, (dx, dy, turn) in enumerate(spots):
                size = sizes[k // 2] * 0.62 if part == "mitosis" else sizes[k] * 0.86
                colour = (BLUE if k % 2 else RED) if part == "mitosis" else (BLUE, RED, BLUE)[k]
                for offset in ((-8, 8) if part != "gamete" else (0,)):
                    chromatid(cx + dx, cy + dy, size, turn, offset, colour)
                c.solid(ellipse(cx + dx, cy + dy, 7.6, 7.6), INK, depth=3, width=1)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q8: bonds --------------------------------------------------------------
def make_fold_bonds(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    chain = "#6f9fd0"

    def atom(x, y, word, colour, r=23, ink=INK):
        c.solid(ellipse(x, y, r, r), colour, depth=r * 0.45, shadow=2, width=2.4)
        c.text(x, y, word, 24, ink)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 200
        if part != "ester":                                # two stretches of one folded chain
            for s in (-1, 1):
                band = smooth([(cx - 236, cy + s * 156), (cx - 150, cy + s * 132), (cx - 40, cy + s * 146), (cx + 60, cy + s * 130), (cx + 160, cy + s * 146), (cx + 236, cy + s * 130)])
                c.line(band, 29, mix(chain, "#1c2430", 0.5))
                c.tube(band, 23, chain, depth=9)
        if part == "hydrogen":
            for x in (-96, 96):
                s = 1 if x < 0 else -1
                c.line([(cx + x, cy - s * 124), (cx + x, cy - s * 20)], 7, INK)
                c.line([(cx + x - 5, cy + s * 124), (cx + x - 5, cy + s * 66)], 5, INK)
                c.line([(cx + x + 5, cy + s * 124), (cx + x + 5, cy + s * 66)], 5, INK)
                atom(cx + x, cy - s * 82, "N", "#9fb8f0")
                atom(cx + x, cy - s * 34, "H", "#ffffff", 18)
                atom(cx + x, cy + s * 62, "O", "#f09a90")
                for k in range(4):
                    y = cy - s * 10 + s * 12 * k
                    c.line([(cx + x, y), (cx + x, y + s * 5)], 5, "#d9483f")
        elif part == "disulfide":
            c.line([(cx, cy - 130), (cx, cy + 130)], 9, INK)
            for y, word, colour in ((-92, "CH₂", "#d3dbe3"), (92, "CH₂", "#d3dbe3"), (-32, "S", "#f5d23a"), (32, "S", "#f5d23a")):
                atom(cx, cy + y, word, colour, 31 if word == "CH₂" else 33)
        elif part == "hydrophobic":                        # oily side chains with water kept out
            for x in (-110, -36, 40, 116):
                for s in (-1, 1):
                    c.line([(cx + x, cy + s * 126), (cx + x, cy + s * 80)], 7, INK)
                    for dx, dy in ((0, 74), (-19, 42), (19, 42)):
                        c.solid(ellipse(cx + x + dx, cy + s * dy, 21, 21), "#f0c04a", depth=9, width=2.2, edge="#8a6410")
            for dx, dy in ((-216, -50), (-206, 26), (216, -26), (208, 54)):
                for a in (-0.7, 0.7):
                    c.solid(ellipse(cx + dx + 17 * math.sin(a), cy + dy + 17 * math.cos(a), 8, 8), "#ffffff", depth=3, width=1.6)
                c.solid(ellipse(cx + dx, cy + dy, 14, 14), "#5fa8e0", depth=6, width=1.8)
        else:                                              # glycerol joined to three fatty acids
            for k, y in enumerate((-96, 0, 96)):
                c.line([(cx - 190, cy + y), (cx - 60, cy + y)], 7, INK)
                zig = [(cx - 60 + 33 * j, cy + y + (13 if j % 2 else -13) * (j > 0)) for j in range(10)]
                c.line(zig, 7, "#8a6410")
                for s in (-4, 4):
                    c.line([(cx - 60 + s, cy + y), (cx - 60 + s, cy + y - 42)], 4, INK)
                atom(cx - 124, cy + y, "O", "#f09a90", 21)
                atom(cx - 60, cy + y, "C", "#c3cdd6", 21)
                atom(cx - 60, cy + y - 42, "O", "#f09a90", 17)
            c.line([(cx - 190, cy - 96), (cx - 190, cy + 96)], 8, INK)
            for y in (-96, 0, 96):
                atom(cx - 190, cy + y, "C", "#c3cdd6", 23)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q10: across a membrane -------------------------------------------------
def make_membrane_routes(spec) -> Path:
    from otk.sets._support.onset_diagrams import ROUTES
    c = Canvas(1200, 885)
    corners = _panels(c, "#eef6fb")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 196
        through, uphill, energy = ROUTES[part]
        c.solid(rounded(px + 60, cy + 40, px + 564, py + 376, 10), "#fbf0df", depth=0, width=1.6, edge="#d9c9a8")
        for k in range(25):                                # lipid bilayer
            x = px + 74 + 20 * k
            if through and abs(x - cx) < 48:
                continue
            for s in (-1, 1):
                for dx in (-4, 4):
                    c.line([(x + dx, cy + s * 4), (x + dx, cy + s * 23)], 2.4, "#8a6a3a")
                c.solid(ellipse(x, cy + s * 30, 9, 8), "#f0b04a", depth=4, width=1.6)
        colour = {"potassium": "#8a5fc0", "vitamin_a": "#f09a2a", "chloride": "#4fae7a", "sucrose": "#e0608a"}[part]

        def drop(x, y, shade=colour, kind=part):
            if kind == "sucrose":
                c.solid([(x - 15, y), (x - 8, y - 9), (x, y), (x - 8, y + 9)], shade, depth=3, width=1.4)
                c.solid([(x + 15, y), (x + 8, y - 9), (x, y), (x + 8, y + 9)], shade, depth=3, width=1.4)
            elif kind == "vitamin_a":
                c.line(smooth([(x - 4, y), (x + 9, y - 6), (x + 19, y + 4), (x + 29, y - 4)]), 3.4, "#8a5210")
                c.solid([(x - 12 + 10 * math.cos(math.pi * j / 3), y + 10 * math.sin(math.pi * j / 3)) for j in range(6)], shade, depth=3, width=1.4)
            else:
                c.solid(ellipse(x, y, 10, 10), shade, depth=4, width=1.6)
        many, few = 13, 3
        above, below = (few, many) if uphill else (many, few)
        for count, top, tall in ((above, py + 40, 82), (below, py + 262, 86)):
            for k in range(count):
                x, y = px + 92 + 430 * ((k * 0.618 + 0.13) % 1), top + tall * ((k * k * 0.371 + 0.2 * k) % 1)
                if abs(x - cx) > 74 and not (energy and abs(x - cx + 150) < 58 and abs(y - cy - 96) < 48):
                    drop(x, y)
        if through:
            for s in (-1, 1):
                gap = 15 if part == "chloride" else 12
                c.solid(smooth([(cx + s * gap, cy - 50), (cx + s * 44, cy - 54), (cx + s * 56, cy - 10), (cx + s * 50, cy + 50), (cx + s * gap, cy + 52), (cx + s * (gap + 6), cy)], True), "#7fa3c9", depth=15, shadow=2, width=2.8, edge="#2f4f7a")
        c.arrow([(cx, cy - 92), (cx, cy + 96)], 9, INK, 28)
        drop(cx - (0 if through else 8), cy - 112)
        if energy:
            star = [(cx - 150 + (34 if j % 2 else 21) * math.cos(math.pi * j / 8), cy + 96 + (34 if j % 2 else 21) * math.sin(math.pi * j / 8)) for j in range(16)]
            c.solid(star, "#f5d23a", depth=8, shadow=2, width=2.2, edge="#8a6410")
            c.text(cx - 150, cy + 96, "ATP", 20)
            c.arrow([(cx - 112, cy + 86), (cx - 58, cy + 56)], 6, "#8a6410", 20)
        if part == "sucrose":                              # protons run down with it
            for dx, dy in ((58, -118), (96, -92), (134, -126), (172, -98), (30, -146), (110, -150)):
                c.solid(ellipse(cx + dx, cy + dy, 13, 13), "#ffffff", depth=5, width=2, edge="#b8241c")
                c.text(cx + dx, cy + dy, "+", 24, "#b8241c")
            c.arrow(smooth([(cx + 34, cy - 84), (cx + 13, cy - 20), (cx + 26, cy + 90)]), 6, "#b8241c", 20)
    for x, kind, words, gap in ((70, "potassium", "K", 38), (270, "vitamin_a", "vitamin A", 100), (560, "chloride", "Cl", 40), (760, "sucrose", "sucrose", 90)):
        shade = {"potassium": "#8a5fc0", "vitamin_a": "#f09a2a", "chloride": "#4fae7a", "sucrose": "#e0608a"}[kind]
        if kind == "sucrose":
            c.solid([(x - 17, 857), (x - 9, 847), (x, 857), (x - 9, 867)], shade, depth=3, width=1.4)
            c.solid([(x + 17, 857), (x + 9, 847), (x, 857), (x + 9, 867)], shade, depth=3, width=1.4)
        else:
            c.solid(ellipse(x, 857, 11, 11), shade, depth=4, width=1.6)
        c.text(x + gap, 857, words + {"K": "⁺", "Cl": "⁻"}.get(words, ""), 26)
    c.solid(ellipse(990, 857, 13, 13), "#ffffff", depth=5, width=2, edge="#b8241c")
    c.text(990, 857, "+", 24, "#b8241c")
    c.text(1032, 857, "H⁺", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)
