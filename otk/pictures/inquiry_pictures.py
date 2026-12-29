"""Reports of one experiment, wells of blood cells, design steps, element shares and glucose uptake.

Drawn with the illustration kit from ``otk.sets._support.inquiry_diagrams``. Every picture is
original; the element shares are worked out from chemical formulas.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from .illustration import INK, Canvas, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels

GRID = "#d9dfe6"


# ---- Q1: four reports of one notebook ---------------------------------------
def make_report_graphs(spec) -> Path:
    from otk.sets._support.inquiry_diagrams import NOTEBOOK, REPORTS
    c = Canvas(1200, 1010)
    c.solid(rounded(40, 14, 1160, 162, 14), "#fffbe9", depth=0, shadow=5, edge="#b9a76a", width=2.4)
    for y in (64, 112):
        c.line([(64, y), (1140, y)], 1.8, "#c9d8ea")
    c.line([(300, 24), (300, 152)], 2.4, "#e39a94")
    c.text(168, 42, "Notebook", 27, "#7a5a1c", italic=True)
    c.text(168, 88, "Fertiliser (g)", 25)
    c.text(168, 137, "Height (cm)", 25)
    for k, (dose, high) in enumerate(NOTEBOOK.items()):
        c.text(376 + 136 * k, 88, str(dose), 27)
        c.text(376 + 136 * k, 137, str(high), 27)
    corners = [(12, 184), (612, 184), (12, 597), (612, 597)]
    for x, y in corners:
        c.solid(rounded(x, y, x + 576, y + 398, 24), "#f6f9fb", depth=0, edge="#c3ced9", width=2)
    for part, (px, py) in zip(spec.parts, corners):
        left, base = px + 142, py + 316

        def at(dose, high):
            return left + 54 * dose, base - 22.5 * high
        for high in (0, 3, 6, 9, 12):
            _, y = at(0, high)
            c.line([(left - 12, y), (left + 414, y)], 1.8, GRID)
            c.text(left - 36, y, str(high), 22)
        for dose in range(8):
            c.text(at(dose, 0)[0], base + 26, str(dose), 22)
        c.line([(left - 12, base - 280), (left - 12, base), (left + 414, base)], 3.4, INK)
        c.text(px + 330, py + 24, "Height (cm)", 21)
        c.text(px + 325, base + 60, "Fertiliser (g)", 21)
        for dose, high in REPORTS[part].items():
            c.solid(ellipse(*at(dose, high), 11, 11), "#2f7fc4", depth=8, shadow=2, width=2)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q2: two wells of white blood cells -------------------------------------
def make_il2_wells(spec) -> Path:
    from otk.sets._support.inquiry_diagrams import WELLS
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        for side, (dose, heat, hours) in enumerate(WELLS[part]):
            cx, cy = px + 172 + 262 * side, py + 126
            c.solid(ellipse(cx, cy, 104, 104), "#dfe8f0", depth=16, shadow=5, width=3, edge="#7d8fa1")
            c.solid(ellipse(cx, cy, 88, 88), "#f7c9cf" if dose else "#fbe6e2", depth=14, width=2.2, edge="#b98a90")
            rng = Random(5 + side)
            spots: list[tuple[float, float]] = []
            while len(spots) < 13:                         # the same number of cells in every well
                a, r = rng.uniform(0, math.tau), 70 * math.sqrt(rng.random())
                spot = (cx + r * math.cos(a), cy + r * math.sin(a))
                if all(math.dist(spot, other) > 29 for other in spots):
                    spots.append(spot)
            for x, y in spots:
                c.solid(ellipse(x, y, 13, 13), "#f4f1fb", depth=7, shadow=1.5, width=1.8, edge="#7a6aa6")
                c.shape(ellipse(x + 1.5, y + 1, 7.5, 8.5), "#7e63b8", depth=5)
            for row, (words, colour) in enumerate(((f"IL-2: {dose} IU/mL", "#a3303f" if dose else INK),
                                                   (f"{heat} °C", INK), (f"{hours} hours", INK))):
                c.text(cx, py + 264 + 40 * row, words, 26, colour)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q3: steps of a design --------------------------------------------------
def _larva(c: Canvas, x: float, y: float, size: float, angle: float) -> None:
    t = math.radians(angle)
    line = [(x + size * (k / 8 - 0.5) * math.cos(t) - 5 * math.sin(k * 0.8) * math.sin(t),
             y + size * (k / 8 - 0.5) * math.sin(t) + 5 * math.sin(k * 0.8) * math.cos(t)) for k in range(9)]
    c.line(line, size * 0.27 + 4, "#7a6233")
    c.tube(line, size * 0.27, "#e6d3a0", depth=6)
    for k in range(1, 8):
        (ax, ay), r = line[k], size * 0.12
        c.line([(ax - r * math.sin(t), ay + r * math.cos(t)), (ax + r * math.sin(t), ay - r * math.cos(t))], 1.8, "#a68a4e")


def _pan(c: Canvas, x: float, y: float, colour: str) -> None:
    c.solid(smooth([(x - 66, y), (x - 44, y + 26), (x, y + 32), (x + 44, y + 26), (x + 66, y)]) + [(x - 66, y)], "#b9c6d2",
            depth=12, shadow=3, width=2.4, edge="#5a6a7a")
    c.solid(smooth([(x - 52, y), (x - 30, y - 22), (x, y - 30), (x + 30, y - 22), (x + 52, y)]) + [(x - 52, y)], colour, depth=12, width=2)


def make_design_steps(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    bars = ((0.95, "#5a9a4a"), (0.42, "#7a5230"), (0.7, "#d9a441"))
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 300
        if part == "gather":                               # books and a magnifier over a larva
            for k, (colour, wide) in enumerate((("#b5483a", 150), ("#3f7fb0", 168), ("#4f8f5a", 140))):
                y = py + 330 - 40 * k
                c.solid(rounded(px + 60, y - 18, px + 60 + wide, y + 18, 6), colour, depth=9, shadow=3, width=2.4)
                c.solid(rounded(px + 68 + wide - 16, y - 12, px + 66 + wide, y + 12, 3), "#fdf8ea", depth=0, width=1.6, edge="#a89a74")
            for side in (-1, 1):                           # an open book
                x = px + 390
                c.solid(smooth([(x, py + 96), (x + side * 70, py + 74), (x + side * 154, py + 88)]) + smooth(
                    [(x + side * 154, py + 300), (x + side * 70, py + 288), (x, py + 312)]), "#fffdf5", depth=16, shadow=4, width=2.6, edge="#8a7a52")
            for side in (-1, 1):
                for row in range(6):
                    if side == 1 and row < 4:
                        continue
                    y = py + 122 + 27 * row
                    c.line([(px + 390 + side * 24, y + 6), (px + 390 + side * 134, y)], 4, "#b9c2cc")
            _larva(c, px + 462, py + 158, 92, -20)
            c.line([(px + 506, py + 212), (px + 548, py + 268)], 19, "#4a3a2a")
            c.tube([(px + 506, py + 212), (px + 548, py + 268)], 14, "#9a6a3a", depth=6)
            c.shape(ellipse(px + 464, py + 160, 66, 66), "#cfe6f5", depth=0, alpha=0.35)
            c.outline(ellipse(px + 464, py + 160, 66, 66), 9, "#5a6a7a")
        elif part == "plan":                               # a blueprint of the trial
            c.solid(rounded(px + 100, py + 44, px + 540, py + 350, 10), "#2f6aa3", depth=0, shadow=6, width=3, edge="#1b3f63")
            for k in range(1, 11):
                c.line([(px + 100 + 40 * k, py + 48), (px + 100 + 40 * k, py + 346)], 1.2, "#5b8fc0")
            for k in range(1, 8):
                c.line([(px + 104, py + 44 + 38 * k), (px + 536, py + 44 + 38 * k)], 1.2, "#5b8fc0")
            for k in range(3):
                x = px + 140 + 130 * k
                c.outline(rounded(x, py + 136, x + 100, py + 226, 8), 3.6, "#ffffff")
                c.line([(x + 8, py + 176), (x + 92, py + 176)], 3, "#ffffff")
                c.text(x + 50, py + 108, f"Feed {k + 1}", 23, "#ffffff")
                c.text(x + 50, py + 202, "50", 25, "#ffffff")
            c.line([(px + 140, py + 258), (px + 500, py + 258)], 3, "#ffffff")
            for x in (px + 140, px + 500):
                c.line([(x, py + 248), (x, py + 268)], 3, "#ffffff")
            c.text(cx + 20, py + 292, "14 days", 25, "#ffffff")
            c.line([(px + 462, py + 372), (px + 552, py + 262)], 18, "#8a5a14")
            c.tube([(px + 462, py + 372), (px + 552, py + 262)], 14, "#f0b63c", depth=5)
            c.solid([(px + 455, py + 366), (px + 469, py + 378), (px + 446, py + 391 - 6)], "#f3dcb4", depth=0, width=2, edge="#5a4020")
        elif part == "test":                               # weighing larvae against left-over feed
            c.solid(rounded(cx - 120, py + 338, cx + 120, py + 362, 10), "#6d7f90", depth=9, shadow=4, width=2.6)
            c.solid(rounded(cx - 9, py + 92, cx + 9, py + 342, 6), "#8a9bab", depth=7, width=2.4)
            c.line([(cx - 164, py + 128), (cx + 164, py + 82)], 17, "#4a5a69")
            c.tube([(cx - 164, py + 128), (cx + 164, py + 82)], 12, "#9fb0c0", depth=5)
            c.solid(ellipse(cx, py + 105, 15, 15), "#d9a441", depth=7, width=2.4)
            for side, top in ((-1, 128), (1, 82)):
                x, y = cx + side * 164, py + top
                for dx in (-60, 60):
                    c.line([(x, y), (x + dx, y + 130)], 2.6, "#5a6a7a")
                _pan(c, x, y + 130, "#e9dcb6" if side < 0 else "#7a5230")
            for dx, dy, turn in ((-26, 112, 12), (22, 114, -16), (-2, 94, 4)):
                _larva(c, cx - 164 + dx, py + 128 + dy, 56, turn)
            for x, words in ((cx - 164, "larvae"), (cx + 164, "feed left")):
                c.text(x, py + (322 if x < cx else 278), words, 24)
        else:                                              # a poster in front of listeners
            for dx in (-1, 1):
                c.line([(cx + dx * 60, py + 210), (cx + dx * 116, py + 312)], 9, "#8a5a34")
            c.solid(rounded(cx - 176, py + 28, cx + 176, py + 240, 8), "#ffffff", depth=0, shadow=6, width=3.2, edge="#5a6a7a")
            c.solid(rounded(cx - 176, py + 28, cx + 176, py + 72, 8), "#3f7fb0", depth=0, width=2)
            c.text(cx, py + 50, "Best feed: soybean", 25, "#ffffff")
            c.line([(cx - 150, py + 96), (cx - 150, py + 218), (cx + 6, py + 218)], 3.2, INK)
            for k, (share, colour) in enumerate(bars):
                x = cx - 126 + 44 * k
                c.solid(rounded(x - 14, py + 216 - 108 * share, x + 14, py + 217, 3), colour, depth=6, width=1.8)
            for row in range(5):
                c.line([(cx + 34, py + 102 + 26 * row), (cx + (150 if row % 2 else 132), py + 102 + 26 * row)], 5, "#b9c2cc")
            for k, colour in enumerate(("#d9826a", "#6a9ad0", "#7ab07a", "#b58ac8", "#e0b050")):
                x = px + 108 + 92 * k
                c.solid(smooth([(x - 44, py + 389), (x - 38, py + 352), (x, py + 338), (x + 38, py + 352), (x + 44, py + 389)]) + [(x - 44, py + 389)],
                        colour, depth=14, width=2.4)
                c.solid(ellipse(x, py + 316, 25, 28), "#3a2a22" if k % 2 else "#5a3d2a", depth=14, shadow=2, width=2.2, edge="#241810")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q7: elements in four kinds of compound ---------------------------------
def make_element_shares(spec) -> Path:
    from otk.sets._support.inquiry_diagrams import shares
    colours = {"C": "#5a6570", "H": "#9fb4c8", "O": "#d9543f", "N": "#3f7fc4", "P": "#e08a2e", "S": "#d8b92e"}
    c = Canvas(1200, 860)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        left, base = px + 122, py + 330
        for percent in (0, 20, 40, 60, 80):
            y = base - 3.35 * percent
            c.line([(left, y), (left + 420, y)], 1.8, GRID)
            c.text(left - 30, y, str(percent), 22)
        found = shares(part)
        for k, (atom, colour) in enumerate(colours.items()):
            x, high = left + 42 + 68 * k, 3.35 * found.get(atom, 0)
            if high:
                c.solid(rounded(x - 23, base - max(high, 3), x + 23, base, min(5, high / 2)), colour, depth=9, shadow=2, width=2)
            words = f"{found[atom]:.0f}" if atom in found else "0"
            c.text(x, base - high - 18, words, 22)
            c.text(x, base + 30, atom, 27, mix(colour, "#1c2430", 0.35))
        c.line([(left, base - 280), (left, base), (left + 420, base)], 3.4, INK)
    c.text(600, 842, "% of the mass", 25, "#4a5a69")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q10: glucose going into a cell -----------------------------------------
def make_glucose_uptake(spec) -> Path:
    from otk.sets._support.inquiry_diagrams import uptake
    c = Canvas(1200, 820)
    left, right, top, base = 140, 1050, 70, 690

    def at(glucose, rate):
        return left + (right - left) * glucose / 60, base - (base - top) * rate / 210
    for rate in range(0, 201, 50):
        _, y = at(0, rate)
        c.line([(left, y), (right, y)], 1.8, GRID)
        c.text(left - 44, y, str(rate), 26)
    for glucose in range(0, 61, 10):
        x, _ = at(glucose, 0)
        c.line([(x, top), (x, base)], 1.8, GRID)
        c.text(x, base + 32, str(glucose), 26)
    colours = {"carrier": "#3f7fc4", "twice_carriers": "#3f9a5a", "competitor": "#d9543f", "lipid_only": "#8c5fc0"}
    for kind, colour in colours.items():
        c.line([at(k / 5, uptake(kind, k / 5)) for k in range(301)], 7, colour)
    c.line([(left, top - 16), (left, base), (right + 16, base)], 4, INK)
    c.text(322, 28, "Rate of glucose entry (%)", 27)
    c.text(600, base + 84, "Glucose outside the cell (mM)", 27)
    tips = {"carrier": (27, (560, 300)), "twice_carriers": (38, (830, 230)), "competitor": (18, (520, 610)), "lipid_only": (46, (990, 655))}
    for i, part in enumerate(spec.parts):
        glucose, where = tips[part]
        c.label(at(glucose, uptake(part, glucose)), where, str(i + 1))
    return c.save(spec.asset_id)
