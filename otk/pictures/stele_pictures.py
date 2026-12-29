"""Changed genes, tissues of stem, leaf and bark, what meristems make, and conducting cells.

Drawn with the illustration kit from ``otk.sets._support.stele_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

GREEN, GREEN_EDGE = "#a8d08a", "#2f6a2a"
WOOD, WOOD_EDGE = "#d9a05a", "#6a3f14"


# ---- Q51: changed copies of one gene ----------------------------------------
def make_mutant_products(spec) -> Path:
    from otk.sets._support.stele_diagrams import MUTANTS, ORIGINAL, peptide
    c = Canvas(1200, 836)
    tones = {"A": "#4fae5a", "U": "#e8902a", "G": "#5a5fc0", "C": "#2f9fc0"}
    beads = {"Met": "#f2cf6a", "Ala": "#8fbbe0", "Gln": "#a8d08a", "Tyr": "#f0a5a0", "Trp": "#c9a8e0", "Glu": "#e0604f", "Val": "#d98a3a", "Asn": "#7fc0b0", "Thr": "#b9a58a"}
    before = peptide(ORIGINAL)

    def row(x0, y0, message, spot, step):
        for k, letter in enumerate(message):
            x = x0 + step * k + 6 * (k // 3)
            c.solid(rounded(x, y0, x + step - 3, y0 + 40, 5), tones[letter], depth=5, width=1.6)
            c.text(x + (step - 3) / 2, y0 + 20, letter, 23, "#ffffff")
            if k == spot:
                c.line([(x - 4, y0 - 5), (x + step + 1, y0 - 5), (x + step + 1, y0 + 45), (x - 4, y0 + 45), (x - 4, y0 - 5)], 4.4, "#c0202a")
        chain = peptide(message)
        for k, word in enumerate(chain):
            x = x0 + (3 * k + 1.5) * step + 6 * k
            if k:
                c.line([(x - 3 * step - 6, y0 + 122), (x, y0 + 122)], 6, "#39424e")
        for k, word in enumerate(chain):
            x = x0 + (3 * k + 1.5) * step + 6 * k
            c.arrow([(x, y0 + 50), (x, y0 + 80)], 4, "#7d8b99", 14)
            c.solid(ellipse(x, y0 + 122, 38, 33), beads[word], depth=14, shadow=3, width=3 if k < len(before) and word == before[k] else 4.4, edge="#39424e" if k < len(before) and word == before[k] else "#c0202a")
            c.text(x, y0 + 122, word, 24)
    c.solid(rounded(12, 12, 1188, 196, 24), "#fdf8ea", depth=0, width=2, edge="#c3ced9")
    c.text(190, 104, "original", 33)
    row(368, 30, ORIGINAL, None, 40)
    corners = [(12, 208), (612, 208), (12, 522), (612, 522)]
    for x, y in corners:
        c.solid(rounded(x, y, x + 576, y + 302, 24), "#f6f9fb", depth=0, edge="#c3ced9", width=2)
    for part, (px, py) in zip(spec.parts, corners):
        message, spot = MUTANTS[part]
        row(px + 22, py + 96, message, spot, 34)
    _letters(c, corners)
    return c.save(spec.asset_id)


def _cells(c: Canvas, spots, r, tone, edge, wall=2.0, depth=4.0, seed=0):
    for k, (x, y) in enumerate(spots):
        c.solid(blob(x, y, r, r * 0.94, 0.09, seed + k, 9), tone, depth=depth, width=wall, edge=edge)


# ---- Q52: a young stem cut across -------------------------------------------
def make_stem_tissues(spec) -> Path:
    c = Canvas(1240, 900)
    c.solid(rounded(12, 12, 1228, 888, 30), "#f6faf3", depth=0, width=2.2, edge="#c3ced9")
    ox, oy = 620, 1240                                      # a wedge of a wide round stem

    def at(deg, r):
        a = math.radians(deg - 90)
        return ox + r * math.cos(a), oy + r * math.sin(a)

    def band(r0, r1, tone, edge, wide=2.4, reach=25.0):
        n = 40
        c.solid([*[at(-reach + 2 * reach * k / n, r1) for k in range(n + 1)], *[at(reach - 2 * reach * k / n, r0) for k in range(n + 1)]], tone, depth=0, width=wide, edge=edge)
    band(400, 1080, "#eef6dc", GREEN_EDGE, 3)
    for ring, r in enumerate(range(430, 900, 42)):
        n = int(50 * math.radians(1) * r / 44)
        _cells(c, [at(-24 + 48 * (k + 0.5 * (ring % 2)) / n, r) for k in range(n)], 20, "#f7fbe9", "#a8c08a", 1.6, 3, ring * 60)
    for k in range(66):                                    # epidermis under its cuticle
        a = -24.6 + 49.2 * k / 66
        c.solid([at(a, 1042), at(a, 1074), at(a + 0.72, 1074), at(a + 0.72, 1042)], "#cfe0f0", depth=5, width=2.2, edge="#4a6a8a")
    c.line([at(-25 + k, 1080) for k in range(51)], 8, "#5f9f4a")
    for ring, r in enumerate((1016, 982, 948)):            # collenchyma: corners thickened
        for k in range(23):
            x, y = at(-23.4 + 48 * (k + 0.5 * (ring % 2)) / 23.6, r)
            c.solid(ellipse(x, y, 19.5, 18.5), "#5f9f5a", depth=0, width=1, edge="#3f7a3a")
            c.solid(blob(x, y, 13, 12, 0.14, ring * 70 + k, 7), "#eaf6dc", depth=4, width=1.4, edge="#3f7a3a")
    for middle in (-15, 0, 15):
        cap = [at(middle + 4.6 * math.cos(math.radians(t)), 846 + 44 * math.sin(math.radians(t))) for t in range(0, 361, 10)]
        c.solid(cap, "#c9b59a", depth=6, width=2.4, edge="#6a5030")
        for k in range(18):
            q = at(middle + 3.8 * math.cos(k * 2.4) * math.sqrt((k + 0.5) / 18), 846 + 36 * math.sin(k * 2.4) * math.sqrt((k + 0.5) / 18))
            c.solid(ellipse(*q, 8, 8), "#8a6a44", depth=3, width=1.4, edge="#4a3014")
            c.solid(ellipse(*q, 2.6, 2.6), "#f3e6d0", depth=0, width=0.6)
        for ring in range(3):
            for k in range(5):
                x, y = at(middle - 4.3 + 2.0 * k + 0.7 * (ring % 2), 786 - 25 * ring)
                c.solid(blob(x, y, 13, 12, 0.1, 400 + ring * 9 + k, 8), "#e2a5c4", depth=4, width=1.8, edge="#8a3a64")
                if (k + ring) % 3 == 0:
                    c.solid(ellipse(x + 10, y + 8, 6, 6), "#b05a88", depth=2, width=1.2, edge="#6a2a4a")
        for k in range(16):
            for ring in range(2):
                q = at(middle - 4.0 + 0.53 * k, 712 - 12 * ring)
                c.solid([(q[0] - 6, q[1] - 5), (q[0] + 6, q[1] - 5), (q[0] + 6, q[1] + 5), (q[0] - 6, q[1] + 5)], "#f3f0c4", depth=0, width=1.2, edge="#8a8a4a")
        for ring, (r, n, size) in enumerate(((664, 2, 25), (612, 2, 21), (568, 3, 14), (536, 3, 11))):
            for k in range(n):
                x, y = at(middle - 4.5 + 9 * (k + 0.5) / n, r)
                c.solid(blob(x, y, size, size, 0.05, ring * 8 + k, 10), "#c0392b", depth=6, width=3.4, edge="#6a1a14")
                c.solid(blob(x, y, size * 0.68, size * 0.68, 0.05, ring * 8 + k, 10), "#fdf5ef", depth=0, width=1.4, edge="#6a1a14")
    places = {"epidermis": (at(-17, 1058), (110, 110)), "collenchyma": (at(7.6, 982), (1060, 84)), "phloem": (at(2.4, 761), (1130, 330)), "xylem": (at(2.25, 612), (1130, 760))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q53: a leaf and a piece of bark ----------------------------------------
def make_leaf_and_bark(spec) -> Path:
    c = Canvas(1240, 860)
    c.solid(rounded(12, 12, 1228, 848, 30), "#f7f9f4", depth=0, width=2.2, edge="#c3ced9")
    c.text(390, 56, "leaf", 32, italic=True)
    c.text(990, 56, "bark of an old stem", 32, italic=True)
    x0, x1 = 60, 720
    # the midrib bulges below the blade
    c.solid([(x0, 170), (x1, 170), (x1, 540), (560, 540), *smooth([(560, 540), (500, 640), (390, 690), (280, 640), (220, 540)])[1:], (x0, 540)], "#eef6dc", depth=0, shadow=3, width=3, edge=GREEN_EDGE)
    for k in range(22):
        x = x0 + 30 * k
        c.solid([(x, 172), (x + 30, 172), (x + 30, 208), (x, 208)], "#cfe0f0", depth=5, width=2.2, edge="#4a6a8a")
        if not 4 < k < 17:
            c.solid([(x, 502), (x + 30, 502), (x + 30, 538), (x, 538)], "#cfe0f0", depth=5, width=2.2, edge="#4a6a8a")
    for k in range(20):
        a = math.radians(4 + 172 * k / 19)
        x, y = 390 + 157 * math.cos(a), 540 + 132 * math.sin(a)
        c.solid(place([(-14, -13), (14, -13), (14, 13), (-14, 13)], x, y, math.degrees(a) + 90), "#cfe0f0", depth=4, width=2, edge="#4a6a8a")
    for k in range(27):                                    # palisade
        x = x0 + 13 + 24.4 * k
        if not 280 < x < 500:
            c.solid(rounded(x - 11, 212, x + 11, 330, 10), "#8cc26e", depth=6, width=2, edge=GREEN_EDGE)
            for j in range(4):
                c.solid(ellipse(x + (4 if j % 2 else -4), 232 + 26 * j, 5, 7), "#3f8a3a", depth=0, width=1)
    for k in range(62):                                    # spongy
        x, y = x0 + 26 + 40 * (k % 16) + 18 * (k // 16 % 2), 356 + 44 * (k // 16) + 7 * (k % 3)
        if not 256 < x < 524:
            c.solid(blob(x, y, 19, 16, 0.16, k, 8), "#b9dc9a", depth=5, width=1.8, edge=GREEN_EDGE)
    for x, y in [(300 + 30 * k + 15 * (j % 2), 400 + 27 * j) for j in range(-4, 8) for k in range(7)]:
        if ((x - 390) ** 2 / 130 ** 2 + (y - 520) ** 2 / 124 ** 2 < 1 or (288 < x < 492 and 290 < y < 420)) and (x - 390) ** 2 / 84 ** 2 + (y - 440) ** 2 / 84 ** 2 > 1:
            c.solid(blob(x, y, 15, 14, 0.08, int(x), 8), "#f7fbe9", depth=3, width=1.6, edge="#a8c08a")
    c.solid(ellipse(390, 432, 82, 76), "#f3ead0", depth=5, width=2.4, edge="#8a6a34")
    for k in range(10):
        c.solid(ellipse(330 + 30 * (k % 5), 402 + 26 * (k // 5), 12, 12), "#fdf5ef", depth=0, width=4, edge="#b8392b")
    for k in range(12):
        c.solid(ellipse(338 + 21 * (k % 6), 464 + 18 * (k // 6), 8, 8), "#e2a5c4", depth=2, width=1.5, edge="#8a3a64")
    for j in range(2):                                     # collenchyma above the vein and below it
        for k in range(8):
            for y in (226 + 28 * j, 622 + 24 * j):
                x = 292 + 28 * k + 14 * (j % 2)
                if y < 300 or (x - 390) ** 2 / 142 ** 2 + (y - 540) ** 2 / 118 ** 2 < 0.92:
                    c.solid(ellipse(x, y, 15, 14), "#5f9f5a", depth=0, width=1, edge="#3f7a3a")
                    c.solid(blob(x, y, 9, 9, 0.12, k + j, 7), "#eaf6dc", depth=3, width=1.3, edge="#3f7a3a")
    # bark: cork, cork cambium, phelloderm, cortex
    b0, b1 = 800, 1180
    c.solid([(b0, 170), (b1, 170), (b1, 740), (b0, 740)], "#f3ead0", depth=0, shadow=3, width=3, edge="#5a3a1c")
    for j in range(7):
        for k in range(10):
            c.solid([(b0 + 38 * k, 172 + 34 * j), (b0 + 38 * k + 37, 172 + 34 * j), (b0 + 38 * k + 37, 205 + 34 * j), (b0 + 38 * k, 205 + 34 * j)], mix("#8a5a34", "#b98a5a", j / 7), depth=5, width=2, edge="#4a2f14")
    for k in range(10):
        c.solid([(b0 + 38 * k, 412), (b0 + 38 * k + 37, 412), (b0 + 38 * k + 37, 428), (b0 + 38 * k, 428)], "#f6e27a", depth=3, width=2, edge="#7a6414")
        c.solid(ellipse(b0 + 38 * k + 18, 420, 5, 4), "#8a6fc0", depth=0, width=1)
        for j in range(3):
            c.solid([(b0 + 38 * k, 430 + 36 * j), (b0 + 38 * k + 37, 430 + 36 * j), (b0 + 38 * k + 37, 465 + 36 * j), (b0 + 38 * k, 465 + 36 * j)], "#a8d0b0", depth=6, width=2, edge="#2f6a4a")
            c.solid(ellipse(b0 + 38 * k + 12, 440 + 36 * j + 6, 5, 5), "#8a6fc0", depth=2, width=1)
    for k in range(32):
        x, y = b0 + 28 + 46 * (k % 8) + 22 * (k // 8 % 2), 562 + 42 * (k // 8)
        if x > b1 - 20 or y > 730:
            continue
        c.solid(blob(x, y, 22, 20, 0.1, 90 + k, 9), "#f9f4e4", depth=4, width=1.8, edge="#b9a06a")
    places = {"epidermis": ((164, 190), (110, 104)), "parenchyma": ((170, 280), (110, 700)), "collenchyma": ((390, 634), (520, 770)), "phelloderm": ((990, 484), (760, 620))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q54: what each meristem makes ------------------------------------------
def make_meristem_products(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8faf5")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 204
        if part == "guard_cells":                          # surface view of a leaf
            c.solid(rounded(px + 78, py + 24, px + 560, py + 372, 16), "#dcecc4", depth=0, width=2.6, edge=GREEN_EDGE)
            for k in range(16):
                x, y = px + 132 + 112 * (k % 4) + (40 if (k // 4) % 2 else 0), py + 62 + 88 * (k // 4)
                if math.hypot(x - cx, (y - cy) * 1.1) > 118:
                    c.line([(q[0], q[1]) for q in smooth([(x - 50, y - 6), (x - 20, y - 34), (x + 20, y - 26), (x + 48, y + 2), (x + 20, y + 34), (x - 22, y + 28)], True)], 3, "#7aa05a")
            for s in (-1, 1):
                kidney = [(cx + s * 10, cy - 96), *smooth([(cx + s * 10, cy - 96), (cx + s * 66, cy - 78), (cx + s * 86, cy), (cx + s * 66, cy + 78), (cx + s * 10, cy + 96)])[1:], *smooth([(cx + s * 10, cy + 96), (cx + s * 25, cy + 48), (cx + s * 29, cy), (cx + s * 25, cy - 48), (cx + s * 10, cy - 96)])[1:-1]]
                c.solid(kidney, "#8cc26e", depth=18, shadow=3, width=3.2, edge=GREEN_EDGE)
                for y in (-58, -20, 22, 60):
                    c.solid(ellipse(cx + s * 52, cy + y, 11, 14), "#3f8a3a", depth=4, width=1.4)
            c.solid(ellipse(cx, cy, 20, 62), "#39424e", depth=0, width=1.4)
        elif part == "root_hair":
            for k in range(6):
                y = py + 26 + 58 * k
                c.solid([(px + 100, y), (px + 176, y), (px + 176, y + 57), (px + 100, y + 57)], "#f7ecd0", depth=8, width=2.6, edge="#8a6a34")
            for k, reach in ((1, 330), (3, 370), (4, 250)):
                y = py + 26 + 58 * k
                hair = rounded(px + 160, y + 13, px + 180 + reach, y + 44, 15)
                c.solid(hair, "#f7ecd0", depth=8, width=2.6, edge="#8a6a34")
                c.solid([(px + 156, y + 15), (px + 186, y + 15), (px + 186, y + 42), (px + 156, y + 42)], "#f7ecd0", depth=0, width=0.1, edge="#f7ecd0")
                c.solid(ellipse(px + 230, y + 28, 11, 9), "#8a6fc0", depth=4, width=1.6, edge="#4a2f7a")
            for k in range(22):
                x, y = px + 226 + 320 * ((k * 0.618) % 1), py + 36 + 330 * ((k * 0.7549 + 0.2) % 1)
                if all(abs(y - (py + 26 + 58 * q + 28)) > 34 for q in (1, 3, 4)):
                    c.solid(blob(x, y, 13, 11, 0.2, k, 7), "#b98a5a", depth=5, width=1.8, edge="#5a3a1c")
        elif part == "pericycle":                          # centre of a root cut across
            c.solid(ellipse(cx, cy, 184, 178), "#fbf4e2", depth=0, shadow=3, width=2.8, edge="#8a6a34")
            for ring, (r, n) in enumerate(((160, 24), (134, 21))):
                _cells(c, [(cx + r * math.cos(2 * math.pi * k / n + ring), cy + r * math.sin(2 * math.pi * k / n + ring)) for k in range(n)], 18, "#f7ecd0", "#b9a06a", 1.6, 3, ring * 40)
            for r0, r1, n, tone, edge in ((102, 120, 28, "#d9b98a", "#6a4a1c"), (80, 101, 24, "#f0902a", "#7a3a0a")):
                for k in range(n):
                    a, b = 2 * math.pi * k / n, 2 * math.pi * (k + 0.94) / n
                    c.solid([(cx + r0 * math.cos(a), cy + r0 * math.sin(a)), (cx + r1 * math.cos(a), cy + r1 * math.sin(a)), (cx + r1 * math.cos(b), cy + r1 * math.sin(b)), (cx + r0 * math.cos(b), cy + r0 * math.sin(b))], tone, depth=4, width=1.8, edge=edge)
            c.solid(ellipse(cx, cy, 78, 78), "#f7f0dc", depth=0, width=1.6, edge="#8a6a34")
            for k in range(4):
                a = k * math.pi / 2
                for q, r in ((24, 16), (48, 12), (66, 8)):
                    c.solid(ellipse(cx + q * math.cos(a), cy + q * math.sin(a), r, r), "#fdf5ef", depth=0, width=4.4, edge="#b8392b")
                for j in range(4):
                    c.solid(ellipse(cx + 54 * math.cos(a + 0.785) + 11 * math.cos(1.57 * j), cy + 54 * math.sin(a + 0.785) + 11 * math.sin(1.57 * j), 7, 7), "#e2a5c4", depth=2, width=1.4, edge="#8a3a64")
        else:                                              # cork splitting on an old trunk
            for j in range(6):
                for k in range(12):
                    x, y = px + 84 + 40 * k, py + 40 + 34 * j
                    if not (j < 3 and k in (5, 6) and (j < 2 or k == 5)):
                        c.solid([(x, y), (x + 39, y), (x + 39, y + 33), (x, y + 33)], mix("#7a4a2a", "#b98a5a", j / 6), depth=6, width=2.2, edge="#3f2610")
            for k in range(12):
                x = px + 84 + 40 * k
                c.solid([(x, py + 246), (x + 39, py + 246), (x + 39, py + 264), (x, py + 264)], "#f6e27a", depth=3, width=2.2, edge="#7a6414")
                c.solid(ellipse(x + 19, py + 255, 6, 4.4), "#8a6fc0", depth=0, width=1)
            for k in range(22):
                x, y = px + 106 + 42 * (k % 11) + 18 * (k // 11), py + 288 + 38 * (k // 11)
                c.solid(blob(x, y, 21, 17, 0.1, k, 9), "#f9f4e4", depth=4, width=1.8, edge="#b9a06a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q55: cells that conduct ------------------------------------------------
def make_pipeline_cells(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fbf9f5")
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 312
        if part == "vessel":                               # wide, open-ended, ringed walls
            for y0, y1 in ((py + 18, py + 192), (py + 200, py + 374)):
                c.solid([(cx - 82, y0), (cx + 82, y0), (cx + 82, y1), (cx - 82, y1)], WOOD, depth=20, shadow=3, width=3.4, edge=WOOD_EDGE)
                c.solid([(cx - 54, y0 - 1), (cx + 54, y0 - 1), (cx + 54, y1 + 1), (cx - 54, y1 + 1)], "#fdfaf2", depth=0, width=0.1, edge="#fdfaf2")
                for s in (-1, 1):
                    c.line([(cx + s * 54, y0), (cx + s * 54, y1)], 3, WOOD_EDGE)
                    for k in range(5):
                        y = y0 + 20 + 33 * k
                        c.solid(rounded(cx + s * 68 - 10, y, cx + s * 68 + 10, y + 12, 5), "#fdfaf2", depth=0, width=1.8, edge=WOOD_EDGE)
        elif part == "tracheid":                           # narrow, closed tapering ends, pits
            for dx, dy in ((-62, 0), (0, 56), (62, -10)):
                spine = [(cx + dx, py + 10 + max(0, dy)), (cx + dx + 32, py + 76 + dy), (cx + dx + 32, py + 292 + dy * 0.5), (cx + dx, py + 378 + min(0, dy)), (cx + dx - 32, py + 312 + dy * 0.5), (cx + dx - 32, py + 96 + dy)]
                c.solid(spine, WOOD, depth=13, shadow=2, width=3.2, edge=WOOD_EDGE)
                c.solid([(cx + dx + (x - cx - dx) * 0.52, py + 194 + (y - py - 194) * 0.86) for x, y in spine], "#fdfaf2", depth=0, width=2.2, edge=WOOD_EDGE)
                for k in range(5):
                    y = py + 124 + 34 * k + dy * 0.6
                    c.solid(ellipse(cx + dx + 24, y, 5.4, 7), "#fdfaf2", depth=0, width=1.6, edge=WOOD_EDGE)
                    c.solid(ellipse(cx + dx - 24, y, 5.4, 7), "#fdfaf2", depth=0, width=1.6, edge=WOOD_EDGE)
        else:
            sieve = part == "sieve_tube"
            for y0, y1 in ((py + 22, py + 192), (py + 200, py + 370)) if sieve else ((py + 40, py + 352),):
                half = 72 if sieve else 60
                c.solid(rounded(cx - half, y0, cx + half, y1, 12 if sieve else 26), "#e6c4dc", depth=14, shadow=3, width=3.2, edge="#8a3a64")
                c.solid(rounded(cx - half + 13, y0 + 13, cx + half - 13, y1 - 13, 9 if sieve else 18), "#fbf0f7", depth=0, width=2, edge="#c08aa8")
            if sieve:
                for k in range(5):                         # pores of the plate between the cells
                    c.solid([(cx - 52 + 24 * k, py + 172), (cx - 42 + 24 * k, py + 172), (cx - 42 + 24 * k, py + 220), (cx - 52 + 24 * k, py + 220)], "#fbf0f7", depth=0, width=1.6, edge="#8a3a64")
                for x, y in ((-34, 60), (28, 94), (-22, 134), (32, 262), (-32, 300), (14, 334)):
                    c.solid(ellipse(cx + x, py + y, 10, 7), "#f2cf6a", depth=3, width=1.6, edge="#8a6414")
            else:
                c.solid(ellipse(cx, py + 170, 32, 41), "#8a6fc0", depth=14, width=2.8, edge="#4a2f7a")
                c.solid(ellipse(cx + 5, py + 178, 11, 12), "#5a3f9a", depth=0, width=1)
                for x, y, a in ((-20, 84, 30), (20, 104, -24), (-24, 246, -34), (20, 262, 26), (-10, 306, 6)):
                    c.solid(place(ellipse(0, 0, 18, 9), cx + x, py + y, a), "#f0a55a", depth=5, width=2, edge="#8a4414")
                    c.line(place([(-9, -3), (-4, 4), (1, -4), (6, 4), (10, -2)], cx + x, py + y, a), 1.8, "#8a4414")
    _letters(c, corners)
    return c.save(spec.asset_id)
