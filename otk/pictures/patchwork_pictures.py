"""Four pedigrees, ears set by five genes, patchy skin and three genes on one chromosome.

Drawn with the illustration kit from ``otk.sets._support.patchwork_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.patchwork_diagrams import CHILDREN, FAMILIES, GAMETES, RABBITS

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q11: who has the disease in four families ---------------------------------------------------
def make_who_has_it_in_four_families(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fafafc")
    spots = {1: (236, 74), 2: (400, 74), 3: (136, 200), 4: (244, 200), 5: (392, 200), 6: (500, 200), 7: (116, 326), 8: (190, 326), 9: (264, 326), 10: (410, 326), 11: (484, 326)}
    women = {1, 4, 6, 8, 10}

    def person(x, y, woman, sick, r=25):
        tone = "#c8323a" if sick else "#ffffff"
        edge = "#5a0f14" if sick else "#2c3844"
        if woman:
            c.solid(ellipse(x, y, r, r), tone, depth=7, shadow=2, width=3.4, edge=edge)
        else:
            c.solid(rounded(x - r + 1, y - r + 1, x + r - 1, y + r - 1, 4), tone, depth=7, shadow=2, width=3.4, edge=edge)
    for part, (px, py) in zip(spec.parts, corners):
        at = {k: (px + a, py + b) for k, (a, b) in spots.items()}
        for left, right, kids in ((1, 2, (4, 5)), (3, 4, (7, 8, 9)), (5, 6, (10, 11))):
            y = at[left][1]
            mid = (at[left][0] + at[right][0]) / 2
            bar = y + 63
            c.line([at[left], at[right]], 4, INK)
            c.line([(mid, y), (mid, bar)], 4, INK)
            c.line([(at[kids[0]][0], bar), (at[kids[-1]][0], bar)], 4, INK)
            for k in kids:
                c.line([(at[k][0], bar), at[k]], 4, INK)
        for k, (x, y) in at.items():
            person(x, y, k in women, k in FAMILIES[part])
        c.text(at[1][0], at[1][1], "0", 28)
    for x, woman, sick, name, at in ((80, True, False, "woman", 163), (260, False, False, "man", 327), (412, False, True, "has the disease", 556)):
        person(x, 856, woman, sick, 17)
        c.text(at, 857, name, 25)
    person(712, 856, True, False, 17)
    c.text(712, 857, "0", 22)
    c.text(934, 857, "woman without the allele", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q12: ears that grow with every dominant allele --------------------------------------------------
def make_five_genes_for_ears(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f6faf4")
    genes = ("#c8503a", "#3f7fd0", "#3f9a4a", "#9a5ac0", "#d99a2a")
    for part, (px, py) in zip(spec.parts, corners):
        doses = RABBITS[part]
        long = 6.4 * (15 + 1.5 * sum(doses))
        x, y = px + 202, py + 296
        fur, edge = "#c8a888", "#5a3f2a"
        for s in (-1, 1):
            c.solid(place(smooth([(-13, 14), (-24, -long * 0.5), (-17, -long * 0.88), (0, -long), (17, -long * 0.88), (24, -long * 0.5), (13, 14)], True), x + 35 * s, y - 42, 7 * s), fur, depth=12, shadow=3, width=3.2, edge=edge)
            c.solid(place(smooth([(-5, 0), (-12, -long * 0.5), (-8, -long * 0.8), (0, -long * 0.9), (8, -long * 0.8), (12, -long * 0.5), (5, 0)], True), x + 35 * s, y - 42, 7 * s), "#f0c0b8", depth=5, width=0.8, edge="#d09a90")
        c.solid(smooth([(x, y - 66), (x + 56, y - 42), (x + 74, y + 8), (x + 52, y + 54), (x, y + 70), (x - 52, y + 54), (x - 74, y + 8), (x - 56, y - 42)], True), fur, depth=22, shadow=4, width=3.4, edge=edge)
        for s in (-1, 1):
            c.solid(ellipse(x + 20 * s, y + 30, 23, 18), "#f4e8da", depth=6, width=0.6, edge="#f4e8da")
            c.solid(ellipse(x + 38 * s, y - 10, 11, 13), "#2a1a14", depth=4, width=2, edge="#140a08")
            c.solid(ellipse(x + 35 * s, y - 15, 4, 4), "#ffffff", depth=0, width=0.4, edge="#ffffff")
            for d in (-6, 4, 14):
                c.line([(x + 26 * s, y + 28 + d * 0.5), (x + 84 * s, y + 22 + d)], 1.8, "#6a5a4a")
        c.solid([(x - 10, y + 13), (x + 10, y + 13), (x, y + 25)], "#c8707a", depth=3, width=2, edge="#6a2f36")
        for k, dose in enumerate(doses):
            gy = py + 62 + 71 * k
            for j in range(2):
                gx = px + 400 + 70 * j
                c.line([(gx, gy - 29), (gx, gy + 29)], 17, "#5a6672")
                c.line([(gx, gy - 29), (gx, gy + 29)], 12, "#d8e0e8")
                on = j < dose
                c.solid(ellipse(gx, gy, 20, 20), genes[k] if on else "#ffffff", depth=6 if on else 2, shadow=1, width=3.6, edge=_dark(genes[k]) if on else genes[k])
                c.text(gx, gy, "ABCDE"[k] if on else "abcde"[k], 23, "#ffffff" if on else _dark(genes[k]))
    c.solid(ellipse(270, 857, 17, 17), genes[0], depth=5, width=3, edge=_dark(genes[0]))
    c.text(270, 857, "A", 21, "#ffffff")
    c.text(418, 857, "dominant allele", 25)
    c.solid(ellipse(630, 857, 17, 17), "#ffffff", depth=2, width=3.4, edge=genes[0])
    c.text(630, 857, "a", 21, _dark(genes[0]))
    c.text(778, 857, "recessive allele", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q13: children of a mother with patchy skin ----------------------------------------------------------
def make_patchy_skin_children(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbf9f7")
    violet = "#8a7ac8"

    def rod(x, y, long, marked, tone=violet):
        c.solid(rounded(x - 19, y - long, x + 19, y - 12, 18), tone, depth=10, shadow=3, width=3, edge=_dark(tone))
        c.solid(rounded(x - 19, y - 8, x + 19, y + long * 1.15, 18), tone, depth=10, shadow=3, width=3, edge=_dark(tone))
        c.solid(ellipse(x, y - 10, 12, 8), tone, depth=3, width=2.4, edge=_dark(tone))
        if tone == violet:
            c.solid(rounded(x - 18, y + 46, x + 18, y + 72, 3), "#c8242e" if marked else "#f6f2fa", depth=3, width=2.2, edge="#3a1014" if marked else _dark(tone))
    for part, (px, py) in zip(spec.parts, corners):
        sexes, bad = CHILDREN[part]
        rod(px + 122, py + 196, 118, bad > 0)
        if sexes == "XX":
            rod(px + 200, py + 196, 118, False)
        else:
            rod(px + 200, py + 196, 45, False, "#5ab0a0")
        x0, y0 = px + 288, py + 52
        c.solid(rounded(x0 - 22, y0 - 20, x0 + 268, y0 + 306, 20), "#ffffff", depth=5, shadow=3, width=2.6, edge="#9a8a7a")
        for row in range(6):
            for col in range(6 if row % 2 else 7):
                x = x0 + 12 + 37 * col + (18.5 if row % 2 else 0)
                y = y0 + 31 + 45 * row
                if part == "marked":
                    dark = math.sin(col * 1.05 + row * 0.5) + math.cos(row * 1.3 - col * 0.35) > 0.25
                else:
                    dark = bad > 0
                tone = "#b8484a" if dark else "#f6d6bc"
                c.solid([(x + 25 * math.sin(math.radians(60 * j)), y + 27 * math.cos(math.radians(60 * j))) for j in range(6)], tone, depth=4, width=2.2, edge="#8a4a34")
                c.solid(ellipse(x, y, 7, 7), mix(tone, "#4a1a24", 0.5), depth=2, width=1.2, edge="#4a1a24")
    c.solid(rounded(50, 844, 80, 870, 3), "#c8242e", depth=3, width=2.2, edge="#3a1014")
    c.text(186, 857, "disease allele", 25)
    for x, tone, name, at in ((330, "#f6d6bc", "healthy skin cell", 478), (640, "#b8484a", "sick skin cell", 764), (900, None, "chromosome Y", 1022)):
        if tone:
            c.solid([(x + 17 * math.sin(math.radians(60 * j)), 857 + 18 * math.cos(math.radians(60 * j))) for j in range(6)], tone, depth=3, width=2.2, edge="#8a4a34")
        else:
            c.solid(rounded(x - 9, 837, x + 9, 877, 9), "#5ab0a0", depth=4, width=2.4, edge=_dark("#5ab0a0"))
        c.text(at, 857, name, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q14: spots from three genes on one chromosome ----------------------------------------------------------
def make_spots_from_three_genes(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f5f8f3")
    spots = {"A": "#d9343a", "B": "#f0c02a", "C": "#2f6fd0"}
    big, small = "#a898d8", "#d8d4c8"
    for part, (px, py) in zip(spec.parts, corners):
        genes = GAMETES[part]
        x = px + 122
        c.solid(rounded(x - 26, py + 34, x + 26, py + 84, 22), big if genes[0].isupper() else small, depth=10, shadow=3, width=3, edge="#3a3258")
        edges = (92, 176, 252, 368)
        c.solid(rounded(x - 26, py + 88, x + 26, py + 368, 22), small, depth=10, shadow=3, width=3, edge="#3a3258")
        for k, g in enumerate(genes):
            tone = big if g.isupper() else small
            top, low = py + edges[k], py + edges[k + 1] + (0 if k == 2 else 5)
            c.solid([(x - 24, top), (x + 24, top), (x + 24, low - (16 if k == 2 else 0)), (x + (14 if k == 2 else 24), low - 3), (x - (14 if k == 2 else 24), low - 3), (x - 24, low - (16 if k == 2 else 0))], tone, depth=0, width=0.6, edge=tone)
        c.line([(x - 26, py + 110), (x - 26, py + 346)], 3, "#3a3258")
        c.line([(x + 26, py + 110), (x + 26, py + 346)], 3, "#3a3258")
        c.solid(ellipse(x, py + 86, 14, 9), "#8a80b0", depth=3, width=2.4, edge="#3a3258")
        for k, y in enumerate((152, 200, 304)):
            g = genes[k]
            tone = spots[g.upper()]
            c.solid(rounded(x - 25, py + y - 10, x + 25, py + y + 10, 2), tone if g.isupper() else "#ffffff", depth=3, width=2.4, edge=_dark(tone))
            c.text(x + 48, py + y, g, 31)
        cx, cy = px + 390, py + 206
        for j in range(5):
            a = 72 * j - 90
            c.solid(place(smooth([(16, 0), (52, -47), (112, -60), (157, -25), (157, 25), (112, 60), (52, 47)], True), cx, cy, a), "#fdf8fa", depth=17, shadow=3, width=3, edge="#9a7a90")
        shown = [spots[g] for g in genes if g.isupper()]
        for j in range(5):
            for n, (r, t) in enumerate(((66, -14), (72, 17), (100, 0), (112, -23), (118, 21), (138, -3))):
                a = math.radians(72 * j - 90 + t)
                c.solid(ellipse(cx + r * math.cos(a), cy + r * math.sin(a), 9.4, 9.4), shown[(n + j) % len(shown)], depth=3, width=1.8, edge=_dark(shown[(n + j) % len(shown)]))
        c.solid(ellipse(cx, cy, 25, 25), "#e8c84a", depth=8, shadow=2, width=2.8, edge="#7a5a10")
        for j in range(8):
            c.solid(ellipse(cx + 15 * math.cos(math.tau * j / 8), cy + 15 * math.sin(math.tau * j / 8), 3.4, 3.4), "#a87a1a", depth=1, width=1, edge="#5a3f08")
    for x, tone, name, at in ((110, big, "from the chromosome with A B C", 372), (676, small, "from the chromosome with a b c", 938)):
        c.solid(rounded(x - 30, 843, x + 14, 871, 6), tone, depth=4, width=2.4, edge="#3a3258")
        c.text(at, 857, name, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
