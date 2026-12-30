"""The plant life cycle, an ovule, four fruits, plant hormones and plant movements.

Drawn with the illustration kit from ``otk.sets._support.carpel_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

LEAF, LEAF_EDGE = "#6ab04a", "#245a14"


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def leaf(c, x, y, far, wide, turn, tone=LEAF, edge=LEAF_EDGE):
    c.solid(place(smooth([(0, 0), (far * 0.3, -wide / 2), (far * 0.7, -wide * 0.36), (far, 0), (far * 0.7, wide * 0.36), (far * 0.3, wide / 2)], True), x, y, turn), tone, depth=5, shadow=1, width=2.4, edge=edge)
    c.line(place([(far * 0.04, 0), (far * 0.92, 0)], x, y, turn), 2.2, edge)


def stem(c, points, wide=9, tone=LEAF):
    c.line(points, wide + 5, LEAF_EDGE)
    c.line(points, wide, tone)


def pot(c, x, y, k=1.0):
    """A clay pot whose soil line is at (x, y)."""
    c.solid([(x - 58 * k, y + 8 * k), (x + 58 * k, y + 8 * k), (x + 42 * k, y + 78 * k), (x - 42 * k, y + 78 * k)], "#d07a4a", depth=9, shadow=3, width=3, edge="#6a2c10")
    c.solid(rounded(x - 66 * k, y - 8 * k, x + 66 * k, y + 14 * k, 6), "#e08e5c", depth=5, width=3, edge="#6a2c10")
    c.solid(ellipse(x, y - 7 * k, 56 * k, 7 * k), "#6a4a34", depth=2, width=2, edge="#3a2410")


# ---- Q51: round the life cycle --------------------------------------------------------------------------------
def make_round_the_plant_life_cycle(spec) -> Path:
    c = Canvas(1200, 900)
    c.solid(rounded(30, 30, 1170, 870, 24), "#fbfaf5", depth=0, width=2.4, edge="#d8d0b8")
    c.solid(rounded(48, 48, 588, 852, 20), "#eaf4e2", depth=0, width=0.01, edge="#eaf4e2")
    c.solid(rounded(612, 48, 1152, 852, 20), "#fdf4dc", depth=0, width=0.01, edge="#fdf4dc")
    c.text(150, 84, "two sets (2n)", 25)
    c.text(1056, 84, "one set (n)", 25)
    # sporophyte: a fern
    x, y = 210, 480
    c.line([(x - 60, y + 6), (x + 60, y + 6)], 22, "#5a3a1c")
    c.line([(x - 60, y + 6), (x + 60, y + 6)], 15, "#a8743c")
    for t in (-150, -118, -90, -62, -30):
        far = 190 if t == -90 else 172 if abs(t + 90) < 40 else 140
        tip = (x + far * math.cos(math.radians(t)), y + far * math.sin(math.radians(t)))
        c.line([(x, y), tip], 5, LEAF_EDGE)
        for j in range(2, 10):
            a, b = x + (tip[0] - x) * j / 10, y + (tip[1] - y) * j / 10
            for s in (-1, 1):
                leaf(c, a, b, 36 * (1.12 - j / 11), 13, t + s * 68)
    for a in (-44, -16, 14, 42):
        c.line(smooth([(x + a, y + 14), (x + a - 5, y + 36), (x + a + 4, y + 56)]), 3.4, "#8a5a34")
    c.text(x, y + 92, "sporophyte", 27)
    # spores
    for a, b in ((566, 190), (600, 166), (634, 192), (600, 214)):
        c.solid(ellipse(a, b, 17, 17), "#c88a3a", depth=6, shadow=2, width=2.6, edge="#5a3410")
    c.text(600, 256, "spores", 27)
    # gametophyte: a heart-shaped prothallus
    x, y = 990, 420
    c.solid(smooth([(x, y - 46), (x + 50, y - 90), (x + 102, y - 58), (x + 98, y + 10), (x + 46, y + 66), (x, y + 84), (x - 46, y + 66), (x - 98, y + 10), (x - 102, y - 58), (x - 50, y - 90)], True), "#8ac860", depth=12, shadow=4, width=3.2, edge=LEAF_EDGE)
    for a, b in ((-12, -14), (12, -14), (0, -30)):
        c.solid(ellipse(x + a, y + b, 8, 8), "#f8d040", depth=3, width=2, edge="#8a6a10")
    for a, b in ((-28, 34), (-6, 42), (18, 38), (34, 26)):
        c.solid(ellipse(x + a, y + b, 7, 7), "#7ab0e8", depth=3, width=2, edge="#1c4a7a")
    for a in (-22, 0, 22):
        c.line(smooth([(x + a, y + 72), (x + a - 4, y + 90), (x + a + 5, y + 108)]), 3, "#8a5a34")
    c.text(x, y + 138, "gametophyte", 27)
    # sex cells and zygote
    c.solid(ellipse(760, 640, 28, 28), "#f8d040", depth=9, shadow=3, width=3, edge="#8a6a10")
    c.text(836, 612, "egg", 25)
    for a, b in ((752, 742),):
        c.solid(smooth([(a + 30, b), (a + 10, b - 13), (a - 18, b - 7), (a - 24, b), (a - 18, b + 7), (a + 10, b + 13)], True), "#7ab0e8", depth=5, shadow=2, width=2.6, edge="#1c4a7a")
        for k in (-1, 0, 1):
            c.line(smooth([(a + 22, b + 6 * k), (a + 44, b + 15 * k + 5), (a + 66, b + 13 * k - 5)]), 2.8, "#1c4a7a")
    c.text(790, 784, "sperm", 25)
    c.solid(ellipse(440, 690, 37, 37), "#a8d878", depth=11, shadow=3, width=3.2, edge=LEAF_EDGE)
    c.solid(ellipse(440, 690, 14, 14), "#6a4a9a", depth=4, width=2, edge="#2c1850")
    c.text(440, 752, "zygote", 27)
    arrow = "#3a4a60"
    c.arrow(smooth([(290, 262), (400, 200), (528, 184)]), 9, arrow, 28)
    c.arrow(smooth([(672, 184), (820, 210), (940, 304)]), 9, arrow, 28)
    c.arrow(smooth([(988, 582), (960, 660), (870, 690)]), 9, arrow, 28)
    for b in (640, 734):
        c.line(smooth([(712, b), (670, (b + 690) / 2 + (b - 687) * 0.18), (640, 690)]), 9, arrow)
    c.arrow([(642, 690), (496, 690)], 9, arrow, 28)
    c.arrow(smooth([(388, 676), (300, 650), (240, 598)]), 9, arrow, 28)
    tips = {"halve": ((410, 196), (390, 118)), "sprout": ((822, 212), (850, 126)), "make": ((956, 658), (1050, 730)), "join": ((570, 690), (560, 590))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q52: an ovule as the tube arrives ----------------------------------------------------------------------------
def make_ovule_as_the_tube_arrives(spec) -> Path:
    c = Canvas(1200, 930)
    c.solid(rounded(30, 30, 1170, 900, 24), "#fdf8f4", depth=0, width=2.4, edge="#dcc8b8")
    # whole pistil, for place
    x = 210
    c.solid(smooth([(x, 780), (x - 86, 730), (x - 104, 630), (x - 62, 520), (x - 19, 440), (x - 17, 250), (x + 17, 250), (x + 19, 440), (x + 62, 520), (x + 104, 630), (x + 86, 730)], True), "#8ac860", depth=17, shadow=4, width=3.6, edge=LEAF_EDGE)
    c.solid(smooth([(x - 60, 240), (x - 34, 212), (x, 204), (x + 34, 212), (x + 60, 240), (x + 28, 264), (x - 28, 264)], True), "#c8dc6a", depth=8, width=3, edge="#5a6a14")
    c.solid(ellipse(x, 636, 66, 82), "#eef8dc", depth=6, width=2.6, edge="#4a8a2a")
    c.solid(ellipse(x, 636, 38, 52), "#f8dca8", depth=8, width=2.8, edge="#8a5a20")
    c.line(smooth([(x + 4, 196), (x, 300), (x + 3, 460), (x + 48, 566), (x + 34, 690), (x + 4, 694)]), 7, "#8a5a10")
    c.line(smooth([(x + 4, 196), (x, 300), (x + 3, 460), (x + 48, 566), (x + 34, 690), (x + 4, 694)]), 3.6, "#f8d868")
    c.solid(ellipse(x + 6, 190, 19, 17), "#f0b830", depth=6, shadow=1, width=2.6, edge="#7a4a08")
    c.line([(x + 36, 606), (612, 116)], 2.6, "#7a8694")
    c.line([(x + 32, 666), (548, 744)], 2.6, "#7a8694")
    # the ovule, opened; its gate is at the bottom
    x, y = 720, 450
    c.solid(smooth([(x - 66, y + 352), (x - 190, y + 270), (x - 262, y + 60), (x - 226, y - 190), (x - 110, y - 326), (x, y - 354), (x + 110, y - 326), (x + 226, y - 190), (x + 262, y + 60), (x + 190, y + 270), (x + 66, y + 352), (x + 22, y + 330), (x, y + 300), (x - 22, y + 330)], True), "#d8904a", depth=18, shadow=6, width=3.8, edge="#5a2c08")
    c.solid(smooth([(x, y + 296), (x - 120, y + 232), (x - 206, y + 50), (x - 180, y - 160), (x - 86, y - 272), (x, y - 296), (x + 86, y - 272), (x + 180, y - 160), (x + 206, y + 50), (x + 120, y + 232)], True), "#fbe8c0", depth=6, width=2.8, edge="#8a5a20")
    c.solid(smooth([(x, y + 262), (x - 78, y + 206), (x - 130, y + 40), (x - 110, y - 140), (x, y - 232), (x + 110, y - 140), (x + 130, y + 40), (x + 78, y + 206)], True), "#fffdf4", depth=10, width=3.2, edge="#6a5a8a")
    for a, b in ((-40, -170), (0, -188), (40, -170)):
        c.solid(ellipse(x + a, y + b, 23, 21), "#c8dcf0", depth=6, width=2.6, edge="#3a5a80")
        c.solid(ellipse(x + a, y + b, 8, 8), "#5a7aa8", depth=2, width=1.6, edge="#1c3050")
    for a in (-24, 24):
        c.solid(ellipse(x + a, y - 16, 23, 23), "#a88ad8", depth=8, width=2.8, edge="#3a2070")
        c.solid(ellipse(x + a + 4, y - 20, 7, 7), "#5a3a98", depth=2, width=1.4, edge="#2c1850")
    for s in (-1, 1):
        c.solid(smooth([(x + s * 30, y + 214), (x + s * 66, y + 188), (x + s * 72, y + 130), (x + s * 48, y + 112), (x + s * 28, y + 142)], True), "#f0d0b8", depth=6, width=2.6, edge="#8a5030")
        c.solid(ellipse(x + s * 52, y + 150, 8, 8), "#a86a40", depth=2, width=1.6, edge="#5a2c10")
    c.solid(smooth([(x, y + 218), (x + 31, y + 176), (x + 34, y + 116), (x, y + 88), (x - 34, y + 116), (x - 31, y + 176)], True), "#f8d040", depth=10, shadow=2, width=3, edge="#8a6a10")
    c.solid(ellipse(x, y + 132, 14, 14), "#c87a1c", depth=4, width=2, edge="#6a3a08")
    path = smooth([(x + 340, y - 270), (x + 326, y + 120), (x + 220, y + 372), (x + 60, y + 398), (x, y + 344), (x + 2, y + 262)])
    c.line(path, 38, "#8a5a10")
    c.line(path, 29, "#f8d868")
    for t in (0.80, 0.86):
        a, b = path[int(t * (len(path) - 1))]
        c.solid(ellipse(a, b, 11, 10), "#4a90d8", depth=4, width=2.2, edge="#12386a")
    tips = {"egg": ((x + 6, y + 172), (490, 806)), "polar": ((x - 28, y - 16), (490, 330)), "coat": ((x - 226, y + 62), (404, 560)), "tube": ((x + 328, y + 60), (1110, 610))}
    for k, part in enumerate(spec.parts):
        c.label(*tips[part], str(k + 1))
    return c.save(spec.asset_id)


# ---- Q53: from flower to four fruits -----------------------------------------------------------------------------------
def make_from_flower_to_four_fruits(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fbfbf4")
    PISTIL, P_EDGE = "#8ac860", "#245a14"

    def pistil(x, y, k=1.0):
        c.solid(smooth([(x, y), (x - 13 * k, y - 8 * k), (x - 12 * k, y - 28 * k), (x - 3 * k, y - 42 * k), (x - 3 * k, y - 68 * k), (x + 3 * k, y - 68 * k), (x + 3 * k, y - 42 * k), (x + 12 * k, y - 28 * k), (x + 13 * k, y - 8 * k)], True), PISTIL, depth=4, width=2.2, edge=P_EDGE)
        c.solid(ellipse(x, y - 70 * k, 7 * k, 5 * k), "#e8d048", depth=2, width=1.8, edge="#7a6a10")

    def flower(x, y, tone, k=1.0):
        for t in (-160, -128, -52, -20):
            leaf(c, x, y, 104 * k, 60 * k, t, tone, _dark(tone))
        for s in (-1, 1):
            leaf(c, x, y + 4 * k, 48 * k, 20 * k, 90 - s * 62)
        stem(c, [(x, y + 4 * k), (x, y + 78 * k)], 7 * k)
    for part, (px, py) in zip(spec.parts, corners):
        x, y = px + 150, py + 226
        fx, fy = px + 428, py + 204
        c.arrow([(px + 262, py + 210), (px + 314, py + 210)], 9, "#3a4a60", 27)
        if part in ("simple", "pod"):
            flower(x, y, "#f8c8d8" if part == "simple" else "#c8b0f0")
            pistil(x, y, 1.4)
            if part == "simple":
                stem(c, smooth([(fx, fy - 104), (fx + 4, fy - 136), (fx + 22, fy - 160)]), 5, "#8a5a34")
                leaf(c, fx + 12, fy - 142, 84, 36, -12)
                c.solid(smooth([(fx, fy - 92), (fx + 62, fy - 112), (fx + 104, fy - 40), (fx + 82, fy + 58), (fx, fy + 104), (fx - 82, fy + 58), (fx - 104, fy - 40), (fx - 62, fy - 112)], True), "#f0a040", depth=14, shadow=4, width=3.2, edge="#7a3c08")
                c.solid(smooth([(fx, fy - 74), (fx + 52, fy - 90), (fx + 86, fy - 32), (fx + 66, fy + 46), (fx, fy + 84), (fx - 66, fy + 46), (fx - 86, fy - 32), (fx - 52, fy - 90)], True), "#fbdc90", depth=4, width=2, edge="#c8842c")
                c.solid(smooth([(fx, fy - 46), (fx + 32, fy - 8), (fx + 22, fy + 42), (fx, fy + 56), (fx - 22, fy + 42), (fx - 32, fy - 8)], True), "#a8683a", depth=8, width=2.8, edge="#4a2408")
            else:
                fx += 14
                stem(c, smooth([(fx - 95, fy - 62), (fx - 103, fy - 100), (fx - 90, fy - 134)]), 5)
                c.solid(smooth([(fx - 105, fy - 54), (fx - 69, fy - 50), (fx + 16, fy - 10), (fx + 90, fy + 70), (fx + 108, fy + 104), (fx + 75, fy + 92), (fx - 8, fy + 66), (fx - 84, fy + 10)], True), "#8ac860", depth=9, shadow=4, width=3.2, edge=LEAF_EDGE)
                c.solid(smooth([(fx - 90, fy - 40), (fx - 62, fy - 34), (fx + 15, fy + 4), (fx + 82, fy + 78), (fx + 69, fy + 80), (fx - 5, fy + 52), (fx - 74, fy + 4)], True), "#dcf0b8", depth=3, width=2, edge="#5a9a3a")
                for k in range(5):
                    c.solid(ellipse(fx - 62 + 30 * k, fy - 10 + 16 * k + 1.4 * k * k, 14, 14), "#5aa03a", depth=6, width=2.2, edge="#1c4a10")
        elif part == "aggregate":
            flower(x, y, "#f4f0f4")
            for k in range(10):
                a = (k - 4.5) * 9.4
                pistil(x + a, y - 6 + abs(a) * 0.12, 0.92 if k % 2 else 1.1)
            stem(c, [(fx, fy - 80), (fx, fy - 130)], 6)
            for t in (-160, -125, -55, -20):
                leaf(c, fx, fy - 82, 64, 22, t)
            spots = [(-48, -44), (0, -50), (48, -44), (-66, 6), (-22, 2), (22, 2), (66, 6), (-38, 52), (38, 52), (0, 58)]
            for a, b in spots:
                c.solid(ellipse(fx + a, fy + b, 32, 30), "#d8304a", depth=10, shadow=2, width=2.6, edge="#5a0a1c")
                c.solid(ellipse(fx + a, fy + b, 11, 9), "#f8dca8", depth=3, width=1.8, edge="#8a5a20")
        else:
            stem(c, [(x, y - 100), (x, y + 82)], 15)
            for k in range(5):
                for s in (-1, 1):
                    a, b = x + s * 13, y + 40 - 34 * k
                    for t in (-52, -22, 8, 38):
                        leaf(c, a + s * 20, b, 34, 14, t if s > 0 else 180 - t, "#f8f0d0", "#a8843c")
                    c.solid(ellipse(a + s * 12, b, 10, 10), PISTIL, depth=3, width=2, edge=P_EDGE)
            for k in range(7):
                leaf(c, fx, fy - 74, 74 if k % 2 else 88, 21, -150 + 20 * k)
            c.solid(smooth([(fx, fy - 88), (fx + 66, fy - 62), (fx + 86, fy + 20), (fx + 60, fy + 104), (fx, fy + 124), (fx - 60, fy + 104), (fx - 86, fy + 20), (fx - 66, fy - 62)], True), "#c8842c", depth=8, shadow=4, width=3.2, edge="#5a3008")
            for a, b in ((-33, -50), (33, -50), (-50, -6), (0, -14), (50, -6), (-54, 42), (0, 32), (54, 42), (-28, 88), (28, 88)):
                c.solid(place(smooth([(0, -27), (28, 0), (0, 27), (-28, 0)], True), fx + a, fy + b, 0), "#f0b040", depth=7, width=2.4, edge="#6a3a08")
                c.solid(ellipse(fx + a, fy + b, 6, 6), "#7a4a14", depth=2, width=1.4, edge="#3a2008")
        c.text(x, py + 354, "flowers" if part == "multiple" else "flower", 23)
        c.text(fx, py + 354, "fruit", 23)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q54: plain and treated plants -----------------------------------------------------------------------------------------
def make_plain_and_treated_plants(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f4f9fb")
    for part, (px, py) in zip(spec.parts, corners):
        c.text(px + 176, py + 40, "plain", 24)
        c.text(px + 420, py + 40, "treated", 24)
        for treated, x in ((False, px + 176), (True, px + 420)):
            if part in ("cytokinin", "gibberellin"):
                y = py + 296
                pot(c, x, y)
                if part == "cytokinin":
                    stem(c, [(x, y - 8), (x, y - 190)], 9)
                    for k in range(4):
                        b = y - 40 - 40 * k
                        old = not treated and k < 2
                        for s in (-1, 1):
                            leaf(c, x + s * 5, b, 70 - 7 * k, 28, -16 if s > 0 else 196, "#e8c840" if old else LEAF, "#7a5a08" if old else LEAF_EDGE)
                            if treated:
                                stem(c, [(x + s * 5, b - 5), (x + s * 21, b - 24)], 3)
                                for t in (-96, -60, -24):
                                    leaf(c, x + s * 21, b - 24, 25, 11, t if s > 0 else 180 - t, "#a8dc6a")
                    for t in (-120, -90, -60):
                        leaf(c, x, y - 190, 38, 15, t)
                else:
                    gap = 43 if treated else 17
                    top = y - 24 - gap * 4
                    stem(c, [(x, y - 8), (x, top)], 8)
                    for k in range(5):
                        b = y - 24 - gap * k
                        for s in (-1, 1):
                            leaf(c, x + s * 4, b, 60 - 5 * k, 24, -20 if s > 0 else 200)
                    leaf(c, x, top, 30, 13, -90)
            elif part == "auxin":
                y = py + 214
                c.solid(rounded(x - 62, y - 34, x + 62, y + 146, 12), "#f0f8fc", depth=4, shadow=3, width=3, edge="#7a96a8")
                c.solid(rounded(x - 57, y + 6, x + 57, y + 141, 9), "#c0e2f4", depth=3, width=1.8, edge="#7ab4d4")
                if treated:
                    for s in (-1, 1):
                        for k in range(5):
                            c.line(smooth([(x + s * 3, y + 68 + 9 * k), (x + s * (18 + 4 * k), y + 84 + 9 * k), (x + s * (24 + 5 * (k % 3)), y + 104 + 7 * k)]), 4.4, "#8a6a3a")
                stem(c, [(x, y + 106), (x, y - 96)], 10)
                for k in range(3):
                    for s in (-1, 1):
                        leaf(c, x + s * 5, y - 44 - 22 * k, 62 - 6 * k, 26, -22 if s > 0 else 202)
                leaf(c, x, y - 96, 36, 15, -90)
            else:
                y = py + 238
                tones = ("#f0c838", "#7a5a08") if treated else ("#8ab84a", "#2a4a0c")
                c.solid(rounded(x - 24, y - 146, x + 28, y - 104, 9), "#6a5028" if treated else "#5a8a2a", depth=5, width=2.8, edge="#2a2008")
                for k, t in enumerate((36, 16, -4, -24)):
                    path = smooth(place([(0, 0), (3, 48), (18, 98), (42, 136)], x - 26 + 17 * k, y - 116, t - 6))
                    c.line(path, 35, tones[1])
                    c.line(path, 28, tones[0])
                    c.line([(a - 5, b) for a, b in path[2:-2]], 5, mix(tones[0], "#ffffff", 0.4))
                    c.solid(ellipse(*path[-1], 9, 9), "#4a3a14", depth=3, width=1.8, edge="#1c1406")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q55: what makes plants move ---------------------------------------------------------------------------------------------
def make_what_makes_plants_move(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6faf2")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "tendril":
            x = px + 340
            c.solid(rounded(x - 14, py + 26, x + 14, py + 368, 8), "#c89a5a", depth=8, shadow=3, width=3, edge="#5a3810")
            stem(c, smooth([(px + 150, py + 372), (px + 140, py + 270), (px + 172, py + 170), (px + 150, py + 44)]), 10)
            for a, b, t, k in ((142, 274, 205, 1.0), (168, 176, 190, 1.0), (156, 90, 200, 0.8)):
                for u in (-34, 0, 34):
                    leaf(c, px + a, py + b, 88 * k, 32 * k, t + u)
            for b in (250, 140):
                turn = []
                for k in range(61):
                    t = math.radians(24 * k)
                    turn.append((x - 22 * math.cos(t), py + b - 6 - 0.9 * k + 8 * math.sin(t), math.sin(t) >= 0))
                first = turn[0]
                stem(c, smooth([(px + 160, py + b + 14), (px + 220, py + b + 34), (px + 280, py + b + 14), first[:2]]), 5)
                run = [first]
                for p in turn[1:]:
                    if p[2]:
                        run.append(p)
                    else:
                        if len(run) > 1:
                            stem(c, [q[:2] for q in run], 5)
                        run = []
                if len(run) > 1:
                    stem(c, [q[:2] for q in run], 5)
            c.text(px + 460, py + 200, "stick", 23)
        elif part == "trap":
            def lobe(x, y, s, lean):
                shape = [(0, 0), (s * 20, -34), (s * 24, -86), (s * 2, -128), (s * -16, -86), (s * -14, -34)]
                spun = place(smooth(shape, True), x, y, lean)
                for k in range(7):
                    base = place([(s * (10 - 3.4 * abs(k - 3)) * 0 + s * 4 - s * 0.6 * k, -34 - 14 * k)], x, y, lean)[0]
                    tip = place([(s * -40, -46 - 15 * k)], x, y, lean)[0]
                    c.line([base, tip], 4.4, LEAF_EDGE)
                c.solid(spun, "#e85a6a", depth=9, shadow=2, width=3, edge="#6a1420")
                c.line(place(smooth([(0, 0), (s * 20, -34), (s * 24, -86), (s * 2, -128)]), x, y, lean), 8, LEAF)
            for x, lean, word in ((px + 160, 40, "before"), (px + 430, 9, "after")):
                y = py + 258
                leaf(c, x, y + 92, 96, 50, -90)
                lobe(x - 6, y, -1, -lean)
                lobe(x + 6, y, 1, lean)
                fx, fy = (x, y - 74) if word == "before" else (x, y - 62)
                if word == "before":
                    for s in (-1, 1):
                        c.solid(place(ellipse(0, 0, 19, 9), fx + s * 14, fy - 12, s * -32), "#dcecf8", depth=2, width=1.8, edge="#4a5a70")
                c.solid(ellipse(fx, fy, 11, 16 if word == "before" else 13), "#3a3a4a", depth=4, width=2, edge="#14141c")
                c.text(x, py + 368, word, 23)
            c.arrow([(px + 268, py + 210), (px + 320, py + 210)], 9, "#3a4a60", 27)
        elif part == "window":
            c.solid(rounded(px + 412, py + 60, px + 548, py + 300, 8), "#8a6a4a", depth=6, shadow=3, width=3, edge="#3a2814")
            c.solid(rounded(px + 426, py + 74, px + 534, py + 286, 4), "#fdf4b8", depth=2, width=2, edge="#c8a83a")
            c.line([(px + 480, py + 74), (px + 480, py + 286)], 8, "#8a6a4a")
            c.line([(px + 426, py + 180), (px + 534, py + 180)], 8, "#8a6a4a")
            for k in range(3):
                c.arrow([(px + 400, py + 110 + 44 * k), (px + 330, py + 122 + 44 * k)], 6, "#e8a820", 20)
            pot(c, px + 146, py + 292)
            path = smooth([(px + 146, py + 284), (px + 142, py + 210), (px + 168, py + 146), (px + 226, py + 108)])
            stem(c, path, 10)
            leaf(c, *path[-1], 84, 36, -70)
            leaf(c, *path[-1], 84, 36, 24)
            leaf(c, *path[len(path) // 2], 62, 26, 196)
            leaf(c, *path[len(path) // 2], 62, 26, 10)
        else:
            c.shape(rounded(px + 3, py + 210, px + 573, py + 388, 21), "#a87a4e", depth=0)
            c.shape([(px + 3, py + 210), (px + 573, py + 210), (px + 573, py + 240), (px + 3, py + 240)], "#a87a4e", depth=0)
            c.line([(px + 3, py + 210), (px + 573, py + 210)], 6, "#5a3a1c")
            path = smooth([(px + 268, py + 256), (px + 190, py + 254), (px + 134, py + 284), (px + 122, py + 366)])
            c.line(path, 20, "#7a5a2a")
            c.line(path, 13, "#f4e4c0")
            for k in range(5, len(path) - 3, 3):
                a, b = path[k]
                c.line([(a, b), (a - 13, b + 9)], 2.4, "#f4e4c0")
            path = smooth([(px + 306, py + 254), (px + 372, py + 244), (px + 414, py + 196), (px + 420, py + 96)])
            stem(c, path, 11)
            leaf(c, *path[-1], 76, 32, -36)
            leaf(c, *path[-1], 76, 32, 216)
            c.solid(ellipse(px + 288, py + 256, 41, 28), "#d8a858", depth=11, shadow=2, width=3, edge="#5a3810")
            c.arrow([(px + 520, py + 250), (px + 520, py + 350)], 8, "#ffffff", 26)
            c.text(px + 446, py + 340, "down", 23, "#ffffff")
    _letters(c, corners)
    return c.save(spec.asset_id)
