"""Vesicles, poisoned mitochondria, ATP by stage, objective lenses and base shares.

Drawn with the illustration kit from ``otk.sets._support.vesicle_diagrams``. Every picture is
original; the bars for treated mitochondria are illustrative.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels

GRID = "#d9dfe6"
MEMBRANE = "#c9883a"


# ---- Q11: ways in and out of a cell in vesicles -----------------------------
def _coat(c: Canvas, points, colour=MEMBRANE, width=13) -> None:
    c.line(points, width + 4, "#7a4a14")
    c.tube(points, width, colour, depth=5)


def _pocket(px: float, y: float, cx: float, wide: float, deep: float, neck: float) -> list:
    """The cell's surface with a pocket sinking from it."""
    left, right = [(px + 22, y), (cx - neck - 60, y), (cx - neck - 16, y + 8)], [(cx + neck + 16, y + 8), (cx + neck + 60, y), (px + 554, y)]
    low = [(cx - wide, y + deep * 0.55), (cx - wide * 0.62, y + deep * 0.93), (cx, y + deep), (cx + wide * 0.62, y + deep * 0.93), (cx + wide, y + deep * 0.55)]
    return smooth([*left, *low, *right])


def make_vesicle_kinds(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eaf4fa")
    for part, (px, py) in zip(spec.parts, corners):
        y, cx = py + 158, px + 300
        wide, deep, neck = {"phagocytosis": (112, 172, 74), "pinocytosis": (40, 82, 12),
                            "receptor": (70, 118, 34), "exocytosis": (70, 112, 34)}[part]
        line = _pocket(px, y, cx, wide, deep, neck)
        c.shape([*line, (px + 554, py + 378), (px + 22, py + 378)], "#fbeccb", depth=0)
        _coat(c, line)
        if part == "phagocytosis":
            for side in (-1, 1):                           # folds reaching round the bacterium
                c.solid(smooth([(cx + side * 92, y + 14), (cx + side * 126, y - 14), (cx + side * 112, y - 58), (cx + side * 80, y - 62), (cx + side * 80, y - 22)], True),
                        "#fbeccb", depth=9, width=5, edge="#a86a24")
            c.solid(rounded(cx - 66, y + 18, cx + 66, y + 82, 32), "#6fae6a", depth=22, shadow=5, width=3)
            for k in range(7):
                c.line([(cx - 48 + 16 * k, y + 20), (cx - 52 + 16 * k, y + 4)], 3, "#3f6e3c")
                c.line([(cx - 48 + 16 * k, y + 80), (cx - 52 + 16 * k, y + 96)], 3, "#3f6e3c")
            c.line(smooth([(cx - 40, y + 50), (cx - 18, y + 38), (cx + 4, y + 58), (cx + 26, y + 42), (cx + 42, y + 52)]), 5, "#33542f")
        elif part == "pinocytosis":
            colours = ("#4f8fd0", "#d9823f", "#7a5fc0")
            for k in range(26):                            # whatever is dissolved outside
                x, h = px + 200 + 11.4 * k, py + 34 + (k * 47) % 88
                c.solid(ellipse(x, h, 7, 7), colours[k % 3], depth=5, width=1.4)
            for k, (dx, dy) in enumerate(((-14, 24), (12, 34), (-8, 50), (14, 58))):
                c.solid(ellipse(cx + dx, y + dy, 7, 7), colours[k % 3], depth=5, width=1.4)
            for vx, vy in ((px + 176, py + 306), (px + 378, py + 312)):
                c.outline(ellipse(vx, vy, 37, 37), 13, "#7a4a14")
                c.shape(ellipse(vx, vy, 33, 33), "#eaf4fa", depth=0)
                c.outline(ellipse(vx, vy, 37, 37), 9, MEMBRANE)
                for k, (dx, dy) in enumerate(((-12, -8), (12, -4), (0, 14))):
                    c.solid(ellipse(vx + dx, vy + dy, 7, 7), colours[k], depth=5, width=1.4)
        else:
            inward = part == "receptor"
            if inward:
                for k in range(9):                         # Y-shaped receptors, each holding its own ligand
                    a = math.radians(200 - 27.5 * k)
                    bx, by = cx + 62 * math.cos(a), y + 56 + 52 * math.sin(a)
                    if by < y + 14:
                        continue
                    ix, iy = cx + 38 * math.cos(a), y + 50 + 30 * math.sin(a)
                    c.line([(bx, by), (ix, iy)], 6, "#2f6aa3")
                    c.solid(ellipse(ix, iy, 10, 10), "#d9543f", depth=6, width=1.8)
                for k in range(11):                        # the coat under the pit
                    a = math.radians(196 - 21.2 * k)
                    c.solid(ellipse(cx + 88 * math.cos(a), y + 48 + 86 * math.sin(a), 8, 8), "#5a8f5a", depth=5, width=1.6)
                for k in range(14):
                    x, h = px + 204 + 22 * k, py + 34 + (k * 37) % 84
                    c.solid(ellipse(x, h, 10, 10) if k % 3 == 0 else rounded(x - 8, h - 8, x + 8, h + 8, 2), "#d9543f" if k % 3 == 0 else "#9aa7b5", depth=5, width=1.6)
                vx, vy = px + 146, py + 312
                for k in range(12):
                    a = math.radians(30 * k)
                    c.solid(ellipse(vx + 58 * math.cos(a), vy + 58 * math.sin(a), 7.5, 7.5), "#5a8f5a", depth=5, width=1.6)
            else:
                for k in range(15):                        # contents pouring out
                    c.solid(ellipse(cx - 40 + (k * 31) % 82, y + 82 - 13 * k, 9, 9), "#8c5fc0", depth=6, width=1.6)
                c.arrow([(cx + 96, y - 24), (cx + 96, y - 104)], 8, INK, 26)
                vx, vy = px + 146, py + 312
            c.shape(ellipse(vx, vy, 40, 40), "#eaf4fa" if inward else "#f0e6fa", depth=0)
            c.outline(ellipse(vx, vy, 43, 43), 13, "#7a4a14")
            c.outline(ellipse(vx, vy, 43, 43), 9, MEMBRANE)
            for k in range(6):
                a = math.radians(60 * k)
                c.solid(ellipse(vx + 22 * math.cos(a), vy + 22 * math.sin(a), 9, 9), "#d9543f" if inward else "#8c5fc0", depth=6, width=1.6)
        if part != "exocytosis":
            c.arrow([(px + 520, y - 88), (px + 520, y - 22)], 8, INK, 26)
        c.text(px + 482, py + 360, "inside", 23, "#7a5a20", italic=True)
        c.text(px + 128, py + 26, "outside", 23, "#4a6a80", italic=True)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q12: mitochondria given a poison ---------------------------------------
def make_mito_poisons(spec) -> Path:
    from otk.sets._support.vesicle_diagrams import MITO_STATES
    c = Canvas(1200, 868)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        left, base = px + 140, py + 326
        for percent in (0, 50, 100, 150):
            y = base - 1.55 * percent
            c.line([(left, y), (left + 400, y)], 1.8, GRID)
            c.text(left - 36, y, str(percent), 22)
        for k in range(17):                                # the untreated level
            c.line([(left + 24 * k, base - 155), (left + 24 * k + 13, base - 155)], 2.6, "#7d8b99")
        for k, (value, colour, words) in enumerate(zip(MITO_STATES[part], ("#4f8fd0", "#d9823f", "#3f9a5a"), ("O₂ used", "H⁺ gradient", "ATP made"))):
            x, high = left + 62 + 140 * k, 1.55 * value
            c.solid(rounded(x - 36, base - high, x + 36, base, min(7, high / 2)), colour, depth=13, shadow=3, width=2.4)
            c.text(x, base - high - 19, str(value), 24)
            c.text(x, base + 28, words, 20)
        c.line([(left, base - 286), (left, base), (left + 400, base)], 3.4, INK)
    c.text(600, 846, "% of an untreated mitochondrion", 25, "#4a5a69")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q13: where ATP comes from ----------------------------------------------
def make_atp_stages(spec) -> Path:
    c = Canvas(1200, 850)
    c.solid(rounded(14, 14, 1186, 836, 60), "#fdf3df", depth=0, width=4, edge="#c9a15a")
    c.text(160, 56, "cytosol", 27, "#8a6420", italic=True)
    outer = smooth([(470, 330), (560, 190), (800, 128), (1040, 170), (1140, 330), (1140, 560), (1040, 740), (800, 790), (560, 730), (470, 590)], True)
    c.solid(outer, "#f2b48c", depth=24, shadow=8, width=4, edge="#9a4f26")
    folds = [(530, 460), (548, 330), (620, 240), (680, 212), (704, 300), (736, 306), (752, 198), (840, 180), (862, 280), (896, 284), (910, 186), (1010, 220), (1082, 330),
             (1096, 460), (1082, 590), (1010, 690), (918, 726), (900, 634), (866, 634), (850, 738), (760, 730), (742, 622), (708, 622), (690, 716), (612, 676), (548, 590)]
    inner = smooth(folds, True, 10)
    c.solid(inner, "#fde4cf", depth=10, width=9, edge="#b5552a")
    c.text(1000, 768, "mitochondrion", 24, "#7a3a18", italic=True)

    def stage(x, y, colour, wide=150, high=74):
        c.solid(rounded(x - wide / 2, y - high / 2, x + wide / 2, y + high / 2, 22), colour, depth=14, shadow=5, width=3)

    def chain(x, y, count, colour="#4a5663"):
        for k in range(count):
            c.solid(ellipse(x + 21 * (k - (count - 1) / 2), y, 11, 11), colour, depth=7, shadow=1.5, width=1.8)
    chain(224, 130, 6)
    c.text(224, 168, "glucose", 25)
    c.arrow([(224, 190), (224, 262)], 7, INK, 24)
    stage(224, 304, "#8cc084")
    c.arrow([(224, 342), (224, 420)], 7, INK, 24)
    for dy in (446, 474):
        chain(224, dy, 3)
    c.text(224, 512, "2 pyruvate", 25)
    c.arrow([(306, 460), (560, 460)], 7, INK, 24)
    stage(640, 460, "#e8c14e", 132)
    c.arrow([(706, 460), (762, 460)], 7, INK, 24)
    ring = [(850 + 78 * math.cos(math.radians(a)), 460 + 78 * math.sin(math.radians(a))) for a in range(-160, 171, 10)]
    c.arrow(ring, 21, "#4f8fd0", 46)
    c.arrow([(930, 430), (1000, 372)], 7, INK, 24)
    for k, (x, y) in enumerate(((1066, 352), (1090, 406), (1096, 462), (1090, 518))):
        c.solid(ellipse(x, y, 23, 27), ("#c06a9a", "#9a5fc0", "#c06a9a", "#d9543f")[k], depth=15, shadow=3, width=2.4)
    c.arrow([(224, 560), (224, 640)], 7, "#8a97a5", 24)
    c.text(224, 672, "lactate or ethanol", 25, "#5a6570")
    c.text(224, 706, "(no oxygen)", 23, "#5a6570")
    places = {"glycolysis": ((224, 304), (90, 304)), "link": ((640, 440), (610, 352)), "krebs": ((850, 382), (806, 330)), "chain": ((1080, 380), (1156, 250))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q14: objective lenses --------------------------------------------------
def make_objective_lenses(spec) -> Path:
    from otk.sets._support.vesicle_diagrams import OBJECTIVES
    c = Canvas(1200, 830)
    corners = _panels(c)
    bands = {"four": "#d9543f", "ten": "#e8c14e", "forty": "#4f8fd0", "hundred": "#f4f4f4"}
    for part, (px, py) in zip(spec.parts, corners):
        power, aperture, _, oil = OBJECTIVES[part]
        cx, glass = px + 206, py + 322
        gap = {"four": 122, "ten": 74, "forty": 22, "hundred": 13}[part]
        tip = glass - gap
        half = {"four": 40, "ten": 32, "forty": 24, "hundred": 17}[part]
        c.solid(rounded(px + 56, glass, px + 356, glass + 20, 4), "#cfe6f0", depth=7, shadow=5, width=2.4, edge="#6f93a6")
        c.shape(ellipse(cx, glass + 5, 46, 5), "#79ad63", depth=3)
        top = py + 24
        c.solid([(cx - 66, top), (cx + 66, top), (cx + 66, tip - 62), (cx + half + 9, tip - 26), (cx + half, tip), (cx - half, tip), (cx - half - 9, tip - 26), (cx - 66, tip - 62)],
                "#c3ccd5", depth=30, shadow=6, width=3, edge="#55626f")
        band = min(tip - 78, top + 118)
        c.solid(rounded(cx - 66, band - 12, cx + 66, band + 4, 2), bands[part], depth=5, width=2.2, edge="#55626f")
        if tip - 78 - top > 60:
            c.text(cx, top + 34, f"{power}×", 32)
        if oil:
            c.shape(smooth([(cx - half - 1, tip - 5), (cx - 30, glass - 1), (cx, glass), (cx + 30, glass - 1), (cx + half + 1, tip - 5)]) + [(cx - half - 1, tip - 5)],
                    "#f0c23c", depth=6, alpha=0.85)
        c.text(px + 470, py + 152, f"{power}×", 48)
        c.text(px + 470, py + 212, f"NA {aperture:.2f}", 27, "#4a5a69")
        c.text(px + 470, py + 256, "eyepiece 10×", 23, "#4a5a69")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q20: base shares -------------------------------------------------------
def make_base_shares(spec) -> Path:
    from otk.sets._support.vesicle_diagrams import BASES
    colours = {"A": "#4f9a5a", "G": "#e0a02e", "C": "#4f8fd0", "T": "#d9543f", "U": "#8c5fc0"}
    c = Canvas(1200, 868)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        left, base = px + 132, py + 326
        for percent in (0, 10, 20, 30):
            y = base - 8.4 * percent
            c.line([(left, y), (left + 400, y)], 1.8, GRID)
            c.text(left - 32, y, str(percent), 23)
        letters = "AGCT" if part.endswith("dna") else "AGCU"
        for k, (letter, value) in enumerate(zip(letters, BASES[part])):
            x, high = left + 58 + 95 * k, 8.4 * value
            c.solid(rounded(x - 31, base - high, x + 31, base, 6), colours[letter], depth=12, shadow=3, width=2.4)
            c.text(x, base - high + 24, str(value), 25, "#ffffff")
            c.text(x, base + 31, letter, 29, mix(colours[letter], "#1c2430", 0.35))
        c.line([(left, base - 280), (left, base), (left + 400, base)], 3.4, INK)
    c.text(600, 846, "% of the bases", 25, "#4a5a69")
    _letters(c, corners)
    return c.save(spec.asset_id)
