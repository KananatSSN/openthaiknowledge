"""Sorted cells, glucose curves, a protein blot, sprouting beans and food tests.

Drawn with the illustration kit from ``otk.sets._support.assay_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.assay_diagrams import LANES, MARKERS, RESULTS, SORTED, SPROUTS, TUBES

from .illustration import INK, Canvas, blob, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q1: cells sorted by how much DNA they hold ----------------------------------------
def make_sorted_fish_cells(spec) -> Path:
    c = Canvas(1200, 800)
    x = lambda glow: 170 + glow * 0.9
    base = 660

    def cells(glow: float) -> float:
        bell = lambda mid, wide, tall: tall * math.exp(-((glow - mid) / wide) ** 2)
        rise = 1 / (1 + math.exp(-(glow - 415) / 9)) - 1 / (1 + math.exp(-(glow - 790) / 9))
        return bell(200, 25, 400) + bell(400, 28, 300) + bell(800, 38, 215) + 44 * max(rise, 0)
    zones = (("#8fc7ea", 100, 300), ("#8fd0a0", 300, 470), ("#f6d27a", 470, 700), ("#f0a08a", 700, 960))
    for tone, lo, hi in zones:
        top = [(x(lo + (hi - lo) * k / 160), base - cells(lo + (hi - lo) * k / 160)) for k in range(161)]
        c.solid([(x(lo), base), *top, (x(hi), base)], tone, depth=0, width=1, edge=tone)
    c.line([(x(60 + 2.35 * k), base - cells(60 + 2.35 * k)) for k in range(401)], 6, "#2a4a6a")
    c.arrow([(170, base + 2), (170, 120)], 5, INK, 20)
    c.arrow([(168, base), (1130, base)], 5, INK, 20)
    for glow in (200, 400, 600, 800):
        c.line([(x(glow), base), (x(glow), base + 14)], 4.5, INK)
        c.text(x(glow), base + 42, str(glow), 30)
    for k in range(1, 5):
        c.line([(156, base - 100 * k), (170, base - 100 * k)], 4.5, INK)
        c.text(118, base - 100 * k, str(100 * k), 28)
    c.text(230, 88, "number of cells", 29)
    c.text(660, base + 96, "glow of the DNA dye in one cell", 29)
    for k, part in enumerate(spec.parts):
        glow = SORTED[part]
        y = base - cells(glow)
        c.label((x(glow), y + 16), (x(glow) + 78, y - 72), str(k + 1))
    return c.save(spec.asset_id)


# ---- Q2: what glucose turns into ---------------------------------------------------------
def make_glucose_tube_curves(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfcfe")
    tones = ("#2f6fc0", "#e0862a", "#8a3fa8")
    for part, (px, py) in zip(spec.parts, corners):
        x0, x1, base = px + 104, px + 546, py + 336
        y = lambda v, base=base: base - 124 * v
        end = TUBES[part]
        shape = {"cytosol": ([1, .8, .67, .61, .6, .6, .6], [0, .4, .66, .78, .8, .8, .8], [0] * 7),
                 "lactate": ([1, .83, .66, .49, .32, .15, 0], [0, .06, .06, .06, .06, .06, .05], [0, .28, .62, .96, 1.3, 1.64, 1.95]),
                 "blocked": ([1] * 7, [0] * 7, [0] * 7),
                 "mitochondria": ([1, .72, .46, .24, .08, 0, 0], [0, .3, .36, .3, .18, .05, 0], [0] * 7)}[part]
        c.arrow([(x0, base + 2), (x0, py + 74)], 4.5, INK, 17)
        c.arrow([(x0, base), (x1 + 16, base)], 4.5, INK, 17)
        c.text(x1 - 26, base + 26, "time", 24)
        for k, values in enumerate(shape):
            assert abs(values[-1] - end[k]) < 1e-9
            if part != "lactate" and k == 2:
                continue
            pts = smooth([(x0 + 4 + (x1 - x0 - 24) * j / 6, y(v) - (4 if v == 0 else 0)) for j, v in enumerate(values)])
            c.line(pts, 10, "#ffffff")
            c.line(pts, 6.6, tones[k])
    for x, tone, words, tx in ((250, tones[0], "glucose", 372), (530, tones[1], "pyruvate", 672), (820, tones[2], "lactate", 938)):
        c.line([(x, 857), (x + 54, 857)], 7, tone)
        c.text(tx, 857, words, 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q5: a blot of four cell parts -----------------------------------------------------------
def make_blot_of_cell_parts(spec) -> Path:
    c = Canvas(1200, 800)
    places = ("in the cytosol", "in membranes", "bound to DNA", "in the cytoskeleton")
    for row, (name, where) in enumerate(zip(MARKERS, places)):
        y = 226 + 152 * row
        c.solid(rounded(60, y - 58, 726, y + 58, 10), "#eceff2", depth=5, shadow=3, width=2.6, edge="#8a96a2")
        for k, part in enumerate(spec.parts):
            strength = LANES[part][row]
            if strength:
                x = 150 + 162 * k
                band = smooth([(x - 60, y - 4), (x - 52, y - 15), (x, y - 11), (x + 52, y - 15), (x + 60, y - 4), (x + 52, y + 13), (x, y + 16), (x - 52, y + 13)], True)
                soft = [(x + (a - x) * 1.12, y + (b - y) * 1.5) for a, b in band]
                c.shape(soft, mix("#eceff2", "#20262e", 0.22 * strength), depth=0)
                c.shape(band, mix("#eceff2", "#161b22", 0.25 + 0.7 * strength), depth=0)
        c.text(952, y - 20, name, 34)
        c.text(952, y + 24, where, 27, "#4a5562")
    for k in range(4):
        c.badge(150 + 162 * k, 104, str(k + 1), 30)
    return c.save(spec.asset_id)


# ---- Q6: beans sprouting at four temperatures ----------------------------------------------------
def make_sprouting_bean_tubes(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7faf6")
    for part, (px, py) in zip(spec.parts, corners):
        warm, minutes = SPROUTS[part]
        tx = px + 190                                      # tube with beans held over the dye
        c.solid(rounded(tx - 58, py + 58, tx + 58, py + 366, 54), "#eef7fb", depth=5, shadow=4, width=3.4, edge="#5a7a8a")
        c.solid(smooth([(tx - 51, py + 286), (tx + 51, py + 286), (tx + 50, py + 326), (tx + 26, py + 356), (tx - 26, py + 356), (tx - 50, py + 326)], True), "#eed24a", depth=9, width=2, edge="#8a7410")
        c.solid(rounded(tx - 54, py + 236, tx + 54, py + 252, 6), "#ffffff", depth=4, width=2.2, edge="#8a96a2")
        for k, (a, b) in enumerate(((-28, 216), (6, 220), (32, 212), (-12, 184), (20, 180))):
            root = smooth([(tx + a - 6, py + b - 8), (tx + a + 4, py + b - 24), (tx + a - 5, py + b - 40)])
            c.line(root, 7, "#8a7a4a")
            c.line(root, 4, "#fbf6e0")
            c.solid(ellipse(tx + a, py + b, 19, 14, 20 - 14 * k), "#8fbf5a", depth=8, shadow=1, width=2.2, edge="#3f6a1f")
        c.solid(rounded(tx - 47, py + 38, tx + 47, py + 84, 9), "#b98a5a", depth=8, shadow=2, width=2.8, edge="#5a3a1a")
        mx, top, low = px + 338, py + 72, py + 300        # thermometer
        level = low - (low - top - 14) * warm / 70
        c.solid(rounded(mx - 15, top, mx + 15, low + 20, 15), "#ffffff", depth=5, shadow=3, width=3, edge="#5a6672")
        c.solid(rounded(mx - 6, level, mx + 6, low + 22, 5), "#d9384a", depth=2, width=1, edge="#a01f30")
        c.solid(ellipse(mx, low + 38, 25, 25), "#d9384a", depth=9, width=3, edge="#7a1a26")
        for k in range(8):
            y = low - (low - top - 14) * k / 7
            c.line([(mx + 16, y), (mx + 27, y)], 3, "#5a6672")
        c.text(px + 474, py + 100, f"{warm} °C", 38)
        cx, cy = px + 474, py + 222                        # clock with the minutes shaded
        c.solid(ellipse(cx, cy, 68, 68), "#ffffff", depth=6, shadow=3, width=4, edge=INK)
        turn = lambda m, r: (cx + r * math.sin(math.tau * m / 60), cy - r * math.cos(math.tau * m / 60))
        c.solid([(cx, cy)] + [turn(minutes * k / 40, 57) for k in range(41)], "#f6b04a", depth=0, width=1.6, edge="#a5640a")
        for k in range(12):
            c.line([turn(5 * k, 58), turn(5 * k, 65)], 3.4, INK)
        c.line([(cx, cy), turn(minutes, 52)], 5, INK)
        c.solid(ellipse(cx, cy, 6, 6), INK, depth=0, width=1)
        c.text(cx, py + 330, f"{minutes} min", 36)
    c.text(600, 857, "time until the breath of the beans turns the dye yellow", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q10: three tests on one sample ------------------------------------------------------------------
def make_three_food_tests(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fafbfc")
    for part, (px, py) in zip(spec.parts, corners):
        benedict, biuret, paper = RESULTS[part]
        for x, tone, word in ((px + 142, "#c8502a" if benedict else "#4a9ae0", "Benedict"), (px + 304, "#7a3fb0" if biuret else "#9fd0ee", "biuret")):
            c.solid(rounded(x - 41, py + 66, x + 41, py + 318, 39), "#f2f8fb", depth=5, shadow=4, width=3.4, edge="#5a7a8a")
            c.solid([(x - 34, py + 168), (x + 34, py + 168)] + [(x + 34 * math.cos(math.radians(a)), py + 270 + 36 * math.sin(math.radians(a))) for a in range(0, 181, 9)], tone, depth=12, width=2, edge=_dark(tone))
            c.solid(rounded(x - 49, py + 56, x + 49, py + 76, 9), "#e4eef3", depth=4, width=2.8, edge="#5a7a8a")
            c.line([(x - 24, py + 96), (x - 24, py + 152)], 6, "#ffffff")
            c.text(x, py + 348, word, 25)
        x, y = px + 474, py + 196
        c.solid(rounded(x - 76, y - 98, x + 76, y + 98, 5), "#ffffff", depth=5, shadow=4, width=2.8, edge="#8a8474")
        for k in range(5):
            c.line([(x - 60, y - 70 + 35 * k), (x + 60, y - 70 + 35 * k)], 2, "#e2ddd0")
        if paper:
            c.solid(blob(x, y, 52, 58, 0.1, 5), "#d9cb9c", depth=0, width=2.6, edge="#a5945a")
            c.solid(blob(x - 5, y - 6, 34, 38, 0.1, 6), "#e9dfbd", depth=0, width=1, edge="#e9dfbd")
        c.text(x, py + 348, "paper", 25)
    for x, tone, words, tx in ((150, "#c8502a", "sugar", 216), (400, "#7a3fb0", "peptide bonds", 542), (760, "#d9cb9c", "grease spot", 882)):
        c.solid(rounded(x - 17, 842, x + 17, 872, 6), tone, depth=5, width=2.2, edge=_dark(tone))
        c.text(tx, 857, words, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
