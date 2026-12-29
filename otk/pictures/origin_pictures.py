"""Halved flowers, a germinating grain, what fruits are made of, plant generations and a brain.

Drawn with the illustration kit from ``otk.sets._support.origin_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

GREEN, GREEN_EDGE = "#8cc26e", "#2f6a2a"


# ---- Q26: halved flowers ----------------------------------------------------
def make_flower_halves(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7faf4")

    def petal(x, y, angle, long, wide, tone, edge):
        shape = [(0, 0), *smooth([(0, 0), (long * 0.35, -wide), (long * 0.78, -wide * 0.8), (long, 0)])[1:], *smooth([(long, 0), (long * 0.78, wide * 0.8), (long * 0.35, wide), (0, 0)])[1:-1]]
        c.solid(place(shape, x, y, angle), tone, depth=10, shadow=1, width=2.4, edge=edge)
        c.line(place([(long * 0.1, 0), (long * 0.8, 0)], x, y, angle), 1.6, mix(tone, edge, 0.4))

    def stamen(x, y, angle, long, tone="#f0b92a"):
        tip = place([(long, 0)], x, y, angle)[0]
        c.line([(x, y), tip], 4, "#b9a56a")
        c.solid(place(ellipse(0, 0, 13, 6), *tip, angle), tone, depth=4, width=1.8, edge="#8a6414")

    def stalk(x, y0, y1):
        c.line([(x, y0), (x, y1)], 21, GREEN_EDGE)
        c.tube([(x, y0), (x, y1)], 15, GREEN, depth=6)
    for part, (px, py) in zip(spec.parts, corners):
        cx = px + 306
        if part == "champak":                              # many pistils up a raised axis
            stalk(cx, py + 300, py + 382)
            for a, long in ((-165, 196), (-15, 196), (-143, 200), (-37, 200), (-122, 194), (-58, 194)):
                petal(cx, py + 304, a, long, 25, "#fff6dc", "#a5905a")
            for s in (-1, 1):
                for k in range(4):
                    stamen(cx + s * 13, py + 296 - 10 * k, (-28 - 9 * k) if s > 0 else (208 + 9 * k), 58)
            c.solid([(cx - 21, py + 312), (cx - 14, py + 170), (cx, py + 152), (cx + 14, py + 170), (cx + 21, py + 312)], "#cfe0a0", depth=9, width=2.6, edge=GREEN_EDGE)
            for k in range(9):
                s = 1 if k % 2 else -1
                x, y = cx + s * (16 - 0.5 * k), py + 246 - 11 * k
                if k == 8:
                    x, y, s = cx, py + 146, 0
                c.solid(ellipse(x + s * 8, y, 12, 9), GREEN, depth=5, width=2, edge=GREEN_EDGE)
                c.solid(ellipse(x + s * 8, y, 4, 3.4), "#fff6dc", depth=0, width=1.2, edge=GREEN_EDGE)
        elif part == "lotus":                              # pistils sunk in a flat-topped receptacle
            stalk(cx, py + 310, py + 382)
            for a, long in ((-172, 210), (-8, 210), (-155, 224), (-25, 224), (-136, 226), (-44, 226)):
                petal(cx, py + 308, a, long, 40, "#f7b8cf", "#a53a6a")
            for s in (-1, 1):
                for k in range(5):
                    stamen(cx + s * 26, py + 306 - 5 * k, (-26 - 8 * k) if s > 0 else (206 + 8 * k), 84)
            c.solid([(cx - 26, py + 318), (cx - 76, py + 178), (cx + 76, py + 178), (cx + 26, py + 318)], "#d8e08a", depth=12, shadow=2, width=3, edge="#6a7a24")
            for k in range(7):
                x = cx - 60 + 20 * k
                c.solid(ellipse(x, py + 194, 8.2, 14), GREEN, depth=5, width=2, edge=GREEN_EDGE)
                c.solid(ellipse(x, py + 197, 3, 4.6), "#fff6dc", depth=0, width=1.1, edge=GREEN_EDGE)
                c.line([(x, py + 181), (x, py + 171)], 5, "#c9a02a")
        elif part == "crinum":                             # ovary below a long tube
            stalk(cx, py + 356, py + 384)
            for a in (-168, -12, -146, -34):
                petal(cx, py + 184, a, 214, 17, "#fdf3f8", "#a55a8a")
            for a in (-128, -108, -72, -52):
                stamen(cx, py + 186, a, 122, "#d9822a")
            c.solid([(cx - 21, py + 180), (cx + 21, py + 180), (cx + 15, py + 290), (cx - 15, py + 290)], "#f3dcea", depth=7, width=2.6, edge="#a55a8a")
            c.line([(cx, py + 312), (cx, py + 66)], 6, "#6a8f3a")
            c.solid(ellipse(cx, py + 62, 10, 8), "#c9dc7a", depth=4, width=2, edge=GREEN_EDGE)
            c.solid(smooth([(cx - 17, py + 286), (cx + 17, py + 286), (cx + 42, py + 326), (cx + 21, py + 364), (cx - 21, py + 364), (cx - 42, py + 326)], True), GREEN, depth=15, shadow=2, width=3, edge=GREEN_EDGE)
            c.solid(ellipse(cx, py + 326, 25, 25), "#e6f2c8", depth=0, width=1.8, edge=GREEN_EDGE)
            for s in (-1, 1):
                for y in (-10, 10):
                    c.solid(ellipse(cx + s * 11, py + 326 + y, 7, 6.4), "#ffffff", depth=3, width=1.6, edge=GREEN_EDGE)
        else:                                              # male flower: stamens, no pistil
            stalk(cx, py + 304, py + 382)
            for a in (-160, -125, -55, -20):
                petal(cx, py + 292, a, 196, 40, "#e8505a", "#7a1420")
            for a in (-168, -12):
                petal(cx, py + 304, a, 66, 14, GREEN, GREEN_EDGE)
            for a, long in ((-116, 108), (-104, 142), (-90, 164), (-76, 142), (-64, 108)):
                stamen(cx, py + 292, a, long)
            c.solid(ellipse(cx, py + 298, 32, 14), GREEN, depth=8, width=2.6, edge=GREEN_EDGE)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q27: a germinating grain -----------------------------------------------
def make_grain_signals(spec) -> Path:
    c = Canvas(1240, 860)
    c.solid(rounded(12, 12, 1228, 848, 30), "#f7f2e6", depth=0, width=2.2, edge="#c3ced9")
    husk = smooth([(330, 420), (372, 246), (560, 146), (780, 158), (930, 270), (966, 430), (900, 600), (740, 692), (540, 690), (388, 598)], True)
    c.solid(husk, "#c99a4a", depth=30, shadow=7, width=3.6, edge="#6a4414")

    def shrink(points, share, cx=650, cy=424):
        return [(cx + (x - cx) * share, cy + (y - cy) * share) for x, y in points]
    c.solid(shrink(husk, 0.945), "#8fb0d8", depth=0, width=2.6, edge="#3a5a8a")
    ring = shrink(husk, 0.905)
    for k in range(0, len(ring), 4):                       # aleurone cells
        x, y = ring[k]
        c.line([(650 + (x - 650) * 0.965, 424 + (y - 424) * 0.965), (650 + (x - 650) * 1.04, 424 + (y - 424) * 1.04)], 2, "#3a5a8a")
    c.solid(shrink(husk, 0.868), "#fffaf0", depth=10, width=2.6, edge="#3a5a8a")
    for k in range(110):                                    # starch grains
        x, y = 566 + 340 * ((k * 0.7549) % 1), 226 + 396 * ((k * 0.5698 + 0.1) % 1)
        worded = (abs(x - 806) < 84 and abs(y - 252) < 34) or (abs(x - 646) < 76 and 448 < y < 540) or (x < 612 and y < 290)
        if not worded and ((x - 690) / 218) ** 2 + ((y - 424) / 206) ** 2 < 0.95:
            c.solid(ellipse(x, y, 13, 10, 40 * (k % 4)), "#f3e6c4", depth=5, width=1.4, edge="#c9b07a")
    c.solid(smooth([(470, 238), (540, 300), (560, 424), (540, 556), (470, 628), (500, 540), (512, 424), (500, 310)], True), "#f2cf5a", depth=12, width=3, edge="#8a6414")
    c.solid(smooth([(452, 270), (488, 340), (498, 430), (484, 520), (446, 600), (398, 540), (372, 426), (396, 320)], True), "#c9dc8a", depth=18, width=3, edge="#4a6a20")
    c.solid(smooth([(436, 306), (458, 350), (452, 408), (424, 408), (414, 352)], True), "#8cc26e", depth=10, width=2.4, edge="#2f6a2a")
    c.solid(smooth([(424, 440), (454, 440), (456, 500), (438, 560), (418, 502)], True), "#f7ecd0", depth=10, width=2.4, edge="#8a6a34")
    c.line([(439, 404), (439, 444)], 11, "#6a8f3a")
    c.arrow(smooth([(500, 270), (560, 214), (640, 196)]), 8, "#8a3fb0", 24)
    c.text(566, 262, "GA", 30, "#8a3fb0")
    for x0, y0, x1, y1 in ((740, 204, 734, 296), (868, 330, 790, 356), (866, 540, 790, 500)):
        c.arrow([(x0, y0), (x1, y1)], 8, "#c0392b", 24)
    c.text(800, 252, "amylase", 24, "#c0392b")
    c.arrow([(690, 470), (580, 470)], 8, "#2f7f8a", 24)
    c.text(650, 508, "sugar", 28, "#2f7f8a")
    places = {"aleurone": ((924, 338), (1112, 240)), "endosperm": ((742, 420), (1112, 440)), "embryo": ((396, 430), (150, 430)), "scutellum": ((520, 566), (300, 752))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q28: what the eaten part was -------------------------------------------
def make_edible_origins(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fbf9f3")
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 206
        if part == "mango":
            c.line(smooth([(cx + 120, cy - 108), (cx + 142, cy - 142), (cx + 170, cy - 158)]), 12, "#6a4a2a")
            skin = smooth([(cx + 118, cy - 116), (cx + 176, cy - 40), (cx + 150, cy + 70), (cx + 30, cy + 142), (cx - 110, cy + 132), (cx - 182, cy + 50), (cx - 150, cy - 42), (cx - 20, cy - 104)], True)
            c.solid(skin, "#6fa04a", depth=22, shadow=5, width=3.4, edge="#35581c")
            c.solid([(cx + (x - cx) * 0.94, cy + 6 + (y - cy - 6) * 0.93) for x, y in skin], "#fbbf3a", depth=18, width=2.4, edge="#c07a14")
            stone = smooth([(cx + 66, cy - 40), (cx + 84, cy + 10), (cx + 30, cy + 66), (cx - 74, cy + 72), (cx - 112, cy + 32), (cx - 80, cy - 14), (cx + 6, cy - 46)], True)
            c.solid(stone, "#d9b98a", depth=12, width=3.4, edge="#7a5524")
            c.solid([(cx - 12 + (x - cx + 12) * 0.74, cy + 14 + (y - cy - 14) * 0.66) for x, y in stone], "#fbf2dc", depth=10, width=2.4, edge="#a5803a")
        elif part == "longan":
            c.line([(cx, cy - 154), (cx, cy - 184)], 12, "#6a4a2a")
            c.solid(ellipse(cx, cy, 158, 156), "#c9a05a", depth=20, shadow=5, width=3.4, edge="#6a4a1c")
            c.solid(ellipse(cx, cy, 147, 145), "#fffdf6", depth=0, width=2.2, edge="#a5803a")
            c.solid(ellipse(cx, cy + 4, 136, 134), "#e6eef0", depth=26, width=2.2, edge="#9ab0b8")
            c.solid(ellipse(cx, cy + 6, 76, 76), "#4a2a1c", depth=16, width=3)
            c.solid(ellipse(cx, cy + 6, 62, 62), "#fbf2dc", depth=10, width=2, edge="#a5803a")
            c.solid([(cx - 26, cy - 62), (cx + 26, cy - 62), (cx + 13, cy - 138), (cx - 13, cy - 138)], "#d9c9a0", depth=5, width=2.2, edge="#8a6a34")
        elif part == "strawberry":
            flesh = smooth([(cx, cy - 122), (cx + 110, cy - 124), (cx + 156, cy - 50), (cx + 100, cy + 78), (cx, cy + 162), (cx - 100, cy + 78), (cx - 156, cy - 50), (cx - 110, cy - 124)], True)
            c.solid(flesh, "#e0323a", depth=22, shadow=5, width=3.4, edge="#7a1014")
            c.solid([(cx + (x - cx) * 0.86, cy + (y - cy) * 0.87) for x, y in flesh], "#f79a92", depth=14, width=2, edge="#d9564a")
            c.solid([(cx + (x - cx) * 0.42, cy - 8 + (y - cy) * 0.6) for x, y in flesh], "#fdeae4", depth=8, width=1.8, edge="#f0b0a5")
            for k in range(4, len(flesh), 7):              # little dry fruits outside
                x, y = flesh[k]
                if y > cy - 100:
                    a = math.degrees(math.atan2(y - cy, x - cx))
                    c.line([(cx + (x - cx) * 0.94, cy + (y - cy) * 0.94), (cx + (x - cx) * 0.5, cy + (y - cy) * 0.6)], 2, "#fdeae4")
                    c.solid(place(ellipse(0, 0, 12, 7), cx + (x - cx) * 0.985, cy + (y - cy) * 0.985, a), "#f0cf5a", depth=4, width=2, edge="#7a5a14")
            for a in (-172, -140, -40, -8, -105, -75):
                c.solid(place([(0, 0), (34, -13), (80, 0), (34, 13)], cx, cy - 124, a + (12 if a > -90 else -12) * 0), GREEN, depth=6, width=2.4, edge=GREEN_EDGE)
            c.line([(cx, cy - 126), (cx + 6, cy - 176)], 12, GREEN_EDGE)
        else:
            c.solid(ellipse(cx, cy, 214, 164), "#7a9f4a", depth=18, shadow=5, width=3.4, edge="#35581c")
            c.solid(ellipse(cx, cy, 201, 151), "#cfa56a", depth=12, width=2.2, edge="#7a5524")
            for k in range(40):
                a = k * math.pi / 20
                c.line([(cx + 134 * math.cos(a), cy + 110 * math.sin(a)), (cx + 192 * math.cos(a + 0.05), cy + 143 * math.sin(a + 0.05))], 2, "#a57a3f")
            c.solid(ellipse(cx, cy, 128, 106), "#4a2a1c", depth=8, width=3)
            c.solid(ellipse(cx, cy, 116, 95), "#ffffff", depth=12, width=2, edge="#b9a58a")
            c.solid(ellipse(cx, cy, 88, 68), "#dcebee", depth=0, width=2, edge="#9ab0b8")
            c.solid(rounded(cx - 109, cy - 12, cx - 82, cy + 12, 8), "#f0cf5a", depth=5, width=2, edge="#8a6414")
        tip = {"mango": (cx + 116, cy + 10), "longan": (cx + 106, cy + 10), "strawberry": (cx + 88, cy - 30), "coconut": (cx + 102, cy + 4)}[part]
        c.arrow([(px + 556, py + 206 if part != "coconut" else py + 40), tip], 8, "#1f5fa8", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q29: two generations ---------------------------------------------------
def make_generation_pairs(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c)
    one, two = "#fdeccb", "#d9e8f7"

    def frond(x, y, lean, long, tone=GREEN):
        axis = smooth([(x, y), (x + lean * 0.35, y - long * 0.55), (x + lean, y - long)])
        c.line(axis, 7, GREEN_EDGE)
        n = len(axis)
        for k in range(3, n - 1, 3):
            px_, py_ = axis[k]
            size = 0.95 * math.sin(math.pi * (0.16 + 0.8 * k / n))
            for s in (-1, 1):
                c.solid(place([(0, 0), (16, -7), (40, 0), (16, 7)], px_, py_, (lean * 0.25) + (-22 if s > 0 else 202), size), tone, depth=3, width=1.6, edge=GREEN_EDGE)
    for part, (px, py) in zip(spec.parts, corners):
        for x0, tone, words in ((px + 74, two, "2n"), (px + 324, one, "n")):
            c.solid(rounded(x0, py + 22, x0 + 240, py + 372, 18), tone, depth=0, width=2, edge="#b9c4cf")
            c.text(x0 + 206, py + 50, words, 32, "#4a5a69")
        ax, bx = px + 194, px + 444
        if part == "moss":
            for x, tall in ((bx - 58, 150), (bx, 190), (bx + 58, 140)):
                c.line([(x, py + 344), (x, py + 344 - tall)], 6, GREEN_EDGE)
                for k in range(int(tall / 15)):
                    for s in (-1, 1):
                        c.solid(place([(0, 0), (12, -7), (36, 0), (12, 7)], x, py + 336 - 15 * k, -34 if s > 0 else 214), "#8cc26e", depth=3, width=1.5, edge=GREEN_EDGE)
            c.line([(bx - 100, py + 346), (bx + 100, py + 346)], 6, "#8a6446")
            c.line(smooth([(ax, py + 330), (ax, py + 240), (ax + 8, py + 178)]), 7, "#8a4a24")
            c.solid(ellipse(ax + 14, py + 158, 17, 27, 22), "#b9793a", depth=10, width=2.6, edge="#5a2a14")
            c.solid(place([(-9, 0), (9, 0), (0, -24)], ax + 25, py + 134, 22), "#8a4a24", depth=4, width=2, edge="#5a2a14")
        elif part == "fern":
            for lean, long in ((-82, 180), (-34, 236), (30, 244), (84, 186)):
                frond(ax, py + 336, lean, long)
            c.solid(smooth([(ax - 70, py + 338), (ax, py + 326), (ax + 70, py + 338), (ax, py + 356)], True), "#8a6446", depth=8, width=2.4, edge="#4a3020")
            c.solid(smooth([(bx, py + 262), (bx - 16, py + 234), (bx - 46, py + 238), (bx - 52, py + 272), (bx - 26, py + 306), (bx, py + 316), (bx + 26, py + 306), (bx + 52, py + 272), (bx + 46, py + 238), (bx + 16, py + 234)], True), "#9fd07a", depth=8, shadow=2, width=2.6, edge=GREEN_EDGE)
            for k in range(6):
                x = bx - 20 + 8 * k
                c.line(smooth([(x, py + 308), (x + (k - 2.5) * 3, py + 326), (x + (k - 2.5) * 5, py + 346)]), 2.6, "#a58a5a")
        elif part == "pine":
            c.solid([(ax - 14, py + 350), (ax + 14, py + 350), (ax + 9, py + 270), (ax - 9, py + 270)], "#8a6446", depth=6, width=2.4, edge="#4a3020")
            for k, half in enumerate((104, 84, 64, 42)):
                y = py + 296 - 52 * k
                c.solid([(ax, y - 86), (ax + half, y), (ax + half * 0.45, y - 8), (ax, y + 5), (ax - half * 0.45, y - 8), (ax - half, y)], "#4f8f5a", depth=12, shadow=1, width=2.6, edge="#1f4a2a")
            c.solid(place(smooth([(-98, 10), (-40, -28), (50, -34), (98, -8), (90, 26), (0, 36)], True), bx, py + 300, -8), "#a5784a", depth=14, width=2.8, edge="#4a2f14")
            c.solid(ellipse(bx - 6, py + 220, 74, 58), "#f2dcae", depth=10, width=2.8, edge="#8a6424")
            c.solid(ellipse(bx - 6, py + 222, 54, 41), "#fdf3d8", depth=8, width=2, edge="#a5803a")
            for x in (-22, 14):
                c.solid(ellipse(bx - 6 + x, py + 210, 12, 15), "#f0a03a", depth=5, width=2, edge="#8a4a14")
        else:
            c.line([(ax, py + 352), (ax, py + 164)], 9, GREEN_EDGE)
            for y, s in ((300, -1), (264, 1), (222, -1)):
                c.solid(place(smooth([(0, 0), (36, -20), (84, 0), (36, 20)], True), ax, py + y, -24 if s > 0 else 204), GREEN, depth=7, width=2.4, edge=GREEN_EDGE)
            for k in range(6):
                a = 60 * k - 90
                c.solid(place(ellipse(34, 0, 28, 17), ax, py + 140, a), "#f2a0bc", depth=8, width=2.2, edge="#a53a6a")
            c.solid(ellipse(ax, py + 140, 17, 17), "#f5c93a", depth=7, width=2, edge="#8a6414")
            c.solid(ellipse(bx, py + 226, 74, 116), "#e6f2c8", depth=8, width=2.8, edge="#5a7a2a")
            c.solid(ellipse(bx, py + 226, 50, 92), "#fffdf4", depth=0, width=2.2, edge="#8a9f4a")
            for x, y, tone in ((-18, 66, "#f0a03a"), (0, 58, "#d0483a"), (18, 66, "#f0a03a"), (-20, -66, "#8ab4d8"), (0, -72, "#8ab4d8"), (20, -66, "#8ab4d8"), (-9, 0, "#8a5fc0"), (9, 0, "#8a5fc0")):
                c.solid(ellipse(bx + x, py + 226 + y, 11, 12), tone, depth=5, width=1.8)
    c.text(600, 857, "each stage drawn at its own scale", 25, "#4a5a69")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q30: relay stations in the brain ---------------------------------------
def _brain(c: Canvas) -> None:
    """A brain cut down the middle, facing left, on a 1240 x 900 canvas."""
    c.solid(rounded(12, 12, 1228, 888, 30), "#f5f7fa", depth=0, width=2.2, edge="#c3ced9")
    pink, edge = "#f3c4bd", "#8a4a4a"
    c.solid(smooth([(260, 500), (222, 380), (268, 236), (400, 128), (580, 88), (770, 104), (930, 190), (1010, 320), (1002, 450), (930, 520), (800, 520), (640, 540), (420, 560), (330, 560)], True), pink, depth=46, shadow=7, width=3.6, edge=edge)
    for pts in ([(300, 400), (350, 350), (330, 280), (400, 250)], [(420, 170), (440, 230), (520, 220), (510, 150)], [(600, 100), (590, 170), (660, 200), (700, 140)],
                [(790, 130), (770, 200), (840, 230), (880, 200)], [(960, 270), (890, 290), (880, 350), (950, 370)], [(990, 430), (900, 420), (860, 460)], [(280, 480), (350, 470), (380, 520)],
                [(450, 290), (560, 240), (700, 236), (820, 290)]):
        c.line(smooth(pts), 5, "#c98a84")
    c.solid(smooth([(440, 446), (440, 350), (540, 292), (690, 290), (800, 340), (812, 424), (776, 420), (750, 366), (670, 336), (550, 342), (492, 382), (484, 446)], True), "#fdf3ea", depth=13, width=3, edge="#a5847a")
    c.solid(smooth([(500, 440), (520, 380), (590, 356), (690, 362), (750, 420), (740, 480), (640, 510), (540, 500)], True), "#e8a8a0", depth=10, width=2.6, edge=edge)
    # brainstem down to the cord
    c.solid([*smooth([(636, 478), (612, 560), (596, 630), (640, 700), (664, 770), (676, 874)]), *smooth([(764, 874), (752, 770), (760, 690), (772, 600), (768, 530), (752, 470)])], "#e9d3b4", depth=24, width=3.2, edge="#8a6a44")
    c.solid(smooth([(596, 600), (640, 572), (700, 584), (716, 640), (684, 692), (620, 690), (586, 648)], True), "#dfbf94", depth=22, width=2.8, edge="#8a6a44")
    c.solid([*smooth([(634, 480), (618, 528), (606, 574)]), *smooth([(700, 580), (768, 566), (776, 520), (752, 474)])], "#7fb8a0", depth=14, width=2.8, edge="#2a6a54")
    c.solid(smooth([(790, 600), (830, 540), (930, 536), (1000, 590), (1004, 680), (930, 742), (830, 730), (786, 668)], True), "#d9a0b8", depth=30, shadow=4, width=3.4, edge="#7a3a5a")
    for a in (-52, -28, -4, 20, 44):
        tip = (800 + 180 * math.cos(math.radians(a)), 642 + 92 * math.sin(math.radians(a)))
        c.line(smooth([(800, 642), (870, 642 + 30 * math.sin(math.radians(a))), tip]), 5, "#fdf3ea")
    c.solid(ellipse(636, 430, 80, 48, -6), "#f0c25a", depth=24, width=3, edge="#8a6414")
    c.solid(smooth([(520, 478), (560, 466), (610, 486), (606, 530), (560, 556), (526, 530)], True), "#8fa8dc", depth=15, width=2.8, edge="#3a4f8a")
    c.line([(552, 550), (540, 590)], 10, "#3a4f8a")
    c.solid(ellipse(536, 606, 24, 19), "#d98a5a", depth=10, width=2.6, edge="#7a3a14")


def make_brain_hubs(spec) -> Path:
    c = Canvas(1240, 900)
    _brain(c)
    places = {"thalamus": ((650, 424), (620, 44)), "hypothalamus": ((560, 508), (250, 690)), "midbrain": ((700, 526), (1130, 470)), "cerebellum": ((910, 650), (1130, 740))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)
