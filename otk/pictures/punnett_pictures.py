"""Bags of egg cells, one-gene squares, trays of peas, sixty-four squares and pollen grains.

Drawn with the illustration kit from ``otk.sets._support.punnett_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from itertools import product
from pathlib import Path

from otk.sets._support.punnett_diagrams import BAGS, GRAINS, SQUARES, TRAYS

from .illustration import INK, Canvas, ellipse, place, rounded, smooth
from .process_pictures import _letters, _panels

BLUE, BLUE_EDGE = "#6a9ae0", "#1f3f7a"
SAND, SAND_EDGE = "#f4c46a", "#7a4f10"


# ---- Q81: bags of egg cells -----------------------------------------------------------------------
def make_gamete_marble_bags(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f9fb")
    spots = [(-84, 92), (-28, 100), (28, 100), (84, 92), (-104, 40), (-52, 46), (0, 48), (52, 46), (104, 40), (-54, -8), (0, -6), (54, -8)]
    order = [5, 10, 2, 8, 0, 7, 9, 3, 11, 4, 1, 6]
    for part, (px, py) in zip(spec.parts, corners):
        big = BAGS[part][0]
        cx, cy = px + 318, py + 226
        c.solid(smooth([(cx - 42, cy - 128), (cx - 58, cy - 78), (cx - 128, cy - 10), (cx - 150, cy + 74), (cx - 104, cy + 134), (cx, cy + 144), (cx + 104, cy + 134), (cx + 150, cy + 74), (cx + 128, cy - 10), (cx + 58, cy - 78), (cx + 42, cy - 128)], True), "#eef4e4", depth=17, shadow=5, width=3.2, edge="#5a7a3a")
        c.solid(smooth([(cx - 64, cy - 170), (cx - 30, cy - 150), (cx, cy - 172), (cx + 30, cy - 150), (cx + 64, cy - 170), (cx + 42, cy - 118), (cx - 42, cy - 118)], True), "#dce8c8", depth=6, shadow=1, width=3, edge="#5a7a3a")
        c.line(smooth([(cx - 46, cy - 118), (cx, cy - 110), (cx + 46, cy - 118)]), 8, "#b0402a")
        for k, spot in enumerate(order):
            a, b = spots[spot]
            tone, edge, letter = (BLUE, BLUE_EDGE, "T") if k < big else (SAND, SAND_EDGE, "t")
            c.solid(ellipse(cx + a, cy + b, 25, 25), tone, depth=8, shadow=1, width=2.4, edge=edge)
            c.text(cx + a, cy + b, letter, 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q83: one gene at a time -----------------------------------------------------------------------------
def make_one_gene_squares(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f9fafb")
    for part, (px, py) in zip(spec.parts, corners):
        father, mother = SQUARES[part]
        x0, y0, side = px + 206, py + 96, 132
        c.text(x0 + side, py + 30, "father", 23, BLUE_EDGE)
        c.text(px + 112, y0 + side, "mother", 23, "#7a1f3a")
        for k in range(2):
            c.solid(ellipse(x0 + side * (k + 0.5), py + 70, 23, 21), "#d4e2f8", depth=4, width=2.2, edge=BLUE_EDGE)
            c.text(x0 + side * (k + 0.5), py + 70, father[k], 28)
            c.solid(ellipse(x0 - 31, y0 + side * (k + 0.5), 23, 23), "#f8d8e0", depth=4, width=2.2, edge="#7a1f3a")
            c.text(x0 - 31, y0 + side * (k + 0.5), mother[k], 28)
        for row in range(2):
            for col in range(2):
                child = "".join(sorted(father[col] + mother[row]))
                tone = "#fdfdfb" if child.islower() else "#c4a4e4" if child[1].islower() else "#8a5ac0"
                x, y = x0 + side * col, y0 + side * row
                c.solid(rounded(x + 3, y + 3, x + side - 3, y + side - 3, 9), tone, depth=5, width=2.6, edge="#3f2a5a")
                c.text(x + side / 2, y + side / 2, child, 40, "#ffffff" if tone == "#8a5ac0" else INK)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q84: trays of peas --------------------------------------------------------------------------------------
def make_trays_of_sixteen_peas(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7f9f4")

    def pea(x, y, yellow, smooth_coat, r=29):
        tone, edge = ("#f4d03a", "#7a5a08") if yellow else ("#6ab04a", "#24521a")
        if smooth_coat:
            c.solid(ellipse(x, y, r, r), tone, depth=r * 0.36, shadow=2, width=2.6, edge=edge)
            return
        pts = [(x + r * (0.95 + 0.11 * math.sin(7 * math.tau * t / 56)) * math.cos(math.tau * t / 56), y + r * (0.95 + 0.11 * math.sin(7 * math.tau * t / 56)) * math.sin(math.tau * t / 56)) for t in range(56)]
        c.solid(smooth(pts, True), tone, depth=r * 0.24, shadow=2, width=2.6, edge=edge)
        k = r / 29
        for line in ([(-15, -9), (-5, -2), (-9, 9)], [(3, -17), (8, -7), (17, -6)], [(3, 5), (9, 13), (2, 19)]):
            c.line(smooth([(x + a * k, y + b * k) for a, b in line]), 2.8 * k, edge)
    looks = ((True, True), (True, False), (False, True), (False, False))
    scatter = [0, 5, 10, 15, 2, 7, 8, 13, 3, 6, 9, 12, 1, 14, 4, 11]
    for part, (px, py) in zip(spec.parts, corners):
        c.solid(rounded(px + 146, py + 28, px + 490, py + 368, 20), "#d8b888", depth=9, shadow=4, width=3, edge="#6a4418")
        c.solid(rounded(px + 160, py + 42, px + 476, py + 354, 13), "#f4e6cc", depth=3, width=2, edge="#8a6430")
        kinds = [look for look, n in zip(looks, TRAYS[part]) for _ in range(n)]
        for look, spot in zip(kinds, scatter):
            pea(px + 204 + 76 * (spot % 4), py + 84 + 76 * (spot // 4), *look)
    for x, look, name in ((66, looks[0], "yellow, round"), (346, looks[1], "yellow, wrinkled"), (670, looks[2], "green, round"), (930, looks[3], "green, wrinkled")):
        pea(x, 857, *look, 16)
        c.text(x + 30 + 7.5 * len(name), 857, name, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q85: sixty-four squares --------------------------------------------------------------------------------------
def make_sixty_four_squares(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fafafa")
    gametes = ["".join(g) for g in product("Tt", "Pp", "Rr")]
    for part, (px, py) in zip(spec.parts, corners):
        x0, y0, side = px + 178, py + 58, 40
        for k, gamete in enumerate(gametes):
            c.text(x0 + side * (k + 0.5), y0 - 17, gamete, 15)
            c.text(x0 - 26, y0 + side * (k + 0.5), gamete, 16)
        for row, one in enumerate(gametes):
            for col, two in enumerate(gametes):
                pure = one == two
                new = any(a.islower() and b.islower() for a, b in zip(one, two))
                marked = {"new_pure": pure and new, "old_pure": pure and not new, "old_look": not new, "new_look": new}[part]
                c.solid([(x0 + side * col, y0 + side * row), (x0 + side * (col + 1), y0 + side * row), (x0 + side * (col + 1), y0 + side * (row + 1)), (x0 + side * col, y0 + side * (row + 1))], "#e8703a" if marked else "#ffffff", depth=0, width=1.8, edge="#5a6474")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q86: kinds of pollen grain -----------------------------------------------------------------------------------------
def make_pollen_grain_types(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#faf9f4")
    spots = [(146, 132), (262, 96), (384, 100), (500, 138), (142, 268), (258, 306), (382, 304), (502, 266)]
    for part, (px, py) in zip(spec.parts, corners):
        kinds = GRAINS[part]
        order = [0, 3, 1, 2, 2, 1, 3, 0] if len(kinds) == 4 else [0, 1, 0, 1, 1, 0, 1, 0] if len(kinds) == 2 else [0] * 8
        for (a, b), k in zip(spots, order):
            x, y = px + a, py + b
            for t in range(20):
                q = math.tau * t / 20
                c.solid(place([(47, -5), (59, 0), (47, 5)], x, y, math.degrees(q)), "#d8a83a", depth=0, width=1.6, edge="#7a5208")
            c.solid(ellipse(x, y, 50, 50), "#f8dc84", depth=13, shadow=2, width=2.8, edge="#7a5208")
            tied = part == "tied"
            for j, letter in enumerate(kinds[k]):
                tone, edge = ((BLUE, BLUE_EDGE) if letter.isupper() else (SAND, SAND_EDGE)) if j == 0 else (("#e0606a", "#5a1018") if letter.isupper() else ("#fbe4e6", "#5a1018"))
                xx = x if tied else x - 17 + 34 * j
                yy = y - 15 + 30 * j if tied else y
                if tied and j == 0:
                    c.line([(x, y - 34), (x, y + 34)], 15, "#5a6474")
                    c.line([(x, y - 34), (x, y + 34)], 10, "#e4e8ee")
                if not tied:
                    c.line([(xx, y - 26), (xx, y + 26)], 15, "#5a6474")
                    c.line([(xx, y - 26), (xx, y + 26)], 10, "#e4e8ee")
                c.solid(ellipse(xx, yy, 15, 14), tone, depth=3, width=2.2, edge=edge)
                c.text(xx, yy, letter, 22)
    c.line([(286, 857), (330, 857)], 15, "#5a6474")
    c.line([(286, 857), (330, 857)], 10, "#e4e8ee")
    c.text(448, 857, "chromosome", 25)
    c.solid(ellipse(664, 857, 15, 14), BLUE, depth=3, width=2.2, edge=BLUE_EDGE)
    c.text(664, 857, "T", 21)
    c.solid(ellipse(698, 857, 15, 14), "#e0606a", depth=3, width=2.2, edge="#5a1018")
    c.text(698, 857, "R", 21)
    c.text(778, 857, "alleles", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
