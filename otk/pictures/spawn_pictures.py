"""The inner ear, four kinds of genome, broth with and without cells and a mushroom.

Drawn with the illustration kit from ``otk.sets._support.spawn_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.spawn_diagrams import FLASKS

from .illustration import Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q37: parts of the inner ear ----------------------------------------------------------------
def make_inner_ear_parts(spec) -> Path:
    c = Canvas(1200, 800)
    tone, edge = "#a8c4ec", "#24406e"

    def tube(path, wide):
        path = smooth(path)
        c.line(path, wide + 8, edge)
        c.line(path, wide, tone)
        c.line([(x - wide * 0.16, y - wide * 0.16) for x, y in path], wide * 0.26, mix(tone, "#ffffff", 0.5))
    # nerve behind
    for k in range(6):
        c.line(smooth([(620 + 6 * k, 500 + 10 * k), (760, 590 + 11 * k), (900, 620 + 12 * k), (1120, 610 + 13 * k)]), 11, "#8a6a10")
        c.line(smooth([(620 + 6 * k, 500 + 10 * k), (760, 590 + 11 * k), (900, 620 + 12 * k), (1120, 610 + 13 * k)]), 7, "#f2d05a")
    tube([(470, 380), (420, 220), (470, 90), (560, 80), (610, 190), (580, 350)], 29)
    tube([(450, 420), (300, 400), (210, 300), (250, 190), (370, 200), (500, 330)], 29)
    tube([(430, 440), (300, 500), (210, 580), (300, 640), (430, 570), (510, 450)], 29)
    c.solid(smooth([(410, 420), (430, 340), (520, 312), (610, 340), (640, 420), (610, 490), (520, 520), (440, 490)], True), tone, depth=26, shadow=6, width=4.4, edge=edge)
    for x, y in ((452, 352), (404, 440), (580, 340)):
        c.solid(ellipse(x, y, 37, 34), tone, depth=15, shadow=2, width=3.8, edge=edge)
        c.solid(ellipse(x, y, 19, 16), "#f4b0c0", depth=4, width=2.2, edge="#7a2440")
        for j in range(4):
            c.line([(x - 9 + 6 * j, y + 5), (x - 11 + 7 * j, y - 11)], 2.4, "#7a2440")
    c.solid(smooth([(462, 440), (490, 412), (556, 410), (590, 440), (566, 474), (494, 476)], True), "#f4e0b0", depth=7, width=2.6, edge="#7a5a1f")
    for k in range(17):
        a, b = 480 + 92 * (k * 0.5698 % 1), 424 + 36 * (k * 0.7549 % 1)
        c.solid([(a - 6, b), (a, b - 6), (a + 7, b - 1), (a + 1, b + 6)], "#ffffff", depth=2, width=1.6, edge="#6a5a3a")
    # the snail shell
    spiral = []
    for step in range(0, 190):
        t = step / 189
        r = 142 * (1 - t) + 22 * t
        a = math.radians(196 + 900 * t)
        spiral.append((826 + r * math.cos(a), 398 + r * 0.9 * math.sin(a)))
    c.line(smooth([(620, 420), (650, 404), (690, 372), spiral[0]]), 74, edge)
    c.line(smooth([(620, 420), (650, 404), (690, 372), spiral[0]]), 65, tone)
    for k in range(0, 189, 3):
        w = 62 * (1 - k / 189) + 19 * k / 189
        c.line(spiral[k:k + 5], w + 9, edge)
        c.line(spiral[max(0, k - 5):k + 5], w, tone)
    c.line(spiral[4:-6], 5, "#d9708a")
    tips = {"ampulla": ((452, 350), (760, 110)), "otolith": ((526, 456), (640, 700)), "cochlea": ((884, 340), (1080, 210)), "nerve": ((1000, 640), (1100, 500))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q38: genomes of four kinds ----------------------------------------------------------------------
def make_dna_of_four_kinds(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f7faf9")
    strand, bead = "#3f6fc8", "#f0a83a"
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 318, py + 206
        if part in ("bacterium", "archaeon"):
            wall = "#c4e2b0" if part == "bacterium" else "#f0c8a0"
            c.solid(rounded(cx - 226, cy - 126, cx + 226, cy + 126, 118), wall, depth=22, shadow=5, width=3.8, edge=_dark(wall))
            c.solid(rounded(cx - 206, cy - 106, cx + 206, cy + 106, 100), "#fbfdf6", depth=6, width=2.4, edge=_dark(wall))
            ring = []
            for step in range(181):
                a = math.tau * step / 180
                r = 1 + 0.17 * math.sin(9 * a)
                ring.append((cx + 132 * r * math.cos(a), cy + 63 * r * math.sin(a)))
            c.line(ring, 10, _dark(strand))
            c.line(ring, 6, strand)
            if part == "archaeon":
                for k in range(0, 180, 10):
                    x, y = ring[k]
                    c.solid(ellipse(x, y, 13, 13), bead, depth=5, shadow=1, width=2.4, edge="#6a3f08")
                    c.line(smooth([(x - 13, y - 4), (x, y - 1), (x + 13, y - 4)]), 4, strand)
        elif part == "nucleus":
            c.solid(ellipse(cx, cy, 236, 160), "#f6e8c8", depth=20, shadow=5, width=3.6, edge="#7a6030")
            c.solid(ellipse(cx, cy, 160, 122), "#ece2f6", depth=10, width=4.4, edge="#5a3a8a")
            for x, y, turn in ((-84, -34, 24), (2, -66, -8), (86, -20, 70), (-46, 48, -36), (48, 54, 14)):
                path = place([(a, 11 * math.sin(a * 0.12)) for a in range(-44, 45, 4)], cx + x, cy + y, turn)
                c.line(path, 9, _dark(strand))
                c.line(path, 5, strand)
                for j in (2, 7, 12, 17, 21):
                    c.solid(ellipse(*path[j], 9, 9), bead, depth=3, shadow=1, width=2, edge="#6a3f08")
        else:
            head = [(cx + 84 * math.cos(math.radians(60 * j + 30)), py + 126 + 88 * math.sin(math.radians(60 * j + 30))) for j in range(6)]
            c.solid(head, "#d8c8ec", depth=15, shadow=4, width=3.8, edge="#4a2f7a")
            coil = []
            for step in range(121):
                t = step / 120
                coil.append((cx + 48 * math.sin(math.tau * 5 * t) * (1 - 0.3 * abs(2 * t - 1)), py + 78 + 96 * t))
            c.line(coil, 8, _dark(strand))
            c.line(coil, 4.6, strand)
            c.solid(rounded(cx - 26, py + 214, cx + 26, py + 228, 4), "#b8a0dc", depth=4, width=2.4, edge="#4a2f7a")
            for k in range(6):
                c.solid(rounded(cx - 19, py + 228 + 15 * k, cx + 19, py + 243 + 15 * k, 5), "#c8b4e4", depth=4, width=2.2, edge="#4a2f7a")
            c.solid(rounded(cx - 34, py + 318, cx + 34, py + 333, 5), "#b8a0dc", depth=4, width=2.4, edge="#4a2f7a")
            for s in (-1, 1):
                for reach, low in ((96, 352), (148, 338)):
                    c.line([(cx + 30 * s, py + 324), (cx + reach * 0.72 * s, py + 268), (cx + reach * s, py + low)], 6, "#4a2f7a")
    c.line([(150, 857), (200, 857)], 9, _dark(strand))
    c.line([(150, 857), (200, 857)], 5, strand)
    c.text(244, 857, "DNA", 25)
    c.solid(ellipse(380, 857, 14, 14), bead, depth=4, width=2.4, edge="#6a3f08")
    c.text(548, 857, "histone-like protein", 25)
    c.solid(ellipse(770, 857, 25, 17), "#ece2f6", depth=3, width=3.6, edge="#5a3a8a")
    c.text(864, 857, "nucleus", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q39: broth alone and broth with living cells ------------------------------------------------------------
def make_broth_with_and_without_cells(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fafafb")
    for part, (px, py) in zip(spec.parts, corners):
        for side, (x, grew) in enumerate(zip((px + 196, px + 442), FLASKS[part])):
            glass = smooth([(x - 26, py + 48), (x - 26, py + 130), (x - 92, py + 300), (x - 78, py + 356), (x + 78, py + 356), (x + 92, py + 300), (x + 26, py + 130), (x + 26, py + 48)])
            c.solid(glass, "#f4f9fc", depth=6, shadow=4, width=3.4, edge="#5a7484")
            broth = "#ecc86a" if grew else "#f8ecc0"
            c.solid(smooth([(x - 58, py + 216), (x - 88, py + 298), (x - 75, py + 350), (x + 75, py + 350), (x + 88, py + 298), (x + 58, py + 216)]), broth, depth=5, width=2, edge="#9a7a24")
            c.solid(rounded(x - 33, py + 36, x + 33, py + 56, 8), "#d8dee4", depth=5, width=2.6, edge="#4a5a68")
            if grew:
                for k in range(54):
                    b = (k * 0.7549) % 1
                    half = 50 + 28 * min(1, b * 1.5)
                    c.solid(place(ellipse(0, 0, 5.4, 3.6), x - half + 2 * half * (k * 0.5698 % 1), py + 226 + 112 * b, 41 * k), "#7a5aa8", depth=1, width=1.2, edge="#3a1f5a")
            if side:
                for k, (a, b) in enumerate(((-32, 246), (28, 252), (-52, 298), (2, 294), (52, 304), (-24, 334), (30, 336))):
                    if part == "virus":
                        ghost = [(x + a + 17 * math.cos(math.radians(t + 60 * k)), py + b + 14 * math.sin(math.radians(t + 60 * k))) for t in range(40, 330, 14)]
                        c.line(smooth(ghost), 4, "#2f7a4a")
                    else:
                        c.solid(ellipse(x + a, py + b, 17, 14), "#8ad0a0", depth=5, shadow=1, width=2.2, edge="#1f5a34")
                        c.solid(ellipse(x + a, py + b, 6, 5), "#2f7a4a", depth=1, width=1.2, edge="#1f5a34")
                        if part == "eaten":
                            c.solid(place(ellipse(0, 0, 5.4, 3.6), x + a - 8, py + b + 5, 30), "#7a5aa8", depth=1, width=1.2, edge="#3a1f5a")
    c.solid(place(ellipse(0, 0, 9, 6), 90, 857, 20), "#7a5aa8", depth=2, width=1.6, edge="#3a1f5a")
    c.text(314, 857, "the germ, once it has grown", 25)
    c.solid(ellipse(580, 857, 19, 15), "#8ad0a0", depth=5, width=2.2, edge="#1f5a34")
    c.solid(ellipse(580, 857, 7, 5), "#2f7a4a", depth=1, width=1.2, edge="#1f5a34")
    c.text(692, 857, "living cell", 25)
    c.line(smooth([(836 + 17 * math.cos(math.radians(t)), 857 + 14 * math.sin(math.radians(t))) for t in range(40, 330, 14)]), 4, "#2f7a4a")
    c.text(938, 857, "burst cell", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q40: a mushroom above and under the ground -------------------------------------------------------------------
def make_mushroom_parts(spec) -> Path:
    c = Canvas(1200, 800)
    c.solid([(60, 560), (1140, 560), (1140, 750), (60, 750)], "#c49a6a", depth=0, width=1, edge="#c49a6a")
    ground = smooth([(60, 566), (240, 552), (470, 568), (700, 554), (940, 566), (1140, 556)])
    c.line(ground, 9, "#7a5428")
    for k in range(70):
        c.solid(ellipse(76 + 1048 * (k * 0.5698 % 1), 588 + 152 * (k * 0.7549 % 1), 5, 3.6), "#a87a48", depth=0, width=0.6, edge="#a87a48")
    # threads
    for a, lean, long in ((-150, -1, 190), (-90, -0.7, 170), (-34, -0.3, 160), (26, 0.2, 166), (84, 0.6, 172), (150, 1, 196)):
        root = (560 + a * 0.24, 588)
        tip = (560 + a * 2.1, 588 + long * 0.72)
        mid = ((root[0] + tip[0]) / 2 + 24 * lean, (root[1] + tip[1]) / 2 - 14)
        path = smooth([root, mid, tip])
        c.line(path, 6, "#8a6a44")
        c.line(path, 3.6, "#fbf6e8")
        for f in (0.35, 0.6, 0.82):
            q = path[int(f * (len(path) - 1))]
            for s in (-1, 1):
                twig = smooth([q, (q[0] + 28 * s + 13 * lean, q[1] + 15), (q[0] + 54 * s + 21 * lean, q[1] + 20 + 12 * s)])
                c.line(twig, 5, "#8a6a44")
                c.line(twig, 2.8, "#fbf6e8")
    c.solid(smooth([(516, 586), (524, 460), (530, 330), (590, 330), (598, 460), (612, 586), (564, 602)], True), "#f8efdc", depth=22, shadow=5, width=4, edge="#7a6440")
    for k in range(5):
        c.line(smooth([(532 + 14 * k, 380), (529 + 16 * k, 470), (526 + 18 * k, 566)]), 2.2, "#d8c8a0")
    # underside with gills, then the cap
    c.solid(smooth([(270, 300), (400, 344), (560, 358), (720, 344), (850, 300), (720, 268), (560, 258), (400, 268)], True), "#f0d8c0", depth=8, shadow=3, width=3.4, edge="#6a4028")
    for k in range(-13, 14):
        x = 560 + 21 * k
        top = 300 - 34 * (1 - (k / 14) ** 2) * 0.4
        low = 354 - 46 * (abs(k) / 14) ** 2
        c.line([(560 + 7 * k, top + 14), (x, low)], 3, "#a8704a")
    c.solid(smooth([(262, 302), (284, 214), (380, 126), (560, 84), (740, 126), (836, 214), (858, 302), (720, 272), (560, 262), (400, 272)], True), "#c8443a", depth=36, shadow=7, width=4.4, edge="#5a1510")
    for x, y, r in ((420, 180, 21), (540, 130, 24), (670, 166, 22), (350, 236, 15), (520, 212, 19), (620, 226, 16), (766, 232, 17)):
        c.solid(ellipse(x, y, r * 1.2, r * 0.86), "#fdf3e4", depth=5, shadow=1, width=2.2, edge="#a88a6a")
    for k in range(22):
        a, b = 330 + 460 * (k * 0.5698 % 1), 392 + 130 * (k * 0.7549 % 1)
        if 500 < a < 630:
            continue
        c.solid(ellipse(a, b, 5, 4), "#8a5a3a", depth=1, width=1.2, edge="#4a2a14")
    tips = {"cap": ((730, 170), (980, 120)), "gill": ((690, 326), (980, 330)), "stalk": ((552, 450), (240, 440)), "threads": ((330, 690), (150, 640))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)
