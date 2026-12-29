"""Spore bearers, ovules and spores, sporophylls, first openings of embryos and blood pigments.

Drawn with the illustration kit from ``otk.sets._support.kindred_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

LEAF, STEM = "#6fae4a", "#3f6e2a"
SPORE, SPORE_EDGE = "#f2c94a", "#8a6410"


def _stem(c: Canvas, points, wide: float, colour: str = LEAF) -> None:
    c.line(points, wide + 5, STEM)
    c.tube(points, wide, colour, depth=wide * 0.4)


# ---- Q86: what bears the sporangia ------------------------------------------
def make_sporangia_bearers(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f3f8ee")
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 200
        zx, zy = px + 446, py + 200                        # close-up on the right
        if part == "psilotum":                             # forked stems, fused sporangia at the side
            _stem(c, smooth([(cx, py + 370), (cx, py + 250)]), 13)
            for s in (-1, 1):
                _stem(c, smooth([(cx, py + 256), (cx + s * 40, py + 190), (cx + s * 56, py + 130)]), 11)
                for t in (-1, 1):
                    _stem(c, smooth([(cx + s * 56, py + 134), (cx + s * 56 + t * 24, py + 90), (cx + s * 56 + t * 32, py + 26)]), 8)
                    for k in range(3):
                        x, y = cx + s * 56 + t * (22 + 4 * k), py + 100 - 27 * k
                        c.solid(ellipse(x + t * 11, y, 10, 9), SPORE, depth=5, width=1.8, edge=SPORE_EDGE)
            focus = (cx + 86, py + 74)
        elif part == "equisetum":                          # ribbed stem, whorls and one cone
            _stem(c, [(cx, py + 366), (cx, py + 130)], 23)
            for k in range(3):
                y = py + 336 - 74 * k
                c.solid(rounded(cx - 17, y - 9, cx + 17, y + 9, 5), "#3f6e2a", depth=5, width=2)
                for s in (-1, 1):
                    for t in (22, 44):
                        c.line(smooth([(cx + s * 14, y), (cx + s * 56, y - t * 0.5), (cx + s * 94, y - t * 1.5)]), 5, STEM)
            c.solid(smooth([(cx - 32, py + 126), (cx - 34, py + 70), (cx, py + 22), (cx + 34, py + 70), (cx + 32, py + 126), (cx, py + 136)], True), "#d9b45a", depth=16, shadow=3, width=2.8, edge="#7a5a14")
            for row in range(5):
                for k in range(-2, 3):
                    x, y = cx + 12 * k, py + 54 + 17 * row
                    if abs(k) * 12 < 10 + 6 * row:
                        c.solid([(x + 7 * math.cos(math.pi * j / 3), y + 7 * math.sin(math.pi * j / 3)) for j in range(6)], "#b98a2a", depth=3, width=1.4)
            focus = (cx + 26, py + 88)
        else:                                              # creeping leafy stems with cones
            _stem(c, smooth([(px + 60, py + 340), (cx, py + 332), (px + 310, py + 344)]), 11)
            for x, top in ((cx - 66, 150), (cx + 50, 128)):
                _stem(c, smooth([(x, py + 336), (x + 6, py + 270), (x, py + top)]), 9)
                for k in range(8):
                    y = py + 326 - 20 * k
                    if y > py + top + 26:
                        for s in (-1, 1):
                            size = 23 if part == "lycopodium" else (22 if k % 2 else 13)
                            c.solid(place(smooth([(0, 0), (size * 0.5, -5), (size * 1.2, 0), (size * 0.5, 5)], True), x + 3, y, (-34 if s > 0 else 214)), LEAF, depth=4, width=1.6, edge=STEM)
                c.solid(smooth([(x - 14, py + top + 26), (x - 15, py + top - 30), (x, py + top - 72), (x + 15, py + top - 30), (x + 14, py + top + 26)], True), "#a9c86a", depth=9, shadow=2, width=2.4, edge=STEM)
                for k in range(5):
                    c.line([(x - 13, py + top + 14 - 17 * k), (x, py + top + 5 - 17 * k), (x + 13, py + top + 14 - 17 * k)], 2, STEM)
            focus = (cx + 62, py + 108)
        # leaders and the close-up
        for s in (-1, 1):
            c.line([focus, (zx - 70, zy + s * 86)], 2.6, "#9aa7b3")
        c.solid(ellipse(zx, zy, 112, 112), "#ffffff", depth=0, shadow=5, width=3.4, edge="#7d8b99")
        if part == "psilotum":                             # three sporangia joined in one
            _stem(c, smooth([(zx - 62, zy + 88), (zx - 52, zy), (zx - 64, zy - 86)]), 21)
            for dx, dy in ((14, -30), (14, 32), (50, 2)):
                c.solid(ellipse(zx + dx, zy + dy, 39, 36), SPORE, depth=18, width=2.8, edge=SPORE_EDGE)
            c.solid(smooth([(zx - 46, zy + 22), (zx - 26, zy + 60), (zx + 2, zy + 76), (zx - 22, zy + 40)], True), LEAF, depth=5, width=2.2, edge=STEM)
        elif part == "equisetum":                          # shield on a stalk, sporangia hang under it
            c.solid([(zx - 92, zy - 11), (zx + 36, zy - 11), (zx + 36, zy + 11), (zx - 92, zy + 11)], "#d9b45a", depth=6, width=2.6, edge="#7a5a14")
            for dy in (-58, -30, 30, 58):
                c.solid(rounded(zx - 44, zy + dy - 12, zx + 40, zy + dy + 12, 12), SPORE, depth=9, width=2.4, edge=SPORE_EDGE)
            c.solid(smooth([(zx + 34, zy - 78), (zx + 62, zy - 60), (zx + 68, zy), (zx + 62, zy + 60), (zx + 34, zy + 78)], True), "#b98a2a", depth=9, width=2.8, edge="#6a4a10")
        else:
            c.solid(rounded(zx - 9, zy - 92, zx + 9, zy + 92, 6), "#a9c86a", depth=6, width=2.6, edge=STEM)
            for dy in (-44, 40):
                for s in (-1, 1):
                    c.solid(smooth([(zx + s * 6, zy + dy + 26), (zx + s * 52, zy + dy + 34), (zx + s * 82, zy + dy - 16), (zx + s * 60, zy + dy + 18), (zx + s * 8, zy + dy + 12)], True), LEAF, depth=5, width=2.2, edge=STEM)
                    big = part == "selaginella" and s < 0
                    c.solid(ellipse(zx + s * 38, zy + dy, 28, 25), "#fdf3d0", depth=6, width=2.4, edge=SPORE_EDGE)
                    if big:
                        for dx, ddy in ((-11, -8), (11, -8), (-10, 10), (11, 9)):
                            c.solid(ellipse(zx + s * 38 + dx, zy + dy + ddy, 9.6, 9.2), "#e08a4a", depth=4, width=1.6)
                    else:
                        for k in range(15):
                            a, q = 2.399 * k, 20 * math.sqrt((k + 0.5) / 15)
                            c.solid(ellipse(zx + s * 38 + q * math.cos(a), zy + dy + 0.9 * q * math.sin(a), 3.5, 3.5), SPORE, depth=1.4, width=1, edge=SPORE_EDGE)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q87: spores and ovules -------------------------------------------------
def make_ovules_and_spores(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6f7f0")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 200
        if part == "fern":                                 # one kind of spore from a sporangium
            _stem(c, smooth([(cx - 150, py + 376), (cx - 130, py + 300), (cx - 76, py + 236)]), 13)
            c.solid(ellipse(cx - 10, cy - 14, 104, 96), "#f3dfae", depth=24, shadow=4, width=3.2, edge=SPORE_EDGE)
            for k in range(15):
                a = math.radians(-190 + 15 * k)
                c.solid(place(rounded(-10, -11, 12, 11, 4), cx - 10 + 104 * math.cos(a), cy - 14 + 96 * math.sin(a), math.degrees(a)), "#b5682a", depth=5, width=2)
            for k in range(26):
                a, q = 2.399 * k, 74 * math.sqrt((k + 0.5) / 26)
                c.solid(ellipse(cx - 12 + q * math.cos(a), cy - 12 + 0.9 * q * math.sin(a), 9, 9), SPORE, depth=4, width=1.5, edge=SPORE_EDGE)
            for x, y in ((150, -70), (186, -20), (146, 30), (206, 50), (166, 96), (218, -80)):
                c.solid(ellipse(cx + x, cy + y, 9, 9), SPORE, depth=4, width=1.5, edge=SPORE_EDGE)
        elif part == "spike_moss":                         # two sizes, both shed
            for s, colour in ((-1, "#e08a4a"), (1, SPORE)):
                x = cx + s * 124
                c.solid(ellipse(x, cy - 40, 88, 80), "#f7ecca", depth=16, shadow=4, width=3, edge=SPORE_EDGE)
                if s < 0:
                    for dx, dy in ((-34, -28), (34, -28), (-32, 30), (34, 28)):
                        c.solid(ellipse(x + dx, cy - 40 + dy, 30, 28), colour, depth=13, width=2.4)
                    for dx, dy in ((-50, 104), (30, 122)):
                        c.solid(ellipse(x + dx, cy + dy, 30, 28), colour, depth=13, shadow=2, width=2.4)
                else:
                    for k in range(40):
                        a, q = 2.399 * k, 70 * math.sqrt((k + 0.5) / 40)
                        c.solid(ellipse(x + q * math.cos(a), cy - 40 + 0.9 * q * math.sin(a), 6.4, 6.4), colour, depth=3, width=1.3, edge=SPORE_EDGE)
                    for k in range(12):
                        c.solid(ellipse(x - 70 + 13 * k, cy + 88 + 52 * ((k * k * 0.371) % 1), 6.4, 6.4), colour, depth=3, width=1.3, edge=SPORE_EDGE)
        else:
            naked = part == "pine"
            if naked:                                      # ovule open to the air on a scale
                c.solid(smooth([(cx - 230, cy + 84), (cx - 100, cy + 60), (cx + 80, cy + 64), (cx + 210, cy + 10), (cx + 238, cy + 40), (cx + 130, cy + 126), (cx - 60, cy + 142), (cx - 226, cy + 130)], True), "#b98a5a", depth=22, shadow=4, width=3.2, edge="#5a3a1c")
                ox, oy, turn = cx - 20, cy - 10, 180
            else:                                          # ovule closed inside an ovary
                c.solid(smooth([(cx - 26, py + 20), (cx - 30, py + 90), (cx - 126, py + 160), (cx - 150, py + 270), (cx - 80, py + 362), (cx, py + 378), (cx + 80, py + 362), (cx + 150, py + 270), (cx + 126, py + 160), (cx + 30, py + 90), (cx + 26, py + 20)], True), "#a9cf7a", depth=30, shadow=5, width=3.4, edge=STEM)
                c.solid(ellipse(cx, py + 250, 108, 98), "#f4f9e6", depth=10, width=2.6, edge=STEM)
                c.solid(smooth([(cx - 46, py + 28), (cx - 34, py + 10), (cx + 34, py + 10), (cx + 46, py + 28), (cx, py + 38)], True), "#d3e6a8", depth=8, width=2.8, edge=STEM)
                ox, oy, turn = cx, py + 256, 90
                _stem(c, [(cx, py + 352), (cx, py + 318)], 15, "#d3e6a8")
            size = 1.0 if naked else 0.78
            c.solid(place(smooth([(-96, -10), (-60, -62), (30, -72), (84, -44), (96, 0), (84, 44), (30, 72), (-60, 62), (-96, 10), (-70, 0)], True), ox, oy, turn + (0 if naked else 180), size), "#e3c78a", depth=18, shadow=3, width=3, edge="#7a5a24")
            c.solid(place(ellipse(10, 0, 62, 48), ox, oy, turn + (0 if naked else 180), size), "#f7ecca", depth=12, width=2.4, edge="#7a5a24")
            c.solid(place(ellipse(16, 0, 40, 31), ox, oy, turn + (0 if naked else 180), size), "#dcc3ec", depth=9, width=2.4, edge="#6a4a90")
            c.solid(place(ellipse(-8, 0, 10, 10), ox, oy, turn + (0 if naked else 180), size), "#7a4fa0", depth=4, width=1.6)
            if naked:
                for x, y in ((148, -88), (186, -40), (126, -30)):
                    for s in (-1, 1):
                        c.solid(ellipse(cx + x + s * 20, cy + y - 6, 14, 13), "#fdf3d0", depth=5, width=2, edge=SPORE_EDGE)
                    c.solid(ellipse(cx + x, cy + y, 17, 14), SPORE, depth=6, width=2, edge=SPORE_EDGE)
            else:
                for dx in (-22, 4, 26):
                    c.solid(ellipse(cx + dx, py + 6 + 6, 12, 11), SPORE, depth=5, width=1.8, edge=SPORE_EDGE)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q88: sporophylls -------------------------------------------------------
def make_sporophyll_parts(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6f7f0")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 200
        if part == "ovule_scale":                          # woody scale with two ovules
            c.solid(smooth([(cx - 26, cy + 170), (cx - 60, cy + 90), (cx - 150, cy - 20), (cx - 150, cy - 90), (cx - 60, cy - 142), (cx, cy - 154), (cx + 60, cy - 142), (cx + 150, cy - 90), (cx + 150, cy - 20), (cx + 60, cy + 90), (cx + 26, cy + 170)], True), "#b98a5a", depth=40, shadow=6, width=3.4, edge="#5a3a1c")
            for s in (-1, 1):
                c.solid(smooth([(cx + s * 12, cy + 60), (cx + s * 20, cy - 40), (cx + s * 60, cy - 108), (cx + s * 104, cy - 70), (cx + s * 90, cy + 10), (cx + s * 46, cy + 70)], True), "#dcbc8a", depth=8, width=2, edge="#8a6434")
                c.solid(ellipse(cx + s * 46, cy + 46, 27, 36), "#f0dca0", depth=14, shadow=3, width=2.8, edge="#7a5a24")
                c.solid(ellipse(cx + s * 43, cy + 80, 7, 6), "#7a5a24", depth=2, width=1.6)
        elif part == "pollen_scale":                       # small scale with two sacs underneath
            c.solid(smooth([(cx - 206, cy - 20), (cx - 60, cy - 46), (cx + 110, cy - 52), (cx + 160, cy - 130), (cx + 200, cy - 110), (cx + 196, cy - 10), (cx + 110, cy + 2), (cx - 60, cy + 8), (cx - 206, cy + 8)], True), "#c98a4a", depth=14, shadow=4, width=3, edge="#5a3a1c")
            c.solid(smooth([(cx - 120, cy + 6), (cx + 110, cy + 2), (cx + 146, cy + 56), (cx + 90, cy + 116), (cx - 70, cy + 116), (cx - 136, cy + 64)], True), "#f3dfae", depth=20, shadow=3, width=3, edge=SPORE_EDGE)
            for k in range(18):
                x, y = cx - 96 + 38 * (k % 6) + (15 if (k // 6) % 2 else 0), cy + 30 + 30 * (k // 6)
                for s in (-1, 1):
                    c.solid(ellipse(x + s * 9, y - 3, 6, 6), "#fdf3d0", depth=2, width=1.2, edge=SPORE_EDGE)
                c.solid(ellipse(x, y, 7.6, 6.6), SPORE, depth=3, width=1.4, edge=SPORE_EDGE)
        elif part == "stamen":
            stalk = smooth([(cx + 8, py + 366), (cx - 6, py + 290), (cx, py + 206)])
            c.line(stalk, 22, "#8a9a5a")
            c.tube(stalk, 17, "#e4ecc4", depth=6)
            for s in (-1, 1):
                c.solid(smooth([(cx + s * 6, cy - 142), (cx + s * 62, cy - 150), (cx + s * 88, cy - 90), (cx + s * 82, cy + 10), (cx + s * 48, cy + 44), (cx + s * 6, cy + 20)], True), SPORE, depth=26, shadow=4, width=3, edge=SPORE_EDGE)
                c.line(smooth([(cx + s * 52, cy - 134), (cx + s * 58, cy - 60), (cx + s * 48, cy + 26)]), 5, "#a5741a")
                for k in range(6):
                    c.solid(ellipse(cx + s * (100 + 18 * (k % 3)), cy - 110 + 34 * k, 8, 8), "#f7dc7a", depth=3, width=1.5, edge=SPORE_EDGE)
        else:                                              # carpel cut to show its ovules
            c.solid(smooth([(cx - 20, py + 40), (cx - 24, py + 110), (cx - 80, py + 180), (cx - 96, py + 280), (cx - 50, py + 362), (cx, py + 376), (cx + 50, py + 362), (cx + 96, py + 280), (cx + 80, py + 180), (cx + 24, py + 110), (cx + 20, py + 40)], True), "#a9cf7a", depth=28, shadow=5, width=3.4, edge=STEM)
            c.solid(smooth([(cx, py + 164), (cx - 54, py + 210), (cx - 62, py + 280), (cx - 30, py + 338), (cx, py + 346), (cx + 30, py + 338), (cx + 62, py + 280), (cx + 54, py + 210)], True), "#f4f9e6", depth=9, width=2.4, edge=STEM)
            c.solid(smooth([(cx - 50, py + 44), (cx - 36, py + 18), (cx + 36, py + 18), (cx + 50, py + 44), (cx, py + 56)], True), "#d3e6a8", depth=10, width=2.8, edge=STEM)
            for k in range(4):
                for s in (-1, 1):
                    y = py + 208 + 34 * k
                    c.line([(cx + s * 52, y), (cx + s * 30, y + 3)], 4, STEM)
                    c.solid(ellipse(cx + s * 20, y + 4, 15, 12), "#f0dca0", depth=6, width=2.2, edge="#7a5a24")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q89: the first opening -------------------------------------------------
ECTO, MESO, ENDO = "#5f9fd8", "#d9564a", "#f2cf4a"


def make_blastopore_fates(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 306, py + 196

        def layer(rx, ry, wide, colour, gap=0.0):
            """Ring with an opening of ``gap`` degrees at the bottom."""
            pts = [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a))) for a in [90 + gap + (360 - 2 * gap) * k / 90 for k in range(91)]]
            c.line(pts, wide + 5, mix(colour, "#1c2430", 0.55))
            c.line(pts, wide, colour)
        if part == "no_gut":                               # one layer round a hollow, no way in
            layer(140, 132, 30, ECTO)
            for k in range(26):
                a = 2 * math.pi * k / 26
                c.line([(cx + 126 * math.cos(a), cy + 118 * math.sin(a)), (cx + 154 * math.cos(a), cy + 146 * math.sin(a))], 2.4, "#2f5a84")
            continue
        layer(166, 150, 25, ECTO, 11)
        gut = [(cx - 26, cy + 146), (cx - 34, cy + 60), (cx - 58, cy - 20), (cx - 44, cy - 84), (cx, cy - 104), (cx + 44, cy - 84), (cx + 58, cy - 20), (cx + 34, cy + 60), (cx + 26, cy + 146)]
        if part != "two_layers":
            for s in (-1, 1):                              # middle layer between skin and gut
                c.solid(smooth([(cx + s * 74, cy + 92), (cx + s * 112, cy + 60), (cx + s * 124, cy - 20), (cx + s * 96, cy - 86), (cx + s * 78, cy - 50), (cx + s * 92, cy + 6)], True), MESO, depth=14, width=2.6, edge="#7a1f18")
        c.line(smooth(gut), 28, mix(ENDO, "#1c2430", 0.55))
        c.line(smooth(gut), 23, ENDO)
        if part == "deuterostome":                         # new opening breaks through at the far end
            c.line([(cx, cy - 92), (cx, cy - 166)], 34, "#f5f8fb")
            for s in (-1, 1):
                c.line([(cx + s * 21, cy - 92), (cx + s * 21, cy - 148)], 9, ENDO)
            c.text(cx + 82, cy - 176, "mouth", 27)
            c.text(cx + 78, cy + 176, "anus", 27)
        elif part == "protostome":
            c.line([(cx, cy - 92), (cx, cy - 166)], 34, "#f5f8fb")
            for s in (-1, 1):
                c.line([(cx + s * 21, cy - 92), (cx + s * 21, cy - 148)], 9, ENDO)
            c.text(cx + 78, cy - 176, "anus", 27)
            c.text(cx + 82, cy + 176, "mouth", 27)
        else:
            c.text(cx + 82, cy + 176, "mouth", 27)
        c.arrow([(cx - 64, cy + 186), (cx - 14, cy + 168)], 6, INK, 20)
    for x, colour, words, gap in ((170, ECTO, "ectoderm", 132), (470, MESO, "mesoderm", 138), (790, ENDO, "endoderm", 136)):
        c.solid(rounded(x, 842, x + 46, 872, 8), colour, depth=7, width=2.2)
        c.text(x + gap, 857, words, 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q90: what carries oxygen -----------------------------------------------
def make_blood_pigments(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f3f8fa")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 170, py + 206
        zx, zy = px + 448, py + 200
        if part == "bee":
            for s, turn in ((0, -64), (1, -34)):
                c.solid(place(smooth([(0, 0), (40, -28), (104, -30), (118, 0), (60, 16)], True), cx + 6, cy - 34, turn - 40 * (1 - s)), "#dcecf5", depth=8, shadow=2, width=2.4, edge="#7d95a8")
            c.solid(ellipse(cx - 52, cy + 8, 82, 47), "#f0c23c", depth=24, shadow=4, width=3, edge="#5a3a10")
            for dx in (-100, -66, -32):
                h = 46 * math.sqrt(max(0, 1 - ((dx + 52) / 82) ** 2))
                c.line([(cx + dx, cy + 8 - h), (cx + dx, cy + 8 + h)], 15, "#3a2a1a")
            c.solid(ellipse(cx + 44, cy - 2, 41, 39), "#c9953a", depth=16, width=3, edge="#5a3a10")
            c.solid(ellipse(cx + 102, cy + 2, 28, 27), "#3a2a1a", depth=11, width=2.8)
            c.solid(ellipse(cx + 110, cy - 5, 9, 13), "#8a94a0", depth=4, width=1.8)
            for dx in (92, 110):
                c.line(smooth([(cx + dx, cy - 22), (cx + dx + 12, cy - 54), (cx + dx + 32, cy - 62)]), 4, "#3a2a1a")
            for dx in (20, 44, 66):
                c.line([(cx + dx, cy + 34), (cx + dx - 6, cy + 70), (cx + dx + 8, cy + 96)], 5, "#3a2a1a")
            focus = (cx - 14, cy + 10)
        elif part == "snail":
            c.solid(smooth([(cx - 146, cy + 120), (cx - 60, cy + 84), (cx + 70, cy + 80), (cx + 108, cy + 20), (cx + 128, cy - 22), (cx + 156, cy - 18), (cx + 158, cy + 50), (cx + 128, cy + 118)], True), "#e0c49a", depth=18, shadow=4, width=3, edge="#7a5a30")
            for a, b in (((134, -14), (128, -64)), ((150, -10), (164, -58))):
                c.line([(cx + a[0], cy + a[1]), (cx + b[0], cy + b[1])], 9, "#7a5a30")
                c.line([(cx + a[0], cy + a[1]), (cx + b[0], cy + b[1])], 5, "#e0c49a")
            c.solid(ellipse(cx - 6, cy + 14, 94, 88), "#b9743a", depth=40, shadow=4, width=3.2, edge="#5a3214")
            c.line(smooth([(cx - 6 + (78 - 6 * k) * math.cos(0.55 * k), cy + 14 + (73 - 5.7 * k) * math.sin(0.55 * k)) for k in range(12)]), 6, "#5a3214")
            focus = (cx + 60, cy + 90)
        elif part == "earthworm":
            body = smooth([(cx - 130, cy + 110), (cx - 60, cy + 70), (cx - 90, cy - 10), (cx - 10, cy - 60), (cx + 60, cy - 10), (cx + 40, cy + 60), (cx + 110, cy + 100)])
            c.line(body, 45, "#7a3a34")
            c.tube(body, 38, "#e0a094", depth=15)
            n = len(body)
            for k in range(4, n - 4, max(1, n // 32)):
                (ax, ay), (bx, by) = body[k - 1], body[k + 1]
                d = math.hypot(bx - ax, by - ay) or 1
                c.line([(body[k][0] + 18 * (by - ay) / d, body[k][1] - 18 * (bx - ax) / d), (body[k][0] - 18 * (by - ay) / d, body[k][1] + 18 * (bx - ax) / d)], 2, "#b56a5e")
            c.line(body[3:-3], 5, "#c0302a")
            focus = (cx + 52, cy + 20)
        else:
            c.solid(smooth([(cx - 104, cy + 2), (cx - 160, cy - 54), (cx - 146, cy), (cx - 160, cy + 58)], True), "#8fb0c4", depth=10, shadow=3, width=2.8, edge="#3f5f74")
            c.solid(smooth([(cx - 40, cy - 54), (cx + 10, cy - 98), (cx + 70, cy - 56)], True), "#8fb0c4", depth=8, width=2.6, edge="#3f5f74")
            c.solid(smooth([(cx - 118, cy), (cx - 40, cy - 58), (cx + 60, cy - 66), (cx + 146, cy), (cx + 60, cy + 66), (cx - 40, cy + 58)], True), "#b9d3e0", depth=34, shadow=5, width=3.2, edge="#3f5f74")
            c.line(smooth([(cx + 72, cy - 54), (cx + 52, cy), (cx + 72, cy + 54)]), 4, "#3f5f74")
            c.solid(ellipse(cx + 104, cy - 14, 10, 10), "#14181d", depth=0, width=3, edge="#ffffff")
            focus = (cx + 20, cy + 6)
        for s in (-1, 1):
            c.line([focus, (zx - 66, zy + s * 88)], 2.6, "#9aa7b3")
        fluid = {"bee": "#f3f0d8", "snail": "#b9d3f3", "earthworm": "#f2a59c", "fish": "#fbecd0"}[part]
        c.solid(ellipse(zx, zy, 112, 112), fluid, depth=0, shadow=5, width=3.4, edge="#7d8b99")
        cells = ((-44, -52), (40, -40), (-60, 22), (8, 8), (62, 40), (-14, 68))
        if part == "fish":
            for dx, dy in (*cells, (-6, -86), (80, -6), (34, 82), (-84, -18)):
                c.solid(ellipse(zx + dx, zy + dy, 23, 17), "#d9483f", depth=8, width=2)
                c.solid(ellipse(zx + dx, zy + dy, 8, 6), "#7a4fa0", depth=2, width=1.2)
        else:
            for dx, dy in cells[:4]:
                c.solid(ellipse(zx + dx, zy + dy, 21, 20), "#ffffff", depth=8, width=2, edge="#8a94a0")
                c.solid(ellipse(zx + dx, zy + dy, 9, 8), "#a58ad0", depth=3, width=1.4)
            tone = {"snail": "#2f6fc0", "earthworm": "#c0302a"}.get(part)
            if tone:
                for k in range(34):
                    a, q = 2.399 * k, 98 * math.sqrt((k + 0.5) / 34)
                    x, y = q * math.cos(a), q * math.sin(a)
                    if all(math.hypot(x - dx, y - dy) > 28 for dx, dy in cells[:4]):
                        c.solid(ellipse(zx + x, zy + y, 6, 6), tone, depth=3, width=1.2)
            else:                                          # air tube beside the tissue
                tube = smooth([(zx - 86, zy + 62), (zx - 10, zy + 58), (zx + 40, zy + 10), (zx + 96, zy - 4)])
                c.line(tube, 23, "#2f6f94")
                c.line(tube, 17, "#e3f3fb")
                for k in range(3, len(tube) - 2, 3):
                    (ax, ay), (bx, by) = tube[k - 1], tube[k + 1]
                    d = math.hypot(bx - ax, by - ay) or 1
                    c.line([(tube[k][0] + 8 * (by - ay) / d, tube[k][1] - 8 * (bx - ax) / d), (tube[k][0] - 8 * (by - ay) / d, tube[k][1] + 8 * (bx - ax) / d)], 2, "#5f9ab8")
    _letters(c, corners)
    return c.save(spec.asset_id)
