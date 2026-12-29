"""The core of a root, a strip through a stem, a slice of leaf, and pipes in trouble.

Drawn with the illustration kit from ``otk.sets._support.strata_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, blob, ellipse, rounded, smooth
from .process_pictures import _letters, _panels


def _ring_of_cells(c: Canvas, x: float, y: float, r: float, size: float, tone: str, edge: str, squash: float = 1.0) -> None:
    n = int(2 * math.pi * r / (size * 2.02))
    for k in range(n):
        a = 2 * math.pi * k / n
        c.solid(ellipse(x + r * math.cos(a), y + r * math.sin(a), size * squash, size * squash), tone, depth=size * 0.35, width=2, edge=edge)


# ---- Q53: the core of a root ----------------------------------------------------------
def make_root_core(spec) -> Path:
    c = Canvas(1240, 900)
    c.solid(rounded(12, 12, 1228, 888, 30), "#f8f8f2", depth=0, width=2.2, edge="#c3ced9")
    x, y = 620, 450
    c.solid(ellipse(x, y, 412, 412), "#f3ead0", depth=26, shadow=6, width=4, edge="#8a7434")
    for r, size in ((392, 17), (352, 23), (303, 26)):
        _ring_of_cells(c, x, y, r, size, "#fbf5e0" if size > 17 else "#e6d29a", "#b9a05a")
    n = 34                                                 # endodermis with its strip
    for k in range(n):
        a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
        cell = [(x + r * math.cos(a), y + r * math.sin(a)) for r, a in ((239, a0), (239, (a0 + a1) / 2), (239, a1), (274, a1), (274, (a0 + a1) / 2), (274, a0))]
        c.solid(cell, "#f6c08a", depth=7, width=2.4, edge="#8a5a24")
        c.line([(x + 246 * math.cos(a0), y + 246 * math.sin(a0)), (x + 267 * math.cos(a0), y + 267 * math.sin(a0))], 8, "#c0282e")
    c.solid(ellipse(x, y, 236, 236), "#f0efd8", depth=0, width=2, edge="#8a7434")
    _ring_of_cells(c, x, y, 219, 15, "#bfe0a0", "#4f7a2a")
    arms = 4
    for k in range(arms):                                  # star of xylem
        a = 2 * math.pi * k / arms + math.pi / 4
        for r, size in ((178, 15), (146, 21), (104, 27), (54, 32)):
            c.solid(ellipse(x + r * math.cos(a), y + r * math.sin(a), size, size), "#f0a08a", depth=0, width=6.5, edge="#a5302a")
        b = a + math.pi / arms
        for j, (r, off) in enumerate(((172, -0.2), (172, 0), (172, 0.2), (138, -0.13), (138, 0.13), (108, 0))):
            c.solid(ellipse(x + r * math.cos(b + off), y + r * math.sin(b + off), 16, 16), "#8fb8e8", depth=5, width=2.6, edge="#1f4a7a")
    c.solid(ellipse(x, y, 27, 27), "#f0a08a", depth=0, width=6.5, edge="#a5302a")
    e = 2 * math.pi * 2.5 / n
    places = {"endodermis": ((x - 257 * math.cos(e), y - 257 * math.sin(e)), (120, 180)), "pericycle": ((x + 219 * math.cos(0.7), y + 219 * math.sin(0.7)), (1110, 760)),
              "xylem": ((x + 104 * math.cos(math.pi / 4), y - 104 * math.sin(math.pi / 4)), (1110, 150)), "phloem": ((x - 172, y), (110, 640))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q54: strip from pith to cork ----------------------------------------------------------
def make_stem_strip(spec) -> Path:
    c = Canvas(1240, 700)
    c.solid(rounded(12, 12, 1228, 688, 30), "#f7f8f4", depth=0, width=2.2, edge="#c3ced9")
    top, low = 130, 540
    c.solid(rounded(60, top - 8, 1180, low + 8, 12), "#eadfc4", depth=0, shadow=5, width=4, edge="#6a5424")
    for i in range(4):                                     # pith
        for j in range(7):
            x, y = 98 + 54 * i, top + 31 + 57 * j + (28 if i % 2 else 0)
            if y < low - 14:
                c.solid(ellipse(x, y, 27, 27), "#fdf8ea", depth=7, width=2.4, edge="#b9a05a")
    for i in range(9):                                     # wood: big pipes and small thick cells in rows
        for j in range(12):
            x, y = 300 + 36 * i, top + 18 + 34 * j
            c.solid(rounded(x - 16, y - 15, x + 16, y + 15, 6), "#f0c8a8", depth=0, width=4.4, edge="#a5482a")
    for x, y, r in ((354, 206, 32), (420, 330, 34), (360, 446, 31), (508, 220, 35), (556, 402, 33), (478, 486, 28)):
        c.solid(ellipse(x, y, r, r), "#fdeee4", depth=0, width=8, edge="#a5482a")
    for i in range(3):                                     # cambium: flat cells
        for j in range(12):
            c.solid(rounded(620 + 17 * i, top + 4 + 34 * j, 634 + 17 * i, top + 34 + 34 * j, 4), "#8fd07a", depth=4, width=2, edge="#2f6a24")
    for i in range(4):                                     # phloem: sieve cells with companions
        for j in range(8):
            x, y = 704 + 52 * i, top + 27 + 51 * j
            c.solid(rounded(x - 23, y - 22, x + 23, y + 22, 9), "#cfe0f6", depth=6, width=2.4, edge="#2f5a94")
            if (i + j) % 2 == 0:
                c.solid(rounded(x + 5, y + 4, x + 22, y + 21, 5), "#5f8fd0", depth=4, width=2, edge="#1f3f6a")
                c.solid(ellipse(x + 13.5, y + 12.5, 4.5, 4.5), "#2f2a5a", depth=0, width=1)
    for i in range(3):                                     # cortex
        for j in range(8):
            x, y = 908 + 47 * i, top + 26 + 51 * j
            c.solid(ellipse(x, y, 23, 24), "#e0efc4", depth=6, width=2.2, edge="#7a9a4a")
    for i in range(6):                                     # cork
        for j in range(10):
            x, y = 1036 + 25 * i, top + 2 + 41 * j
            c.solid(rounded(x, y, x + 23, y + 39, 3), "#c08a54" if i else "#d9b46a", depth=0, width=2.8, edge="#5a3414")
    c.text(120, 594, "centre", 27)
    c.text(1110, 594, "outside", 27)
    c.arrow([(520, 594), (720, 594)], 6, INK, 24)
    places = {"pith": ((178, 300), (150, 76)), "cambium": ((644, 300), (600, 76)), "phloem": ((756, 320), (800, 76)), "cork": ((1100, 300), (1060, 76))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q55: slice of a leaf --------------------------------------------------------------------
def make_leaf_slice(spec) -> Path:
    c = Canvas(1240, 860)
    c.solid(rounded(12, 12, 1228, 848, 30), "#f5f9f4", depth=0, width=2.2, edge="#c3ced9")
    c.solid(rounded(70, 130, 1170, 730, 16), "#eef8e6", depth=0, shadow=5, width=3, edge="#5a8a3a")
    c.solid(rounded(70, 122, 1170, 140, 7), "#f6efb0", depth=0, width=2, edge="#b9a84a")
    green = lambda x, y, r=7.5: c.solid(ellipse(x, y, r, r * 0.8), "#3f9a3a", depth=3, width=1.3, edge="#1f5a1c")
    for k in range(14):
        c.solid(rounded(72 + 78.4 * k, 141, 147 + 78.4 * k, 195, 13), "#f3f7dc", depth=8, width=2.6, edge="#8a9a4a")
    for k in range(22):                                    # palisade
        x = 74 + 49.8 * k
        c.solid(rounded(x, 199, x + 46, 375, 20), "#c9e89a", depth=11, width=2.6, edge="#4f8a2a")
        for j in range(6):
            for s in (-1, 1):
                green(x + 23 + s * 12, 224 + 25 * j)
    spots = [(124, 432, 44, 36), (222, 424, 48, 34), (330, 440, 46, 38), (438, 428, 42, 34), (806, 432, 46, 36), (912, 424, 46, 34), (1020, 440, 48, 38), (1118, 426, 42, 34),
             (142, 522, 50, 34), (262, 520, 42, 40), (376, 530, 48, 34), (850, 526, 46, 36), (966, 520, 44, 40), (1088, 526, 52, 34),
             (118, 606, 42, 34), (222, 612, 46, 32), (420, 614, 46, 32), (524, 618, 42, 30), (716, 618, 46, 30), (820, 612, 44, 34), (1012, 610, 44, 32), (1120, 606, 40, 34)]
    for k, (x, y, rx, ry) in enumerate(spots):             # spongy cells
        c.solid(blob(x, y, rx, ry, 0.14, k), "#d3edaa", depth=11, width=2.6, edge="#4f8a2a")
        for j in range(5):
            a = 1.257 * j + k
            green(x + rx * 0.56 * math.cos(a), y + ry * 0.54 * math.sin(a))
    c.solid(ellipse(624, 482, 132, 104), "#f6eed0", depth=0, width=3, edge="#8a9a4a")
    for k in range(22):                                    # vein
        a = 2 * math.pi * k / 22
        c.solid(ellipse(624 + 122 * math.cos(a), 482 + 95 * math.sin(a), 16, 15), "#e6f0b8", depth=5, width=2.2, edge="#7a8a3a")
    for x, y, r in ((560, 452, 19), (600, 440, 23), (648, 438, 23), (690, 452, 19), (580, 484, 15), (624, 482, 18), (668, 484, 15)):
        c.solid(ellipse(x, y, r, r), "#fbd2c4", depth=0, width=8, edge="#c02a34")
    for x, y in ((568, 526), (596, 518), (624, 524), (652, 518), (680, 526), (590, 546), (624, 552), (658, 546)):
        c.solid(ellipse(x, y, 13, 12), "#b8d4f0", depth=4, width=2.2, edge="#2f5a94")
    x = 72.0
    pores = (320, 912)
    while x < 1168:                                        # lower skin with two pores
        near = next((p for p in pores if p - 78 <= x < p + 78), None)
        if near is not None:
            x = near + 78
            continue
        end = min([x + 76, 1168] + [p - 78 for p in pores if p - 78 > x])
        c.solid(rounded(x + 1, 662, end - 1, 716, 13), "#f3f7dc", depth=8, width=2.6, edge="#8a9a4a")
        x = end
    c.solid(rounded(70, 717, 1170, 733, 7), "#f6efb0", depth=0, width=2, edge="#b9a84a")
    for p in pores:
        c.solid([(p - 15, 654), (p + 15, 654), (p + 15, 740), (p - 15, 740)], "#f5f9f4", depth=0, width=0.4, edge="#f5f9f4")
        for s in (-1, 1):
            c.solid(smooth([(p + s * 74, 664), (p + s * 30, 658), (p + s * 13, 690), (p + s * 30, 720), (p + s * 74, 714)], True), "#a8d870", depth=12, width=3, edge="#2f6a1c")
            for dx, dy in ((34, 676), (34, 702), (56, 689)):
                green(p + s * dx, dy, 7)
    places = {"palisade": ((298, 290), (190, 72)), "spongy": ((1020, 446), (1120, 72)), "vein": ((648, 438), (640, 72)), "guard": ((366, 690), (480, 792))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q60: pipes in trouble -------------------------------------------------------------------------
def make_pipe_troubles(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7f9fa")
    blue = "#2f7fd0"
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 317
        if part == "bubble":
            c.solid(rounded(cx - 72, py + 34, cx + 72, py + 374, 6), "#bfe0f6", depth=0, shadow=4, width=15, edge="#a5502a")
            for k in range(8):
                y = py + 58 + 41 * k
                for s in (-1, 1):
                    c.line([(cx + s * 70, y), (cx + s * 50, y + 6)], 11, "#d9804a")
            c.solid(smooth([(cx, py + 104), (cx + 52, py + 136), (cx + 56, py + 206), (cx + 46, py + 264), (cx, py + 288), (cx - 46, py + 264), (cx - 56, py + 206), (cx - 52, py + 136)], True), "#ffffff", depth=16, shadow=2, width=3.6, edge="#5a84a0")
            c.line(smooth([(cx - 32, py + 156), (cx - 36, py + 196), (cx - 28, py + 236)]), 6, "#dceaf2")
            c.arrow([(cx, py + 360), (cx, py + 308)], 9, blue, 28)
            c.line([(cx - 36, py + 298), (cx + 36, py + 298)], 8, "#c0202a")
        elif part == "detour":
            for s in (-1, 1):
                x = cx + s * 62
                c.solid([(x - 48, py + 72), (x, py + 32), (x + 48, py + 72), (x + 48, py + 336), (x, py + 376), (x - 48, py + 336)], "#bfe0f6", depth=0, shadow=3, width=12, edge="#a5502a")
            for y in (108, 156, 252, 300):                 # paired pits in the shared wall
                c.solid(rounded(cx - 19, py + y - 11, cx + 19, py + y + 11, 4), "#bfe0f6", depth=0, width=0.6, edge="#bfe0f6")
                for s in (-1, 1):
                    c.line([(cx - 19, py + y + s * 13), (cx + 19, py + y + s * 13)], 5, "#7a3414")
            c.solid(ellipse(cx - 62, py + 192, 35, 62), "#ffffff", depth=14, width=3.4, edge="#5a84a0")
            c.arrow(smooth([(cx - 62, py + 346), (cx - 62, py + 312), (cx - 28, py + 300), (cx + 28, py + 300), (cx + 62, py + 274), (cx + 62, py + 160)]), 9, blue, 28)
            c.arrow(smooth([(cx + 62, py + 146), (cx + 34, py + 110), (cx - 26, py + 108), (cx - 62, py + 86), (cx - 62, py + 60)]), 9, blue, 26)
        else:
            c.solid(rounded(cx - 96, py + 34, cx + 40, py + 374, 10), "#f8efd0", depth=13, shadow=4, width=6, edge="#7a8a3a")
            c.solid(rounded(cx + 46, py + 104, cx + 112, py + 304, 10), "#dcedbe", depth=11, shadow=3, width=5, edge="#7a8a3a")
            c.solid(ellipse(cx + 79, py + 196, 19, 38), "#a07ac0", depth=10, width=2.4, edge="#4a2f6a")
            for x, y in ((66, 136), (92, 152), (68, 262), (92, 276)):
                c.solid(ellipse(cx + x, py + y, 10, 6), "#e0843a", depth=3, width=1.6, edge="#6a340a")
            for k in range(7):                             # plate with holes
                c.solid(rounded(cx - 96 + 20.4 * k, py + 196, cx - 84 + 20.4 * k, py + 214, 3), "#a5b45a", depth=0, width=2, edge="#5a6a1a")
            sugar = ((-70, 78), (-30, 104), (12, 74), (-54, 140), (0, 150), (-26, 60), (-68, 252), (-20, 268), (14, 244), (-48, 306), (4, 320), (-72, 340))
            for x, y in sugar if part == "sieve" else sugar[:6] + ((-78, 168), (-44, 172), (-12, 118), (14, 116), (-80, 108), (16, 172)):
                a = [(cx + x + 9 * math.cos(math.radians(60 * k)), py + y + 9 * math.sin(math.radians(60 * k))) for k in range(6)]
                c.solid(a, "#f0b42a", depth=3, width=1.8, edge="#7a5a0a")
            if part == "sieve":
                for x in (-58, 2):
                    c.arrow([(cx + x, py + 170), (cx + x, py + 246)], 7, "#c0703a", 22)
            else:
                for k in range(6):
                    c.solid(ellipse(cx - 78 + 20.4 * k, py + 205, 11, 19), "#e88ab0", depth=5, width=2, edge="#7a2450")
                for k in range(5):
                    c.line(smooth([(cx - 88 + 26 * k, py + 184), (cx - 76 + 26 * k, py + 176), (cx - 66 + 26 * k, py + 188)]), 4, "#7a2450")
                c.solid([(cx - 104, py + 292), (cx - 60, py + 318), (cx - 104, py + 340)], "#f7f9fa", depth=0, width=0.6, edge="#f7f9fa")
                c.line([(cx - 101, py + 291), (cx - 60, py + 318), (cx - 101, py + 341)], 5, "#7a2414")
    _letters(c, corners)
    return c.save(spec.asset_id)
