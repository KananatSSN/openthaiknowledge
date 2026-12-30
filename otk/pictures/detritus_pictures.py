"""Feeding on the dead or the living, partners, barriers to a snail, learning and chromosomes.

Drawn with the illustration kit from ``otk.sets._support.detritus_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.detritus_diagrams import LEARNINGS, MIXES

from .illustration import INK, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

GREEN, LEAF_EDGE = "#6ab04a", "#235a1f"


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _leaf(c, x, y, a, long, wide, tone=GREEN, edge=LEAF_EDGE):
    c.solid(place(smooth([(0, 0), (long * 0.36, -wide), (long, 0), (long * 0.36, wide)], True), x, y, a), tone, depth=wide * 0.4, shadow=1, width=2.6, edge=edge)
    c.line(place([(4, 0), (long * 0.9, 0)], x, y, a), 2.4, mix(tone, "#ffffff", 0.5))


# ---- Q76: who eats what ----------------------------------------------------------------------
def make_detritus_eaters(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f8f2")
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 318
        if part == "worm":
            c.solid(rounded(px + 74, py + 190, px + 562, py + 368, 14), "#8a6440", depth=0, width=2.4, edge="#4a2f18")
            for k in range(26):
                c.solid(ellipse(px + 92 + (k * 89) % 452, py + 214 + (k * 47) % 142, 5, 4), "#6a4a2a", depth=0, width=0.8, edge="#6a4a2a")
            for x, y, a, tone in ((120, 176, 8, "#b8803a"), (236, 170, -14, "#a5622a"), (420, 176, 12, "#c8963a"), (500, 170, 190, "#a5622a"), (330, 150, 24, "#b8803a")):
                _leaf(c, px + x, py + y, a, 92, 21, tone, "#5a3410")
            body = smooth([(px + 316, py + 158), (px + 306, py + 216), (px + 340, py + 268), (px + 420, py + 290), (px + 470, py + 330)])
            c.line(body, 37, "#7a2f34")
            c.line(body, 30, "#d98a84")
            for k in range(2, len(body) - 1, 2):
                (x0, y0), (x1, y1) = body[k - 1], body[k + 1]
                size = math.hypot(x1 - x0, y1 - y0) or 1
                u, v = (y1 - y0) / size, -(x1 - x0) / size
                c.line([(body[k][0] - 14 * u, body[k][1] - 14 * v), (body[k][0] + 14 * u, body[k][1] + 14 * v)], 2.4, "#a5504e")
        elif part == "mushroom":
            c.solid(rounded(px + 78, py + 236, px + 556, py + 344, 50), "#8a6440", depth=24, shadow=5, width=3.2, edge="#3a2210")
            for y in (262, 288, 314):
                c.line(smooth([(px + 120, py + y), (px + 260, py + y + 7), (px + 400, py + y - 5), (px + 500, py + y + 3)]), 3, "#5a3a1c")
            c.solid(ellipse(px + 520, py + 290, 33, 52), "#e0bc88", depth=6, width=3, edge="#3a2210")
            for r in (0.7, 0.4):
                ring = ellipse(px + 520, py + 290, 33 * r, 52 * r)
                c.line([*ring, ring[0]], 2.6, "#a5743a")
            for x, k in ((190, 1.05), (300, 0.75), (392, 0.95)):
                gx, gy = px + x, py + 244
                c.solid(smooth([(gx - 13 * k, gy), (gx - 10 * k, gy - 72 * k), (gx + 10 * k, gy - 72 * k), (gx + 13 * k, gy)], True, 6), "#f6ead4", depth=6, width=2.8, edge="#8a6a40")
                c.solid(smooth([(gx - 62 * k, gy - 66 * k), (gx - 44 * k, gy - 116 * k), (gx, gy - 136 * k), (gx + 44 * k, gy - 116 * k), (gx + 62 * k, gy - 66 * k), (gx, gy - 58 * k)], True, 7), "#d9703a", depth=15, shadow=3, width=3, edge="#6a2a0a")
                for w in (-26, 0, 28):
                    c.line(smooth([(gx + w * 0.4, gy + 4), (gx + w, gy + 28), (gx + w * 1.7, gy + 52)]), 2.6, "#f6ead4")
        elif part == "caterpillar":
            c.line(smooth([(px + 78, py + 320), (px + 260, py + 306), (px + 556, py + 330)]), 15, "#5a3a18")
            leaf = smooth([(px + 118, py + 314), (px + 160, py + 176), (px + 300, py + 92), (px + 470, py + 92), (px + 548, py + 128), (px + 500, py + 236), (px + 380, py + 306), (px + 230, py + 330)], True)
            c.solid(leaf, GREEN, depth=16, shadow=4, width=3.2, edge=LEAF_EDGE)
            c.line(smooth([(px + 124, py + 312), (px + 320, py + 222), (px + 530, py + 134)]), 5, "#a8d890")
            for x, y, r in ((524, 154, 31), (506, 196, 27), (478, 230, 27), (444, 262, 25)):
                c.solid(ellipse(px + x + 10, py + y + 4, r, r), "#f8f8f2", depth=0, width=0.6, edge="#f8f8f2")
            for k in range(8):
                x, y = px + 214 + 33 * k, py + 212 - 9 * k - 15 * math.sin(k * 0.95)
                c.line([(x - 5, y + 20), (x - 7, y + 35)], 6, "#4a5a14")
                c.solid(ellipse(x, y, 25, 25), "#d8d84a" if k % 2 else "#c0c838", depth=10, shadow=1, width=2.8, edge="#4a5a14")
                c.solid(ellipse(x, y - 4, 5, 5), "#d9582a", depth=1, width=1.2)
            c.solid(ellipse(px + 474, py + 146, 27, 27), "#c8642a", depth=10, shadow=1, width=3, edge="#5a2408")
            c.solid(ellipse(px + 484, py + 140, 5, 5), INK, depth=0, width=0.8)
            for d in (-9, 9):
                c.line(smooth([(px + 474 + d, py + 122), (px + 476 + d * 1.6, py + 106), (px + 484 + d * 2, py + 100)]), 3, "#5a2408")
        else:
            tone, edge = "#8a5a34", "#3a2210"
            for s in (-1, 1):
                wing = [(cx + s * 26, py + 142), (cx + s * 104, py + 78), (cx + s * 212, py + 70), (cx + s * 240, py + 112), (cx + s * 208, py + 134), (cx + s * 202, py + 166), (cx + s * 164, py + 166), (cx + s * 146, py + 196), (cx + s * 108, py + 188), (cx + s * 34, py + 218)]
                c.solid(smooth(wing, True, 7), tone, depth=16, shadow=4, width=3, edge=edge)
                for a, b, d, e in ((120, 98, 206, 112), (108, 122, 184, 142), (92, 144, 140, 172)):
                    c.line([(cx + s * a, py + b), (cx + s * d, py + e)], 4, "#c8986a")
            c.solid([(cx - 21, py + 226), (cx - 46, py + 296), (cx, py + 284), (cx + 46, py + 296), (cx + 21, py + 226)], "#a56a3a", depth=8, width=3, edge=edge)
            c.solid(smooth([(cx, py + 98), (cx + 36, py + 144), (cx + 30, py + 222), (cx, py + 250), (cx - 30, py + 222), (cx - 36, py + 144)], True), "#e8d0a8", depth=16, shadow=2, width=3.2, edge=edge)
            for a, b in ((-12, 172), (12, 178), (-9, 200), (11, 206), (0, 188)):
                c.line([(cx + a, py + b), (cx + a, py + b + 11)], 4, tone)
            c.solid(ellipse(cx, py + 98, 29, 29), tone, depth=10, width=3, edge=edge)
            for s in (-1, 1):
                c.solid(ellipse(cx + 12 * s, py + 94, 6.4, 6.4), "#f6d23a", depth=0, width=1.8)
                c.solid(ellipse(cx + 12 * s, py + 94, 2.6, 2.6), INK, depth=0, width=0.6)
            c.solid([(cx - 7, py + 104), (cx + 7, py + 104), (cx, py + 122)], "#f0b83a", depth=2, width=2, edge="#7a4a08")
            for s in (-1, 1):
                c.line([(cx + 15 * s, py + 240), (cx + 17 * s, py + 306)], 8, "#e8a82a")
            c.solid(smooth([(cx - 58, py + 330), (cx - 30, py + 304), (cx + 26, py + 304), (cx + 60, py + 322), (cx + 50, py + 344), (cx - 36, py + 348)], True), "#a8a49a", depth=11, shadow=2, width=2.8, edge="#4a463e")
            c.solid(ellipse(cx - 62, py + 334, 19, 15), "#a8a49a", depth=6, width=2.6, edge="#4a463e")
            c.solid(ellipse(cx - 52, py + 319, 9, 9), "#d8b8b0", depth=2, width=2, edge="#4a463e")
            c.solid(ellipse(cx - 69, py + 331, 3, 3), INK, depth=0, width=0.6)
            c.line(smooth([(cx + 56, py + 334), (cx + 92, py + 344), (cx + 124, py + 326)]), 4, "#8a6a62")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q77: two living things together ----------------------------------------------------------------
def make_forest_partners(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f5f9f4")
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 318
        if part == "bee":
            fx, fy = px + 236, py + 190
            c.line(smooth([(fx, fy + 50), (fx + 10, fy + 110), (fx - 4, fy + 180)]), 11, "#2f5a1a")
            _leaf(c, fx, fy + 146, 24, 112, 27)
            for k in range(9):
                c.solid(place(smooth([(28, 0), (66, -29), (112, -14), (118, 0), (112, 14), (66, 29)], True), fx, fy, 40 * k), "#f07aa0", depth=9, shadow=2, width=2.6, edge="#8a1f44")
            c.solid(ellipse(fx, fy, 44, 44), "#f6c83a", depth=12, width=3, edge="#7a5208")
            for k in range(16):
                t, r = k * 2.4, 9.4 * math.sqrt(k)
                c.solid(ellipse(fx + r * math.cos(t), fy + r * math.sin(t), 4.4, 4.4), "#c8781a", depth=1, width=1)
            bx, by = px + 412, py + 156
            for a in (-62, -24):
                c.solid(place(ellipse(46, 0, 48, 21), bx + 4, by - 16, a), "#e4f0fa", depth=5, shadow=1, width=2.4, edge="#5a7a94")
            c.solid(ellipse(bx + 34, by + 10, 62, 35, 16), "#f0b42a", depth=17, shadow=3, width=3, edge="#3a2408")
            for d in (10, 36, 62):
                c.line([(bx + d + 10, by - 22 + d * 0.28), (bx + d - 4, by + 36 + d * 0.28)], 11, "#2a1a0a")
            c.solid(ellipse(bx - 34, by - 6, 27, 25), "#4a3010", depth=9, width=2.8, edge="#1a0f04")
            c.solid(ellipse(bx - 42, by - 10, 7, 9), "#0f0a04", depth=0, width=1)
            for d in (0, 13):
                c.line(smooth([(bx - 46, by - 26 + d * 0.2), (bx - 68 + d, by - 46), (bx - 84 + d, by - 40)]), 3.4, "#1a0f04")
            for a, b in ((4, 46), (17, 54), (-7, 54), (8, 60)):
                c.solid(ellipse(bx + a, by + b, 7, 7), "#f6e05a", depth=2, width=1.6, edge="#8a6a08")
        elif part == "orchid":
            c.solid([(cx - 104, py + 22), (cx - 14, py + 22), (cx - 4, py + 372), (cx - 122, py + 372)], "#8a6440", depth=21, shadow=5, width=3.2, edge="#3a2210")
            for k in range(8):
                x = cx - 98 + 12 * k
                c.line(smooth([(x, py + 34), (x + 5, py + 150), (x - 4, py + 260), (x + 2, py + 362)]), 3, "#5a3a1c")
            for a, b in ((-90, 60), (-104, 40), (-60, 74), (-30, 66)):
                c.line(smooth([(cx - 14, py + 236), (cx + a * 0.6, py + 236 + b * 0.5), (cx + a, py + 236 + b)]), 7, "#e6ece0")
            for a, long in ((-34, 146), (4, 150), (30, 124), (-64, 110)):
                _leaf(c, cx - 8, py + 236, a, long, 19)
            spray = smooth([(cx - 6, py + 226), (cx + 60, py + 134), (cx + 130, py + 92), (cx + 206, py + 106)])
            c.line(spray, 6, "#4a7a2a")
            for x, y, k in ((78, 120, 1), (142, 92, 1.05), (204, 108, 0.9)):
                for a in (-90, -18, 54, 126, 198):
                    c.solid(place(smooth([(2, 0), (16, -11), (33, 0), (16, 11)], True), cx + x, py + y, a, k), "#c87ad0", depth=5, shadow=1, width=2.2, edge="#5a1f6a")
                c.solid(ellipse(cx + x, py + y + 5, 8, 9), "#f6d23a", depth=2, width=1.8, edge="#7a4a08")
        elif part == "dodder":
            stem = [(cx, py + 370), (cx + 4, py + 200), (cx - 2, py + 40)]
            c.line(smooth(stem), 25, LEAF_EDGE)
            c.line(smooth(stem), 18, "#8fb86a")
            for x, y, a, tone in ((4, 84, -30, "#c8c86a"), (0, 118, 208, "#b8c05a"), (6, 236, -20, "#d0c870"), (0, 268, 200, "#c0b85a")):
                _leaf(c, cx + x, py + y, a, 132, 33, tone, "#6a6a1a")
            for k in range(9):
                y = py + 340 - 32 * k
                coil = smooth([(cx - 21, y + 7), (cx, y - 2), (cx + 23, y - 15)])
                c.line(coil, 13, "#8a4a08")
                c.line(coil, 8, "#f0982a")
                c.solid(ellipse(cx + (17 if k % 2 else -14), y - (10 if k % 2 else -3), 6, 6), "#b0401a", depth=2, width=1.6, edge="#5a1a04")
            for path in ([(cx + 22, py + 70), (cx + 60, py + 40), (cx + 100, py + 54), (cx + 128, py + 30)], [(cx - 20, py + 350), (cx - 70, py + 340), (cx - 104, py + 362)]):
                c.line(smooth(path), 11, "#8a4a08")
                c.line(smooth(path), 6.4, "#f0982a")
            for x, y in ((60, 196), (-54, 164)):
                for d in ((0, 0), (12, -5), (5, 11)):
                    c.solid(ellipse(cx + x * 0.62 + d[0], py + y + d[1], 8, 8), "#fff6e6", depth=3, width=1.8, edge="#a5743a")
        else:
            c.solid([(cx - 124, py + 246), (cx + 124, py + 246), (cx + 94, py + 368), (cx - 94, py + 368)], "#c86a3a", depth=17, shadow=5, width=3.4, edge="#5a2408")
            c.solid(rounded(cx - 136, py + 226, cx + 136, py + 256, 8), "#d97a4a", depth=8, width=3.2, edge="#5a2408")
            for k, x in enumerate((-96, -62, -30, 0, 32, 64, 98)):
                tall = (96, 124, 82, 132, 90, 116, 84)[k]
                c.line(smooth([(cx + x, py + 228), (cx + x * 1.1, py + 228 - tall * 0.5), (cx + x * 1.24, py + 228 - tall)]), 5, "#7a8a2a")
                for s in (-1, 1):
                    _leaf(c, cx + x * 1.14, py + 228 - tall * 0.62, -28 if s > 0 else 208, 35, 7, "#b8c84a", "#6a7a1a")
                    _leaf(c, cx + x * 1.24, py + 230 - tall, -52 if s > 0 else 232, 30, 7, "#c8cc5a", "#6a7a1a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q78: what keeps a snail out ------------------------------------------------------------------------
def make_snail_barriers(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f3f9fb")

    def snail(x, y, k=1.0, way=1):
        c.solid(smooth([(x - 62 * k * way, y + 24 * k), (x + 16 * k * way, y + 10 * k), (x + 50 * k * way, y - 4 * k), (x + 70 * k * way, y + 10 * k), (x + 56 * k * way, y + 28 * k)], True), "#8a7a4a", depth=6, shadow=1, width=2.6, edge="#3a3014")
        for d in (50, 62):
            c.line([(x + d * k * way, y), (x + (d + 10) * k * way, y - 25 * k)], 3.4, "#3a3014")
        c.solid(ellipse(x, y - 13 * k, 43 * k, 40 * k), "#c89a3a", depth=15 * k, shadow=2, width=3, edge="#4a3008")
        spiral = [(x + (35 - 0.045 * a) * k * math.cos(math.radians(a * way + 40)), y - 13 * k + (32 - 0.041 * a) * k * math.sin(math.radians(a * way + 40))) for a in range(0, 720, 15)]
        c.line(spiral, 4.4 * k, "#5a3a0a")
    for part, (px, py) in zip(spec.parts, corners):
        left, right = px + 74, px + 562
        if part == "sea":
            c.solid([(left, py + 226), (right, py + 226), (right, py + 368), (left, py + 368)], "#3f8ac8", depth=0, width=2.4, edge="#1f5a8a")
            for y in (250, 286, 322):
                c.line(smooth([(px + 200 + 22 * k, py + y + (6 if k % 2 else -6)) for k in range(12)]), 4, "#8ac0e8")
            for s, x in ((-1, left), (1, right)):
                c.solid([(x, py + 178), (x - s * 118, py + 190), (x - s * 148, py + 246), (x - s * 118, py + 368), (x, py + 368)], "#c8a868", depth=11, width=3, edge="#6a4a1a")
                for d in (22, 44, 66):
                    c.line(smooth([(x - s * d, py + 184), (x - s * d - 5, py + 156), (x - s * (d + 8), py + 134)]), 6, "#4a9a3a")
            snail(px + 152, py + 164, 0.72)
            path = smooth([(px + 214, py + 140), (px + 318, py + 84), (px + 424, py + 140)])
            c.arrow(path, 7, INK, 25)
            for s in (-1, 1):
                c.line([(px + 318 - 23, py + 100 - 23 * s), (px + 318 + 23, py + 100 + 23 * s)], 9, "#c0302a")
        else:
            c.solid([(left, py + 252), (right, py + 252), (right, py + 368), (left, py + 368)], "#8ac8e0" if part != "frost" else "#6aa8d0", depth=0, width=2.4, edge="#3f7fa0")
            c.solid([(left, py + 344), (right, py + 344), (right, py + 370), (left, py + 370)], "#a5845a", depth=0, width=2, edge="#6a4a1a")
        if part in ("stork", "frost"):
            for x in (94, 118, 520, 544):
                c.line(smooth([(px + x, py + 344), (px + x + 6, py + 266), (px + x - 4, py + 204)]), 7, "#4a9a3a" if part == "stork" else "#8a9a6a")
        if part == "stork":
            for x in (300, 330):
                c.line([(px + x, py + 218), (px + x + 4, py + 344)], 6, "#c86a5a")
            c.solid([(px + 208, py + 150), (px + 150, py + 176), (px + 162, py + 200), (px + 226, py + 206)], "#2a2f38", depth=5, width=2.6, edge="#0f1218")
            c.solid(ellipse(px + 296, py + 172, 100, 55, 8), "#f4f4f2", depth=22, shadow=4, width=3.2, edge="#5a626a")
            c.solid(smooth([(px + 206, py + 156), (px + 296, py + 146), (px + 352, py + 176), (px + 286, py + 210), (px + 196, py + 192)], True), "#d8dce0", depth=8, width=2.6, edge="#5a626a")
            neck = smooth([(px + 372, py + 160), (px + 420, py + 124), (px + 412, py + 84), (px + 444, py + 66)])
            c.line(neck, 27, "#5a626a")
            c.line(neck, 20, "#f4f4f2")
            c.solid(ellipse(px + 448, py + 72, 23, 20), "#f4f4f2", depth=7, width=2.8, edge="#5a626a")
            c.solid(ellipse(px + 454, py + 68, 4, 4), INK, depth=0, width=0.8)
            c.solid(smooth([(px + 462, py + 62), (px + 508, py + 106), (px + 520, py + 158), (px + 496, py + 118), (px + 460, py + 78)], True, 6), "#c8a878", depth=4, width=2.4, edge="#5a4420")
            c.solid(smooth([(px + 456, py + 82), (px + 478, py + 124), (px + 508, py + 160), (px + 482, py + 142), (px + 450, py + 90)], True, 6), "#b89868", depth=3, width=2.4, edge="#5a4420")
            snail(px + 500, py + 184, 0.52)
        elif part == "frost":
            c.solid([(left, py + 238), (right, py + 238), (right, py + 270), (left, py + 270)], "#eaf6fc", depth=5, width=2.6, edge="#7ab0cc")
            for x in (170, 300, 430):
                c.line([(px + x, py + 240), (px + x + 14, py + 254), (px + x + 4, py + 268)], 2.6, "#7ab0cc")
            for x, y, r in ((180, 92, 31), (300, 146, 25), (418, 88, 31), (500, 160, 23), (130, 176, 20)):
                for j in range(3):
                    u, v = math.cos(math.radians(60 * j + 30)), math.sin(math.radians(60 * j + 30))
                    c.line([(px + x - r * u, py + y - r * v), (px + x + r * u, py + y + r * v)], 5, "#5a9ac8")
                    for s in (-1, 1):
                        t = math.atan2(s * v, s * u)
                        q = (px + x + s * r * 0.6 * u, py + y + s * r * 0.6 * v)
                        for w in (-0.7, 0.7):
                            c.line([q, (q[0] + 0.32 * r * math.cos(t + w), q[1] + 0.32 * r * math.sin(t + w))], 3.6, "#5a9ac8")
            snail(px + 318, py + 326, 0.66)
        elif part == "bare":
            snail(px + 236, py + 312, 0.92)
            for x, y, r in ((430, 338, 25), (478, 342, 19), (112, 344, 17), (388, 346, 14)):
                c.solid(blob(px + x, py + y, r, r * 0.7, 0.1, x), "#a8a49a", depth=7, width=2.4, edge="#5a564e")
            for k in range(12):
                t = math.tau * k / 12
                c.line([(px + 470 + 34 * math.cos(t), py + 92 + 34 * math.sin(t)), (px + 470 + 48 * math.cos(t), py + 92 + 48 * math.sin(t))], 4, "#e8a020")
            c.solid(ellipse(px + 470, py + 92, 27, 27), "#fbd040", depth=7, width=2.6, edge="#b87a08")
            c.solid(ellipse(px + 196, py + 132, 84, 54), "#ffffff", depth=5, shadow=3, width=2.8, edge="#5a6672")
            for a, b, r in ((226, 200, 9), (232, 222, 6)):
                c.solid(ellipse(px + a, py + b, r, r), "#ffffff", depth=2, width=2.2, edge="#5a6672")
            _leaf(c, px + 156, py + 140, -10, 86, 22)
            for s in (-1, 1):
                c.line([(px + 196 - 34, py + 132 - 30 * s), (px + 196 + 34, py + 132 + 30 * s)], 7, "#c0302a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q79: practice and what it changes ------------------------------------------------------------------------
def make_four_learnings(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fcfbf8")
    tones = {"fade": "#8a5ac0", "pair": "#d9582a", "maze": "#2f7ab8", "reflex": "#3f8a4a"}
    for part, (px, py) in zip(spec.parts, corners):
        name, first, last = LEARNINGS[part]
        left, right, base = px + 126, px + 548, py + 336
        y = lambda v: base - 2.36 * v
        c.text(px + 326, py + 42, name, 26, tones[part])
        for v in (50, 100):
            c.line([(left, y(v)), (right, y(v))], 1.8, "#e6e4de")
        for v in (0, 50, 100):
            c.text(px + 92, y(v), str(v), 23)
        for k in range(10):
            level = last + (first - last) * math.exp(-k / 2.5) if part != "reflex" else first + 2.4 * math.sin(k * 2)
            if part == "pair":
                level = last / (1 + math.exp(-(k - 3.6) / 0.95)) + first * math.exp(-k)
            if part == "maze":
                level += 5 * math.sin(k * 2.6) * math.exp(-k / 6)
            x = left + 14 + 40 * k
            c.solid([(x, y(level)), (x + 28, y(level)), (x + 28, base), (x, base)], tones[part], depth=6, width=2.2, edge=_dark(tones[part]))
        c.arrow([(left, base + 2), (left, py + 66)], 4, INK, 16)
        c.line([(left - 2, base), (right, base)], 4, INK)
    c.text(280, 857, "up: % of the most seen", 25)
    c.text(860, 857, "across: tries 1 to 10", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q80: chromosomes from two parents ----------------------------------------------------------------------------
def make_mixing_or_not(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#f8f8fb")
    tones = {"m": "#d9484a", "p": "#3f7fd0"}

    def chromosome(x, y, long, tone):
        c.solid(rounded(x - 14, y - long, x + 14, y + long, 14), tone, depth=8, shadow=2, width=2.8, edge=_dark(tone))
        c.solid(ellipse(x, y - long * 0.24, 16, 7), mix(tone, "#1c2430", 0.35), depth=2, width=2, edge=_dark(tone))
    for part, (px, py) in zip(spec.parts, corners):
        long, short = MIXES[part]
        cx, cy = px + 318, py + 206
        size = 158 if part == "body" else 134
        c.solid(ellipse(cx, cy, size * 1.12, size), "#f6e6c8", depth=16, shadow=5, width=3.2, edge="#8a6a3a")
        c.solid(ellipse(cx, cy, size * 0.93, size * 0.82), "#fdfaf2", depth=5, width=2.6, edge="#a58a5a")
        everything = [(74, tones[k]) for k in long] + [(41, tones[k]) for k in short]
        gap = 56
        start = cx - gap * (len(everything) - 1) / 2
        for k, (half, tone) in enumerate(everything):
            chromosome(start + gap * k, cy, half, tone)
    for x, tone, name in ((250, tones["m"], "from the mother"), (700, tones["p"], "from the father")):
        c.solid(rounded(x, 846, x + 64, 868, 11), tone, depth=5, width=2.2, edge=_dark(tone))
        c.text(x + 190, 857, name, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)
