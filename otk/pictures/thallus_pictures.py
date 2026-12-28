"""Bacteria that live with plants, protists, rotten wood, algae and a liverwort.

Drawn with the illustration kit from ``otk.sets._support.thallus_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from .illustration import INK, Canvas, blob, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels

NUCLEUS = "#7d55b0"


# ---- Q101: bacteria and plants ----------------------------------------------

def make_nitrogen_partners(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 300, py + 200
        if part == "rhizobium":
            for path, wide in (([(cx - 120, py + 16), (cx - 112, py + 130), (cx - 130, py + 250), (cx - 104, py + 372)], 24), ([(cx - 116, py + 110), (cx - 190, py + 170), (cx - 238, py + 252)], 12),
                               ([(cx - 126, py + 230), (cx - 190, py + 290), (cx - 214, py + 356)], 11)):
                c.line(smooth(path), wide + 5, "#8a6a34")
                c.tube(smooth(path), wide, "#e3c58a", depth=9)
            for x, y, r in ((cx - 166, py + 144, 21), (cx - 92, py + 190, 20), (cx - 150, py + 264, 23), (cx - 96, py + 304, 19), (cx - 206, py + 212, 17)):
                c.solid(ellipse(x, y, r, r), "#e8a7a0", depth=13, shadow=2, width=2.4, edge="#9c4f48")
            c.line([(cx - 76, py + 178), (cx + 18, cy - 92)], 2.2, "#7d8a99")
            c.line([(cx - 78, py + 204), (cx + 18, cy + 96)], 2.2, "#7d8a99")
            c.solid(ellipse(cx + 92, cy, 132, 132), "#f9d9d4", depth=16, shadow=4, width=4, edge="#9c4f48")
            rng = Random(4)
            for k in range(23):
                a, r = 2.4 * k, 22.5 * math.sqrt(k + 0.4)
                x, y = cx + 92 + r * math.cos(a), cy + r * math.sin(a)
                turn = rng.uniform(0, math.pi)
                c.line([(x - 11 * math.cos(turn), y - 11 * math.sin(turn)), (x + 11 * math.cos(turn), y + 11 * math.sin(turn))], 18, "#8a2f44")
                c.tube([(x - 11 * math.cos(turn), y - 11 * math.sin(turn)), (x + 11 * math.cos(turn), y + 11 * math.sin(turn))], 13, "#d9627a", depth=6)
        elif part == "anabaena":
            leaf = smooth([(px + 34, py + 214), (px + 110, py + 82), (cx, py + 38), (px + 490, py + 92), (px + 548, py + 214), (px + 470, py + 332), (cx, py + 366), (px + 116, py + 332)], True)
            c.solid(leaf, "#8fc47a", depth=36, shadow=5, width=3, edge="#3f7a34")
            c.solid(smooth([(px + 96, py + 210), (px + 180, py + 122), (px + 330, py + 100), (px + 470, py + 150), (px + 494, py + 224), (px + 400, py + 300), (px + 230, py + 310),
                            (px + 124, py + 276)], True), "#eef8ea", depth=0, width=2.6, edge="#3f7a34")
            path = smooth([(px + 126, py + 214), (px + 186, py + 160), (px + 262, py + 178), (px + 316, py + 238), (px + 392, py + 248), (px + 462, py + 190)], steps=30)
            spots, last = [path[0]], path[0]
            for point in path:
                if math.dist(point, last) >= 33:
                    spots.append(point)
                    last = point
            for k, (x, y) in enumerate(spots):
                if k in (3, 9):
                    c.solid(ellipse(x, y, 25, 25), "#f3e6a0", depth=13, shadow=1, width=5.5, edge="#8a7a1e")
                else:
                    c.solid(ellipse(x, y, 18, 18), "#3f9a86", depth=11, width=2, edge="#1f5a4c")
        elif part == "spirochaete":
            for y, start, count, colour in ((py + 116, 116, 66, "#7a6bc4"), (py + 212, 40, 80, "#8f7fd4"), (py + 308, 96, 64, "#7a6bc4")):
                path = [(px + start + 6 * k, y + 27 * math.sin(k * 0.62)) for k in range(count)]
                c.line(path, 17, "#3f3480")
                c.tube(path, 12, colour, depth=6)
        else:
            rng = Random(6)
            for k in range(34):
                a, r = 2.4 * k, 25 * math.sqrt(k + 0.3)
                x, y = cx + 1.12 * r * math.cos(a), cy + r * math.sin(a)
                c.solid(ellipse(x, y, 25, 25), mix("#f0b93a", "#d98a1e", rng.random() * 0.5), depth=16, shadow=2, width=2.2, edge="#8a5a0c")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q102: which protists photosynthesise -----------------------------------

def make_light_protists(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    green, dark = "#4f9a4a", "#2a5f2a"
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 300, py + 200
        if part == "euglena":
            c.line(smooth([(cx + 176, cy - 24), (cx + 206, cy - 64), (cx + 232, cy - 40), (cx + 252, cy - 96)]), 6, dark)
            c.solid(smooth([(cx - 226, cy + 26), (cx - 150, cy + 4), (cx - 60, cy - 66), (cx + 70, cy - 78), (cx + 164, cy - 50), (cx + 182, cy - 18), (cx + 150, cy + 32), (cx + 50, cy + 72),
                            (cx - 70, cy + 68), (cx - 160, cy + 34)], True), "#cfe8b4", depth=44, shadow=5, width=3, edge=dark)
            for dx, dy, turn in ((-104, -4, 30), (-66, 36, -20), (-24, -44, 10), (38, 44, 15), (62, -46, -25), (112, 22, 40), (-124, 18, 0), (4, 44, -40)):
                c.solid(ellipse(cx + dx, cy + dy, 25, 11, turn), green, depth=9, width=1.8, edge=dark)
            c.solid(ellipse(cx + 6, cy - 2, 32, 27), NUCLEUS, depth=16, width=2)
            c.solid(ellipse(cx + 142, cy - 32, 12, 10), "#e0482f", depth=5, width=2)
            c.solid(ellipse(cx + 120, cy - 10, 15, 14), "#ffffff", depth=4, width=1.8)
        elif part == "spirogyra":
            for y0, shift in ((py + 134, -40), (py + 286, 60)):
                c.shape([(px + 14, y0 - 48), (px + 562, y0 - 48), (px + 562, y0 + 48), (px + 14, y0 + 48)], "#e9f5dc", depth=0)
                for k in range(-1, 3):
                    left = px + 14 + shift + 220 * k
                    ribbon = [(left + 14 + 2 * j, y0 + 34 * math.sin(j * 0.13)) for j in range(97)]
                    ribbon = [p for p in ribbon if px + 18 < p[0] < px + 558]
                    if len(ribbon) > 3:
                        c.line(ribbon, 15, dark)
                        c.tube(ribbon, 10, green, depth=5)
                    if px + 40 < left + 110 < px + 540:
                        c.solid(ellipse(left + 110, y0, 17, 15), NUCLEUS, depth=8, width=1.8)
                    if px + 20 < left < px + 556:
                        c.line([(left, y0 - 48), (left, y0 + 48)], 5, dark)
                for side in (-1, 1):
                    c.line([(px + 14, y0 + side * 48), (px + 562, y0 + side * 48)], 5, dark)
        elif part == "volvox":
            for k in range(44):                            # paired hairs of the outer cells
                a = 2 * math.pi * k / 44
                c.line([(cx + 156 * math.cos(a), cy + 156 * math.sin(a)), (cx + 174 * math.cos(a + 0.04), cy + 174 * math.sin(a + 0.04))], 2.4, dark)
            c.solid(ellipse(cx, cy, 158, 158), "#dff0cc", depth=50, shadow=6, width=3, edge=dark)
            for k in range(150):
                r = 150 * math.sqrt((k + 0.5) / 150)
                a = 2.39996 * k
                c.solid(ellipse(cx + r * math.cos(a), cy + r * math.sin(a), 5.4, 5.4), green, depth=2, width=1)
            for dx, dy, r in ((-62, -34, 36), (48, -58, 30), (40, 52, 40), (-50, 66, 27)):
                c.solid(ellipse(cx + dx, cy + dy, r, r), "#7fbf6a", depth=17, shadow=2, width=2.4, edge=dark)
                for k in range(16):
                    q = 0.86 * r * math.sqrt((k + 0.5) / 16)
                    c.shape(ellipse(cx + dx + q * math.cos(2.4 * k), cy + dy + q * math.sin(2.4 * k), 3, 3), dark, depth=0)
        else:
            c.solid(ellipse(cx, py + 304, 118, 38), "#a87a4a", depth=22, shadow=5, width=2.8, edge="#5a3c1c")
            for x0, points, head in ((-86, ((-150, 210), (-206, 150), (-216, 92)), True), (-52, ((-86, 200), (-74, 130), (-110, 62)), True), (-8, ((-14, 200), (10, 120), (-4, 50)), False),
                                     (34, ((70, 206), (66, 130), (100, 68)), True), (80, ((140, 220), (186, 160), (214, 104)), True)):
                path = smooth([(cx + x0, py + 292)] + [(cx + x, py + y) for x, y in points])
                c.line(path, 14, "#8a8f98")
                c.line(path, 9, "#f3f5f8")
                if head:
                    hx, hy = path[-1]
                    c.solid(ellipse(hx, hy, 23, 32), "#e3e6ec", depth=12, shadow=1, width=2.4, edge="#6b727d")
                    for dx, dy in ((-7, -12), (8, -7), (-6, 4), (7, 10), (-3, 17)):
                        c.shape(ellipse(hx + dx, hy + dy, 4.5, 4.5), "#8a8f98", depth=0)
            c.text(cx, py + 367, "dead seed in water", 22, "#4a5765")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q103: how fungi rot wood -----------------------------------------------

def make_rotting_wood(spec) -> Path:
    from otk.sets._support.thallus_diagrams import ROTS
    c = Canvas(1200, 830)
    corners = _panels(c)
    looks = {"sound": ("#cf9f63", "#8a5a2a"), "white_rot": ("#f3ecd9", "#b9a888"), "brown_rot": ("#8a5230", "#4a2814"), "both_gone": ("#c9b396", "#7d684c")}
    for part, (px, py) in zip(spec.parts, corners):
        lignin, cellulose = ROTS[part]
        face, line = looks[part]
        x0, y0, x1, y1 = px + 40, py + 112, px + 296, py + 340
        # A block of wood in three faces.
        c.solid([(x0, y0), (x0 + 44, y0 - 42), (x1 + 44, y0 - 42), (x1, y0)], mix(face, "#ffffff", 0.2), depth=6, shadow=4, width=2.6, edge=line)
        c.solid([(x1, y0), (x1 + 44, y0 - 42), (x1 + 44, y1 - 42), (x1, y1)], mix(face, "#101820", 0.16), depth=6, width=2.6, edge=line)
        c.solid([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], face, depth=10, width=2.6, edge=line)
        rng = Random(part)
        for k in range(1, 9):
            y = y0 + 25 * k
            c.line(smooth([(x0 + 4, y), (x0 + 80, y + rng.uniform(-5, 5)), (x0 + 170, y + rng.uniform(-5, 5)), (x1 - 4, y)]), 2.2, line, 0.55)
        if part == "brown_rot":                            # cracks into cubes
            for k in range(1, 4):
                c.line([(x0 + 64 * k + rng.uniform(-5, 5), y0 + 3), (x0 + 64 * k + rng.uniform(-5, 5), y1 - 3)], 6, "#2f170a")
            for k in range(1, 4):
                c.line([(x0 + 3, y0 + 57 * k), (x1 - 3, y0 + 57 * k + rng.uniform(-4, 4))], 6, "#2f170a")
        elif part == "white_rot":                          # pale strings coming apart
            for k in range(12):
                x, y = rng.uniform(x0 + 10, x1 - 90), rng.uniform(y0 + 16, y1 - 16)
                c.line(smooth([(x, y), (x + 38, y - 5), (x + 78, y + 3)], steps=4), 7, "#ffffff")
        elif part == "both_gone":
            for k in range(13):
                x, y = rng.uniform(x0 + 24, x1 - 24), rng.uniform(y0 + 22, y1 - 22)
                c.solid(blob(x, y, rng.uniform(11, 21), rng.uniform(9, 15), 0.2, k), "#4f3d28", depth=0, width=1.4)
        left, base, scale = px + 402, py + 318, 2.1
        c.text(px + 468, py + 34, "% left", 23, "#5b6876")
        for value in (0, 50, 100):
            y = base - scale * value
            c.line([(left, y), (px + 552, y)], 1.8, "#d5dbe2")
            c.text(left - 24, y, str(value), 18, "#5b6876")
        for k, (value, colour, name) in enumerate(((lignin, "#8a5a34", "Lignin"), (cellulose, "#5fa86a", "Cellulose"))):
            x = left + 40 + 76 * k
            c.solid(rounded(x - 25, base - scale * value, x + 25, base, 7), colour, depth=14, shadow=3, width=2.4)
            c.text(x - 6 + 6 * k, base + 25, name, 17, mix(colour, "#101820", 0.35))
        c.line([(left, base), (px + 552, base)], 3.5, INK)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q104: pigments of the algae --------------------------------------------

def make_algal_pigments(spec) -> Path:
    from otk.sets._support.thallus_diagrams import ALGAE
    c = Canvas(1200, 830)
    corners = _panels(c)
    chips = {"Chl a": "#4f9a5a", "Chl b": "#a3bf3a", "Chl c": "#3f9aa0", "Phycobilin": "#c0486a", "Carotenoid": "#f0a03a"}
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 300
        c.shape(rounded(px + 6, py + 6, px + 570, py + 300, 16), "#dff0f6", depth=0)
        if part == "green":
            for pts, tone in (([(0, 286), (-90, 240), (-176, 190), (-190, 110), (-120, 96), (-96, 40), (-20, 70), (10, 150)], 0), ([(0, 286), (70, 250), (170, 210), (196, 130), (130, 110), (110, 36),
                              (30, 50), (-10, 140)], 0.14)):
                c.solid(smooth([(cx + x, py + y) for x, y in pts], True), mix("#6fbf5a", "#ffffff", tone), depth=22, shadow=4, width=2.8, edge="#2f7a2a")
            for path in ([(0, 270), (-60, 190), (-110, 130)], [(0, 270), (70, 190), (110, 120)]):
                c.line(smooth([(cx + x, py + y) for x, y in path]), 3, "#2f7a2a", 0.6)
        elif part == "red":
            def branch(x, y, turn, size, wide):
                a = math.radians(turn)
                x2, y2 = x + size * math.cos(a), y - size * math.sin(a)
                c.line([(x, y), (x2, y2)], wide + 4, "#6a1a2c")
                if size > 18:
                    for bend in (-27, 24):
                        branch(x2, y2, turn + bend, size * 0.76, wide * 0.78)
                c.line([(x, y), (x2, y2)], wide, "#c9405a")
            for start, turn in ((-26, 116), (0, 90), (26, 62)):
                branch(cx + start, py + 290, turn, 72, 13)
        elif part == "diatom":
            c.solid(smooth([(cx - 206, py + 152), (cx - 120, py + 92), (cx, py + 72), (cx + 120, py + 92), (cx + 206, py + 152), (cx + 120, py + 212), (cx, py + 232), (cx - 120, py + 212)], True),
                    "#efe6c0", depth=36, shadow=6, width=5, edge="#7d6a24")
            for side in (-1, 1):
                c.solid(smooth([(cx - 150, py + 152 + side * 16), (cx - 60, py + 152 + side * 46), (cx + 60, py + 152 + side * 46), (cx + 150, py + 152 + side * 16), (cx, py + 152 + side * 20)], True),
                        "#c99a34", depth=12, width=2, edge="#7d5a10")
            for k in range(-11, 12):
                x = cx + 15.5 * k
                tall = 72 * (1 - (abs(x - cx) / 206) ** 1.7)
                for side in (-1, 1):
                    c.line([(x, py + 152 + side * 12), (x, py + 152 + side * tall)], 2.4, "#7d6a24", 0.75)
            c.line([(cx - 184, py + 152), (cx + 184, py + 152)], 4, "#7d6a24")
        else:
            c.line(smooth([(cx, py + 276), (cx - 8, py + 170), (cx + 10, py + 40)]), 17, "#5a3c10")
            c.tube(smooth([(cx, py + 276), (cx - 8, py + 170), (cx + 10, py + 40)]), 12, "#a8782a", depth=6)
            for k in range(5):
                side = -1 if k % 2 else 1
                y = py + 222 - 40 * k
                c.solid(smooth([(cx + side * 16, y), (cx + side * 80, y - 36), (cx + side * 200, y - 22), (cx + side * 236, y + 6), (cx + side * 150, y + 8), (cx + side * 70, y + 14)], True), "#b98a34",
                        depth=12, shadow=2, width=2.4, edge="#5a3c10")
                c.solid(ellipse(cx + side * 22, y - 2, 18, 14), "#d9ad54", depth=9, width=2.2, edge="#5a3c10")
            for dx in (-56, -30, 28, 58):
                c.line(smooth([(cx, py + 268), (cx + dx * 0.6, py + 276), (cx + dx, py + 296)]), 7, "#5a3c10")
        x = px + 24
        for name in ALGAE[part]:
            wide = 40 + 12.6 * len(name)
            c.solid(rounded(x, py + 318, x + wide, py + 366, 20), chips[name], depth=10, shadow=2, width=2.2)
            c.text(x + wide / 2, py + 342, name, 22, "#ffffff")
            x += wide + 12
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q105: the life of a liverwort ------------------------------------------

def make_liverwort_life(spec) -> Path:
    c = Canvas(1200, 830)
    green, dark = "#7fbf6a", "#2f6a2a"
    c.shape([(20, 726), (700, 726), (700, 806), (20, 806)], "#c9a77a", depth=0)
    for k in range(9):
        c.line(smooth([(110 + 62 * k, 690), (102 + 62 * k, 730), (116 + 62 * k, 772)], steps=5), 3, "#8a6a3a")
    c.solid(smooth([(50, 700), (76, 634), (170, 640), (220, 586), (330, 622), (420, 580), (510, 628), (620, 612), (664, 668), (640, 716), (480, 724), (300, 730), (130, 728)], True), green, depth=30,
            shadow=5, width=3, edge=dark)
    for path in ([(80, 690), (220, 676), (360, 680), (500, 676), (636, 666)], [(300, 680), (250, 630), (222, 604)], [(420, 680), (424, 632), (420, 600)]):
        c.line(smooth(path), 5, dark, 0.7)
    for k in range(22):
        c.shape(ellipse(104 + 25 * k, 706 - 12 * math.sin(k * 1.9), 4, 3), dark, depth=0)
    # The stalked umbrella with its fingers.
    c.line(smooth([(330, 654), (336, 480), (326, 300)]), 25, dark)
    c.tube(smooth([(330, 654), (336, 480), (326, 300)]), 19, "#a5d18f", depth=9)
    for k in range(7):
        dx = -180 + 60 * k
        c.solid(smooth([(326 + dx * 0.35 - 14, 216), (326 + dx * 0.8, 236), (326 + dx - 11, 306 - abs(dx) * 0.05), (326 + dx + 11, 310 - abs(dx) * 0.05), (326 + dx * 0.8 + 26, 250),
                        (326 + dx * 0.35 + 14, 216)], True), mix(green, "#101820", 0.08), depth=12, width=2.4, edge=dark)
    c.solid(smooth([(186, 236), (236, 184), (326, 164), (416, 184), (466, 236), (400, 246), (326, 250), (252, 246)], True), green, depth=26, shadow=3, width=2.8, edge=dark)
    for dx in (-60, 60):
        c.solid(ellipse(326 + dx, 268, 13, 18), "#e9c04a", depth=8, width=2, edge="#8a6410")
    # One capsule enlarged.
    c.line([(394, 256), (690, 150)], 2.4, "#7d8a99")
    c.line([(394, 284), (668, 462)], 2.4, "#7d8a99")
    c.solid(ellipse(820, 300, 226, 226), "#f4faee", depth=14, shadow=5, width=4, edge="#7d8a99")
    c.solid(smooth([(664, 146), (740, 112), (820, 96), (900, 112), (976, 146), (900, 166), (820, 172), (740, 166)], True), green, depth=14, width=2.4, edge=dark)
    c.solid(smooth([(782, 156), (820, 146), (858, 156), (850, 196), (836, 222), (804, 222), (790, 196)], True), "#d9a83a", depth=12, width=2.4, edge="#8a6410")
    c.solid(smooth([(820, 212), (890, 244), (916, 320), (884, 400), (858, 436), (782, 436), (756, 400), (724, 320), (750, 244)], True), "#e9c04a", depth=26, shadow=3, width=3, edge="#8a6410")
    c.solid(smooth([(820, 238), (872, 264), (892, 322), (864, 392), (836, 440), (804, 440), (776, 392), (748, 322), (768, 264)], True), "#fdf3cf", depth=0, width=2, edge="#8a6410")
    rng = Random(11)
    for k in range(26):
        a, r = 2.4 * k, 11.4 * math.sqrt(k + 0.5)
        c.solid(ellipse(820 + r * math.cos(a), 326 + 1.35 * r * math.sin(a), 8.5, 8.5), "#a8742a", depth=5, width=1.4)
    for x, y, turn in ((786, 290, 0.6), (850, 300, -0.5), (800, 372, -0.8), (846, 366, 0.7)):
        c.line([(x + t * 5 * math.cos(turn) - 4 * math.sin(t * 1.5) * math.sin(turn), y + t * 5 * math.sin(turn) + 4 * math.sin(t * 1.5) * math.cos(turn)) for t in range(-5, 6)], 4, "#8a4a2a")
    for k in range(17):                                    # falling spores
        x, y = 820 + rng.uniform(-90, 100), 566 + rng.uniform(0, 160)
        c.solid(ellipse(x, y, 12, 12), "#a8742a", depth=7, shadow=1, width=1.8)
    c.solid(ellipse(884, 640, 15, 15), "#a8742a", depth=8, shadow=1, width=2)
    tips = {"thallus": ((560, 652), (640, 770)), "umbrella": ((236, 200), (90, 130)), "capsule": ((902, 322), (1120, 300)), "spore": ((884, 640), (1080, 640))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    return c.save(spec.asset_id)
