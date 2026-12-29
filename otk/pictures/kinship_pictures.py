"""Genes on fly chromosomes, fly parents, blood groups, birds of two islands and gene pools.

Drawn with the illustration kit from ``otk.sets._support.kinship_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .meadow_pictures import _bird
from .process_pictures import _letters, _panels

GREEN, GREEN_EDGE = "#8cc26e", "#2f6a2a"


# ---- Q84: where two genes sit -----------------------------------------------
def make_fly_gene_pairs(spec) -> Path:
    from otk.sets._support.kinship_diagrams import GENES
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7f9fc")
    rods = {1: (168, 218, "#a9c4e6", "X"), 2: (284, 330, "#c9d8b0", "2"), 3: (400, 330, "#f0cfa0", "3"), 4: (506, 62, "#dcc9e8", "4")}
    middle = {1: 0.93, 2: 0.5, 3: 0.45, 4: 0.18}
    for part, (px, py) in zip(spec.parts, corners):
        for number, (dx, long, tone, name) in rods.items():
            x, y0 = px + dx, py + 58
            tall = long * 0.92
            c.solid(rounded(x - 15, y0, x + 15, y0 + tall, 15), tone, depth=8, shadow=2, width=2.6, edge="#39424e")
            c.solid(ellipse(x, y0 + tall * middle[number], 11, 9), "#5a6875", depth=4, width=1.6)
            c.text(x, py + 32, name, 30)
        for (number, spot), tone in zip(GENES[part], ("#d0202a", "#1f5fd0")):
            dx, long, _, _ = rods[number]
            y = py + 58 + long * 0.92 * (0.04 + 0.92 * spot / (70 if number == 1 else 107))
            c.solid(rounded(px + dx - 25, y - 9, px + dx + 25, y + 9, 5), tone, depth=5, width=2.2)
    _letters(c, corners)
    return c.save(spec.asset_id)


def _fly(c: Canvas, x, y, body, eyes, size=1.0):
    tone, edge = ("#d9b070", "#6a4a1c") if body == "G" else ("#5a4a40", "#1f1814")
    eye = "#d0202a" if eyes == "R" else "#7a3f9a"

    def p(points):
        return place(points, x, y, 0, size)
    for s in (-1, 1):
        for a, b, d in (((20, -30), (62, -62), (74, -96)), ((24, -8), (72, -6), (92, 18)), ((20, 12), (62, 44), (74, 92))):
            c.line(p([(s * a[0], a[1]), (s * b[0], b[1]), (s * d[0], d[1])]), 5 * size, "#4a3524")
    c.solid(p(smooth([(0, 112), (-30, 74), (-32, 26), (0, 6), (32, 26), (30, 74)], True)), tone, depth=14 * size, shadow=2, width=2.6, edge=edge)
    for k in range(4):
        half = 29 - 5 * max(0, k - 1)
        c.line(p(smooth([(-half, 36 + 18 * k), (0, 42 + 18 * k), (half, 36 + 18 * k)])), 5 * size, mix(edge, tone, 0.25))
    c.solid(p(ellipse(0, -18, 33, 36)), tone, depth=13 * size, width=2.6, edge=edge)
    for s in (-1, 1):
        wing = [(s * 14, -26), *smooth([(s * 14, -26), (s * 58, 20), (s * 70, 92), (s * 44, 132), (s * 16, 92), (s * 9, 20)])[1:]]
        c.solid(p(wing), "#e6f0f6", depth=0, width=2.4, edge="#6a7a88")
        for q in ((s * 54, 60), (s * 46, 112), (s * 24, 84)):
            c.line(p([(s * 16, -14), q]), 1.8 * size, "#8a9aa8")
    c.solid(p(ellipse(0, -66, 27, 20)), tone, depth=9 * size, width=2.4, edge=edge)
    for s in (-1, 1):
        c.solid(p(ellipse(s * 24, -70, 15, 19)), eye, depth=7 * size, width=2.4, edge="#2a1018")
        c.line(p([(s * 6, -84), (s * 12, -102)]), 3 * size, edge)


# ---- Q85: two fly parents ---------------------------------------------------
def make_fly_parent_pairs(spec) -> Path:
    from otk.sets._support.kinship_diagrams import PARENTS
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbfaf4")
    for part, (px, py) in zip(spec.parts, corners):
        for x, (body, eyes) in zip((px + 164, px + 448), PARENTS[part]):
            _fly(c, x, py + 188, body, eyes, 1.12)
            c.text(x, py + 362, f"{body}{body}  {eyes}{eyes}", 32)
        c.text(px + 306, py + 196, "×", 46)
    for x, tone, words, gap, edge in ((150, "#d9b070", "G grey", 80, "#6a4a1c"), (370, "#5a4a40", "g ebony", 90, "#1f1814"), (640, "#d0202a", "R red eyes", 108, "#2a1018"), (906, "#7a3f9a", "r purple eyes", 130, "#2a1018")):
        c.solid(ellipse(x, 857, 14, 14), tone, depth=5, width=2, edge=edge)
        c.text(x + gap, 857, words, 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q88: blood groups ------------------------------------------------------
def make_blood_group_parents(spec) -> Path:
    from otk.sets._support.kinship_diagrams import BLOOD
    c = Canvas(1200, 885)
    corners = _panels(c, "#fdf7f6")

    def sign(x, y, kind, angle=0.0):
        if kind == "A":
            c.solid(place([(0, -15), (13, 9), (-13, 9)], x, y, angle), "#2f6fc0", depth=4, width=2)
        elif kind == "B":
            c.solid(ellipse(x, y, 12, 12), "#f0b82a", depth=4, width=2)
        else:
            c.solid(place([(-10, -10), (10, -10), (10, 10), (-10, 10)], x, y, angle), "#4fa05a", depth=4, width=2)
    for part, (px, py) in zip(spec.parts, corners):
        for x, group in zip((px + 158, px + 454), BLOOD[part]):
            y = py + 180
            c.solid(ellipse(x, y, 82, 82), "#d9473f", depth=20, shadow=4, width=3.4, edge="#7a1a18")
            c.solid(ellipse(x, y, 40, 40), "#b9302c", depth=0, width=0.1, edge="#b9302c")
            kinds = [k for k in ("A", "B") if k in group[:-1]]
            places = [30 * k for k in range(12)]
            for k, a in enumerate(places):
                if k % 3 == 2:
                    kind = "D" if group.endswith("+") else None
                else:
                    kind = kinds[(k // 3 + k) % len(kinds)] if kinds else None
                if kind:
                    r = math.radians(a - 90)
                    c.line([(x + 80 * math.cos(r), y + 80 * math.sin(r)), (x + 92 * math.cos(r), y + 92 * math.sin(r))], 5, "#7a1a18")
                    sign(x + 101 * math.cos(r), y + 101 * math.sin(r), kind, a)
            c.text(x, py + 336, group[:-1] + "  Rh" + ("⁺" if group.endswith("+") else "⁻"), 35)
        c.text(px + 306, py + 180, "×", 40)
    for x, kind, words in ((330, "A", "antigen A"), (560, "B", "antigen B"), (790, "D", "Rh antigen")):
        sign(x, 857, kind)
        c.text(x + 104, 857, words, 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


def _island(c: Canvas, x, y, half, tone="#a9cf7a"):
    c.solid(ellipse(x, y + 10, half + 16, 27), "#f3e2b0", depth=4, width=2, edge="#c9a85a")
    c.solid([(x - half, y + 8), *smooth([(x - half, y + 8), (x - half * 0.5, y - 14), (x, y - 20), (x + half * 0.5, y - 14), (x + half, y + 8)])[1:]], tone, depth=6, width=2.4, edge=GREEN_EDGE)


# ---- Q89: birds of two islands ----------------------------------------------
def make_island_birds(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#e3f1f8")
    gold, grey, blend = "#d99a3a", "#7f93a8", "#ac9771"
    for part, (px, py) in zip(spec.parts, corners):
        other = "#c9783a" if part == "colours" else grey
        for x, tone, face in ((px + 172, gold, 1), (px + 452, other, -1)):
            _island(c, x, py + 146, 94)
            _bird(c, x, py + 82, 0.72, tone, face)
        for x in (px + 298, px + 326):
            c.line(smooth([(x - 11, py + 158), (x - 4, py + 152), (x + 4, py + 158), (x + 11, py + 152)]), 3, "#6fa5c4")
        for x in (px + 196, px + 428):
            c.arrow([(x, py + 184), (px + 312 + (-34 if x < px + 312 else 34), py + 226)], 7, INK, 20)
        mid, low = px + 312, py + 300
        if part == "no_young":                             # eggs that never hatch
            for dx in (-44, 0, 44):
                c.solid(ellipse(mid + dx, low, 20, 27), "#e6e2da", depth=8, shadow=2, width=2.4, edge="#7a7468")
                c.line([(mid + dx - 7, low - 21), (mid + dx + 3, low - 8), (mid + dx - 5, low + 3), (mid + dx + 4, low + 15)], 2.6, "#5a5448")
            for s in (-1, 1):
                c.line([(mid - 82, low - 42 * s), (mid + 82, low + 42 * s)], 9, "#d0202a")
        elif part == "sterile":                            # a hybrid with an empty nest
            _bird(c, mid - 96, low - 6, 0.7, blend)
            c.arrow([(mid + 6, low), (mid + 66, low)], 7, INK, 20)
            c.solid([(mid + 88, low - 10), *smooth([(mid + 88, low - 10), (mid + 108, low + 32), (mid + 160, low + 44), (mid + 212, low + 32), (mid + 232, low - 10)])[1:]], "#a5783a", depth=10, shadow=2, width=2.6, edge="#4a2f14")
            c.text(mid + 160, low - 40, "0", 44, "#d0202a")
        elif part == "fertile":                            # young, then their young
            _bird(c, mid - 120, low - 6, 0.6, blend)
            _bird(c, mid + 0, low - 6, 0.6, mix(blend, gold, 0.4), -1)
            c.arrow([(mid + 78, low - 6), (mid + 122, low - 6)], 7, INK, 20)
            for k, tone in enumerate((gold, blend, grey)):
                _bird(c, mid + 184 + (18 if k % 2 else -6), low - 52 + 46 * k, 0.33, tone)
        else:                                              # slightly different, yet nesting together
            for dx, tone, face in ((-104, gold, 1), (104, "#c9783a", -1)):
                _bird(c, mid + dx, low - 12, 0.56, tone, face)
            for dx in (-22, 0, 22):
                c.solid(ellipse(mid + dx, low + 8, 13, 17), "#f7f1df", depth=5, width=2, edge="#8a7a5a")
            c.solid([(mid - 56, low + 10), *smooth([(mid - 56, low + 10), (mid - 38, low + 40), (mid, low + 48), (mid + 38, low + 40), (mid + 56, low + 10)])[1:]], "#a5783a", depth=8, shadow=2, width=2.6, edge="#4a2f14")
    _letters(c, corners)
    return c.save(spec.asset_id)


def _beetle(c: Canvas, x, y, tone, size=1.0, angle=0.0):
    def p(points):
        return place(points, x, y, angle, size)
    for s in (-1, 1):
        for v in (-14, 4, 22):
            c.line(p([(s * 18, v), (s * 36, v - 6), (s * 44, v + 8)]), 4 * size, "#2a2320")
    c.solid(p(ellipse(0, -32, 14, 12)), "#2f2826", depth=4, width=1.8)
    c.solid(p(ellipse(0, 4, 27, 33)), tone, depth=11 * size, shadow=2, width=2.4, edge="#2a2320")
    c.line(p([(0, -27), (0, 36)]), 2.6 * size, "#2a2320")


# ---- Q90: what changes a gene pool ------------------------------------------
def make_gene_pool_changes(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#e6f2d6")
    red, green = "#d0483a", "#4fa05a"
    for part, (px, py) in zip(spec.parts, corners):
        if part == "leaving":                              # reds fly over the river
            c.solid(smooth([(px + 330, py + 8), (px + 350, py + 100), (px + 324, py + 210), (px + 352, py + 310), (px + 336, py + 383)]) + smooth([(px + 396, py + 383), (px + 412, py + 310), (px + 384, py + 210), (px + 410, py + 100), (px + 390, py + 8)]), "#8fc8e6", depth=0, width=2.4, edge="#3f7fa5")
            for k, (x, y) in enumerate(((128, 128), (212, 82), (274, 156), (118, 236), (206, 214), (150, 324), (258, 306))):
                _beetle(c, px + x, py + y, green if k % 3 else red, 0.72, 20 * (k % 3) - 20)
            for y in (118, 262):
                _beetle(c, px + 494, py + y, red, 0.72, 90)
                c.arrow([(px + 306, py + y + 2), (px + 448, py + y + 2)], 8, INK, 24)
        elif part == "chance":                             # a falling rock spares by luck
            for x, y, tone in ((116, 142, green), (120, 296, red), (500, 118, green), (514, 306, green), (444, 210, green)):
                _beetle(c, px + x, py + y, tone, 0.78, (x * 7) % 50 - 25)
            for x, y, tone, a in ((214, 262, red, 150), (398, 316, red, 200), (232, 116, green, 170), (396, 104, red, 160)):
                _beetle(c, px + x, py + y, mix(tone, "#c3c3bb", 0.55), 0.78, a)
            c.solid(blob(px + 304, py + 206, 104, 90, 0.13, 5, 9), "#a5a59c", depth=30, shadow=8, width=3.6, edge="#4f4f48")
            for a, b in (((250, 170), (302, 200)), ((302, 200), (290, 254)), ((302, 200), (356, 178))):
                c.line([(px + a[0], py + a[1]), (px + b[0], py + b[1])], 3, "#6a6a62")
        elif part == "choosing":                           # she takes the red one
            _beetle(c, px + 312, py + 88, "#d9b04a", 1.0, 180)
            for k in range(4):
                x = px + 128 + 122 * k
                _beetle(c, x, py + 290, red if k == 1 else green, 0.95)
            c.arrow([(px + 292, py + 144), (px + 262, py + 214)], 9, "#c0202a", 26)
            heart = [(0, 13), *smooth([(0, 13), (-19, -5), (-10, -17), (0, -7)])[1:], *smooth([(0, -7), (10, -17), (19, -5), (0, 13)])[1:-1]]
            c.solid(place(heart, px + 222, py + 168, 0, 1.3), "#e0405a", depth=6, width=2.2, edge="#7a1428")
        else:                                              # one patch of skin; the eggs stay the same
            _beetle(c, px + 214, py + 208, green, 3.2)
            c.solid(blob(px + 256, py + 176, 23, 19, 0.13, 4, 8), "#f0b82a", depth=6, width=2.4, edge="#7a5414")
            c.arrow([(px + 352, py + 212), (px + 422, py + 212)], 8, INK, 24)
            for k in range(4):
                c.solid(ellipse(px + 470 + 54 * (k % 2), py + 182 + 66 * (k // 2), 21, 27), green, depth=8, shadow=1, width=2.4, edge=GREEN_EDGE)
    _letters(c, corners)
    return c.save(spec.asset_id)
