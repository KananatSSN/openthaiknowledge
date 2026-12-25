"""Pollen mother cells, places of genes, alleles in populations, dominance and blood groups.

Drawn with the illustration kit from ``otk.sets._support.inheritance_diagrams``. Every
picture is original.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.inheritance_diagrams import HYBRIDS, POLLEN_PLANTS, POPULATIONS, antigens

from .cell_pictures import MATERNAL, PATERNAL, VACUOLE, _cell, _chloroplast, _mitochondrion, _nucleus
from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


# ---- Q111: chromosomes of a pollen mother cell ------------------------------

def make_pollen_mother_cells(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for (x, y), part in zip(corners, spec.parts):
        _cell(c, x + 304, y + 196, 218, 166)
        genes = POLLEN_PLANTS[part]
        for k, (dx, length) in enumerate(((-118, 178), (6, 142), (120, 106))):
            for side, colour in ((-1, MATERNAL), (1, PATERNAL)):
                px, py = x + 304 + dx + 24 * side, y + 196
                c.solid(place(rounded(-17, -length / 2, 17, length / 2, 16), px, py, 4 * side), colour, depth=13, shadow=2)
                allele = genes[2 * k + (side > 0)]
                c.solid(ellipse(px, py, 19, 19), "#ffffff", depth=0, width=2.2, edge=mix(colour, "#1c2430", 0.3))
                c.text(px, py - (1 if allele.isupper() else 2), allele, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q112: where genes are kept ---------------------------------------------

def make_gene_places(spec) -> Path:
    c = Canvas(1200, 744)
    c.solid(rounded(110, 40, 720, 680, 44), "#9dbb55", depth=26, shadow=10, edge="#55702a", width=3)
    c.solid(rounded(136, 66, 694, 654, 32), "#f3f8df", depth=22, edge="#b8874a", width=4, shade=0.12)
    c.solid(smooth([(430, 190), (560, 150), (640, 210), (650, 380), (600, 500), (440, 510), (380, 420), (384, 280)], True), VACUOLE,
            depth=40, shadow=4)
    _nucleus(c, 268, 212, 104)
    for x, y, angle in ((262, 408, 76), (520, 104, 2), (556, 584, -6)):
        _chloroplast(c, x, y, angle, 1.16)
    for x, y, angle in ((282, 566, 14), (404, 592, 50)):
        _mitochondrion(c, x, y, angle, 0.9 if x < 300 else 0.62)
    # A bacterium, drawn far larger than to scale.
    for k in range(3):
        path = [(1070 + 6 * t, 360 + 24 * (k - 1) + (9 + 0.18 * t) * math.sin(t / 2.1 + k)) for t in range(16)]
        c.line(smooth([(px - 6, py) for px, py in path]), 3.4, "#a07c42")
    c.solid(rounded(800, 270, 1080, 450, 88), "#c79a52", depth=26, shadow=6, width=3)
    c.solid(rounded(814, 284, 1066, 436, 74), "#fbeecb", depth=18, width=2, edge="#94703a")
    loop = [(866, 366), (878, 318), (916, 346), (944, 308), (972, 344), (1008, 322), (1022, 368), (990, 398), (958, 376), (930, 412),
            (898, 388)]
    c.line(smooth(loop, True) + [smooth(loop, True)[0]], 12, "#33518a")
    c.line(smooth(loop, True) + [smooth(loop, True)[0]], 7, "#6d95d6")
    c.text(415, 716, "Plant cell", 26)
    c.text(940, 488, "Bacterium", 26)
    places = {"nucleus": ((216, 168), (56, 120)), "mitochondrion": ((240, 566), (56, 610)), "chloroplast": ((252, 384), (56, 380)),
              "bacterium": ((944, 312), (1000, 190))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q113: alleles in four populations of beetles ---------------------------

ALLELES = {"1": "#d8443a", "2": "#3f78c4", "3": "#e8b02c"}
GENE_TONES = {"A": "#7a4fb0", "B": "#2f8f83", "C": "#c8702a"}


def _beetle(c: Canvas, x: float, y: float, colour: str) -> None:
    for side in (-1, 1):
        for dy, ey in ((-14, -34), (6, 8), (26, 48)):
            c.line(smooth([(x + 20 * side, y + dy), (x + 42 * side, y + (dy + ey) / 2 - 4), (x + 54 * side, y + ey)]), 4.6, "#2d333b")
        c.line(smooth([(x + 6 * side, y - 46), (x + 14 * side, y - 62), (x + 26 * side, y - 68)]), 3, "#2d333b")
    c.solid(ellipse(x, y - 42, 17, 13), "#3a424c", depth=8, width=1.8)
    c.solid(ellipse(x, y - 26, 27, 15), mix(colour, "#1c2430", 0.3), depth=9, width=1.8)
    c.solid(ellipse(x, y + 12, 34, 41), colour, depth=22, shadow=3, width=2.2)
    c.line([(x, y - 26), (x, y + 52)], 2.4, mix(colour, "#1c2430", 0.55))


def _alleles(c: Canvas, x: float, y: float, pair: str, tall: float, small: bool = False) -> None:
    for side, allele in zip((-1, 1), pair):
        px, half = x + (11.5 if small else 16) * side, 9 if small else 11
        colour = ALLELES.get(allele) or (GENE_TONES[allele.upper()] if allele.isupper() else mix(GENE_TONES[allele.upper()], "#ffffff", 0.62))
        c.solid(rounded(px - half, y - tall / 2, px + half, y + tall / 2, half - 1), "#c5ced8", depth=8, width=1.8)
        c.solid(rounded(px - half - 1.5, y - 14, px + half + 1.5, y + 14, 4), colour, depth=5, width=1.6)
        c.text(px, y - (0 if allele.isupper() or allele.isdigit() else 1), allele, 17 if small else 19,
               "#ffffff" if allele.isupper() or allele in "12" else INK)


def make_beetle_alleles(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for (x, y), part in zip(corners, spec.parts):
        for k, beetle in enumerate(POPULATIONS[part]):
            several = len(beetle) > 1
            cx, cy = x + (94 if several else 150) + (264 if several else 230) * (k % 2), y + (140 if several else 126) + 162 * (k // 2)
            if not several:
                first = min(beetle[0])
                colour = ALLELES[first]
            else:
                dark = sum(allele.isupper() for pair in beetle for allele in pair)
                colour = mix("#f0dcb4", "#6b3f1f", 0.12 + dark / 6)
            _beetle(c, cx, cy, colour)
            for j, pair in enumerate(beetle):
                _alleles(c, cx + (80 + 50 * j if several else 94), cy, pair, (104, 84, 66)[j], several)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q114: hybrids of a red and a white flower ------------------------------

PETALS = {"red": "#d8384c", "white": "#fdfbfc", "pink": "#f3a3b4"}


def _bloom(c: Canvas, x: float, y: float, size: float, look: str) -> None:
    """A five-petalled flower; ``red and white`` has clear patches of both."""
    base = PETALS["white" if look == "red and white" else look]
    for k in range(5):
        a = 72 * k - 90
        petal = smooth([(8, -10), (34, -34), (72, -30), (84, 0), (72, 30), (34, 34), (8, 10)], True)
        c.solid(place(petal, x, y, a, size), base, depth=18 * size, shadow=2, width=2, edge="#9a5a68" if look != "red" else "#7d1c2a")
        if look == "red and white":
            for px, py, rx, ry in ((60, -10, 17, 12), (36, 13, 13, 9), (68, 16, 9, 7)):
                c.shape(place(blob(px, py, rx, ry, 0.16, 7 * k + int(px)), x, y, a, size), PETALS["red"], depth=5 * size)
    c.solid(ellipse(x, y, 17 * size, 17 * size), "#f2c230", depth=8 * size, width=1.8, edge="#a87a14")
    for k in range(6):
        a = math.radians(60 * k)
        c.shape(ellipse(x + 9 * size * math.cos(a), y + 9 * size * math.sin(a), 2.6 * size, 2.6 * size), "#a8691a", depth=0)


def make_flower_dominance(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    line = "#8b98a6"
    for (x, y), part in zip(corners, spec.parts):
        c.line([(x + 180, y + 104), (x + 420, y + 104)], 4, line)
        c.arrow([(x + 300, y + 104), (x + 300, y + 200)], 4, line, 18)
        c.solid(ellipse(x + 300, y + 104, 20, 20), "#ffffff", depth=0, width=2.4, edge=line)
        for a in (45, 135):
            c.line(place([(-10, 0), (10, 0)], x + 300, y + 104, a), 4, INK)
        _bloom(c, x + 180, y + 104, 0.92, "red")
        _bloom(c, x + 420, y + 104, 0.92, "white")
        _bloom(c, x + 300, y + 290, 1.0, HYBRIDS[part])
        c.text(x + 66, y + 104, "P", 26)
        c.text(x + 66, y + 290, "F1", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q115: antigens on red blood cells --------------------------------------

def make_blood_groups(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for (x, y), part in zip(corners, spec.parts):
        cx, cy, r = x + 300, y + 196, 112
        kinds = antigens(part)
        for k in range(14):
            a = 360 / 14 * k - 90
            foot, tip = place([(r - 6, 0), (r + 24, 0)], cx, cy, a)
            if kinds:
                c.line([foot, tip], 6, "#8a5a5f")
                kind = kinds[k % len(kinds)]
                if kind == "A":
                    c.solid(place([(r + 20, -15), (r + 50, 0), (r + 20, 15)], cx, cy, a), "#f0a63a", depth=7, width=2)
                else:
                    c.solid(place(ellipse(r + 34, 0, 14, 14), cx, cy, a), "#3f78c4", depth=9, width=2)
        c.solid(ellipse(cx, cy, r, r), "#d23c3c", depth=30, shadow=6, width=3)
        c.shape(ellipse(cx, cy, r * 0.56, r * 0.56), "#b52c30", depth=26, light=0.1, shade=0.35)
        c.shape(ellipse(cx + 5, cy + 7, r * 0.44, r * 0.44), "#dd6660", depth=24, light=0.3, shade=0.1)
    _letters(c, corners)
    return c.save(spec.asset_id)
