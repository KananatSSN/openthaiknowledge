"""Darwin's giraffes, a gene pool of people, gas exchange, paths of blood and simple guts.

Drawn with the illustration kit from ``otk.sets._support.giraffe_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.giraffe_diagrams import POOLS

from .illustration import Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

ARROW = "#3a4a60"
RED, BLUE = "#d8404a", "#4a78c8"


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def _oxygen(c, x, y, r=10):
    for s in (-1, 1):
        c.solid(ellipse(x + s * r * 0.72, y, r, r), "#e8505a", depth=4, width=1.8, edge="#6a1018")


# ---- Q91: giraffes ---------------------------------------------------------------------------------------------
def _giraffe(c, x, y, k=1.0, neck=110, pale=False):
    """A giraffe standing with its feet at (x, y), facing right."""
    coat = "#f2e6cc" if pale else "#f0c878"
    spot = "#d8c4a0" if pale else "#a86428"
    edge = "#a89878" if pale else "#5a3410"

    def at(points):
        return [(x + a * k, y + b * k) for a, b in points]
    for a in (-34, -20, 22, 36):
        c.solid(at([(a - 5, -78), (a + 6, -78), (a + 4, -4), (a - 3, -4)]), coat, depth=3, width=2, edge=edge)
        c.solid(at([(a - 4, -7), (a + 5, -7), (a + 6, 0), (a - 5, 0)]), edge, depth=1, width=1, edge=edge)
    c.line(at(smooth([(-46, -98), (-58, -80), (-56, -56)])), 3 * k, edge)
    top = -112 - neck
    c.solid(at(smooth([(-46, -100), (-30, -116), (10, -122), (26, -130), (48, top + 14), (52, top - 4), (66, top - 6), (64, top + 18), (52, -112), (44, -84), (24, -68), (-30, -68), (-46, -80)], True)), coat, depth=8, shadow=2, width=2.4, edge=edge)
    c.solid(at(smooth([(48, top + 4), (54, top - 14), (68, top - 15), (90, top - 1), (92, top + 9), (72, top + 11), (54, top + 12)], True)), coat, depth=5, width=2.4, edge=edge)
    for a in (55, 62):
        c.line(at([(a, top - 13), (a - 3, top - 27)]), 3 * k, edge)
        c.solid(ellipse(x + (a - 3) * k, y + (top - 28) * k, 3.4 * k, 3.4 * k), edge, depth=1, width=1, edge=edge)
    c.solid(ellipse(x + 68 * k, y + (top - 5) * k, 2.8 * k, 2.8 * k), "#1c1410", depth=1, width=1, edge="#1c1410")
    for a, b, r in ((-30, -98, 8), (-10, -106, 8), (10, -100, 9), (-18, -84, 7), (4, -82, 7), (28, -92, 8)):
        c.shape(at(ellipse(a, b, r, r * 0.8)), spot, depth=0)
    n = max(2, int(neck / 24))
    for j in range(n):
        f = (j + 0.5) / n
        c.shape(at(ellipse(42 + 14 * f, -124 - (neck - 14) * f, 6, 7)), spot, depth=0)


def make_darwins_giraffes(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eaf4fb")
    for part, (px, py) in zip(spec.parts, corners):
        ground = py + 336
        if part != "slip":
            c.solid(rounded(px + 3, ground - (112 if part == "crowd" else 8), px + 573, py + 382, 16), "#b4d488", depth=0, width=1.6, edge="#8ab060")
        if part == "crowd":
            for k in range(7):
                _giraffe(c, px + 62 + 72 * k, ground + 26, 0.56, 40 + 10 * (k * 3 % 4), pale=k not in (2, 5))
            _giraffe(c, px + 170, ground - 84, 0.72, 96)
            _giraffe(c, px + 360, ground - 84, 0.72, 96)
        elif part == "reach":
            c.solid([(px + 474, ground + 16), (px + 482, py + 96), (px + 500, py + 96), (px + 512, ground + 16)], "#9a6a3a", depth=6, width=2.4, edge="#4a2c10")
            for a, b, r in ((440, 98, 44), (528, 102, 42), (486, 72, 50)):
                c.solid(ellipse(px + a, py + b, r, r * 0.74), "#5ab04a", depth=11, shadow=2, width=2.4, edge="#245a1c")
            _giraffe(c, px + 322, ground + 22, 0.98, 118)
            _giraffe(c, px + 128, ground + 22, 0.92, 32)
        elif part == "kept":
            for col, lot in ((66, (32, 96, 32)), (346, (96, 100, 94))):
                for k, neck in enumerate(lot):
                    _giraffe(c, px + col + 74 * k, ground + 16, 0.72, neck)
            c.arrow([(px + 268, py + 140), (px + 322, py + 140)], 9, ARROW, 27)
            c.text(px + 295, py + 100, "later", 24)
        else:
            tones = {"A": "#4a9a5a", "T": "#d8503c", "G": "#d8a020", "C": "#4a78d0"}
            for row, word in enumerate(("TACGA", "TACTA")):
                y = py + 116 + 158 * row
                c.line([(px + 74, y - 38), (px + 314, y - 38)], 11, "#5a7ab8")
                for j, ch in enumerate(word):
                    x = px + 98 + 48 * j
                    c.solid(rounded(x - 19, y - 32, x + 19, y + 22, 7), tones[ch], depth=5, width=2.4, edge=_dark(tones[ch]))
                    c.text(x, y - 5, ch, 30, "#ffffff")
            c.outline(rounded(px + 216, py + 232, px + 268, py + 302, 10), 4.4, "#c02040")
            c.arrow([(px + 194, py + 156), (px + 194, py + 206)], 7, ARROW, 23)
            for row, neck in ((0, 28), (1, 104)):
                _giraffe(c, px + 440, py + 178 + 190 * row, 0.68, neck)
                c.arrow([(px + 336, py + 112 + 158 * row), (px + 388, py + 112 + 158 * row)], 6, ARROW, 21)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q92: a gene pool --------------------------------------------------------------------------------------------
def make_hundred_people_and_one_gene(spec) -> Path:
    c = Canvas(1200, 890)
    corners = _panels(c, "#f8f8fc")
    tones = {"clear": "#cfe0ee", "carrier": "#f0a83a", "affected": "#c83a4a"}
    for part, (px, py) in zip(spec.parts, corners):
        _, sick, carry = POOLS[part]
        for k in range(100):
            kind = "affected" if k < sick else "carrier" if k < sick + carry else "clear"
            tone = tones[kind]
            x, y = px + 112 + 42 * (k % 10), py + 30 + 35.4 * (k // 10)
            edge = _dark(tone)
            c.solid([(x + 11 * math.cos(math.radians(t)), y + 22 + 13 * math.sin(math.radians(t))) for t in range(180, 361, 15)], tone, depth=3, width=1.8, edge=edge)
            c.solid(ellipse(x, y + 2, 7, 7), tone, depth=3, width=1.8, edge=edge)
    for a, kind, word, off in ((250, "clear", "AA", 54), (520, "carrier", "Aa", 54), (790, "affected", "aa", 54)):
        c.solid(rounded(a - 18, 843, a + 18, 873, 8), tones[kind], depth=4, width=2.4, edge=_dark(tones[kind]))
        c.text(a + off, 858, word, 28)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q93: taking in oxygen ------------------------------------------------------------------------------------------
def make_how_four_animals_take_in_oxygen(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef6fb")
    for part, (px, py) in zip(spec.parts, corners):
        y = py + 200
        if part == "earthworm":
            back = smooth([(px + 66, y + 18), (px + 160, y - 14), (px + 290, y + 10), (px + 420, y + 24), (px + 512, y - 8)])
            c.line(back, 88, "#7a3a34")
            c.line(back, 82, "#e8aca0")
            for k in range(3, len(back) - 2, max(1, len(back) // 24)):
                a, b = back[k]
                c.line([(a, b - 39), (a + 3, b), (a, b + 39)], 2, "#c8847a")
            for s in (-1, 1):
                c.line([(a, b + s * 21) for a, b in back[3:-3]], 8, RED if s < 0 else "#a8303c")
            for f in (0.2, 0.25, 0.3, 0.5, 0.65, 0.8):
                a, b = back[int(f * (len(back) - 1))]
                c.line([(a, b - 21), (a, b + 21)], 5, RED)
            for a, b in ((150, 78), (300, 96), (440, 104)):
                _oxygen(c, px + a, py + b - 22)
                c.arrow([(px + a, py + b), (px + a, py + b + 50)], 6, "#e07020", 20)
        elif part == "planarian":
            c.solid(smooth([(px + 60, y + 4), (px + 78, y - 36), (px + 108, y - 34), (px + 130, y - 50), (px + 158, y - 34), (px + 300, y - 46), (px + 440, y - 34), (px + 538, y + 6), (px + 440, y + 44), (px + 300, y + 54), (px + 158, y + 42), (px + 130, y + 58), (px + 108, y + 42), (px + 78, y + 42)], True), "#a88a6a", depth=13, shadow=4, width=3, edge="#4a3420")
            for s in (-1, 1):
                c.solid(ellipse(px + 104, y + 4 + s * 15, 9, 8), "#fdfaf0", depth=2, width=1.8, edge="#4a3420")
                c.solid(ellipse(px + 101, y + 4 + s * 15, 4, 5), "#1c1410", depth=1, width=1, edge="#1c1410")
            for a in range(180, 500, 46):
                for s in (-1, 1):
                    c.solid(ellipse(px + a, y + 4 + s * 17, 15, 12), "#d8bc9c", depth=4, width=1.8, edge="#7a5a3a")
                    c.solid(ellipse(px + a, y + 4 + s * 17, 4.4, 4.4), "#7a5a8a", depth=1, width=1, edge="#4a2c5a")
            for a in (190, 300, 420):
                _oxygen(c, px + a, py + 70)
                c.arrow([(px + a, py + 92), (px + a, py + 168)], 6, "#e07020", 20)
        elif part == "fish":
            c.solid([(px + 450, y), (px + 544, y - 66), (px + 522, y), (px + 544, y + 66)], "#5a90b8", depth=8, shadow=3, width=2.8, edge="#1c3c54")
            c.solid(smooth([(px + 230, y - 70), (px + 300, y - 124), (px + 380, y - 60)]) + [(px + 300, y - 50)], "#5a90b8", depth=6, width=2.8, edge="#1c3c54")
            c.solid(smooth([(px + 58, y + 8), (px + 130, y - 52), (px + 260, y - 84), (px + 400, y - 48), (px + 470, y - 6), (px + 400, y + 48), (px + 260, y + 82), (px + 130, y + 54)], True), "#8abcdc", depth=15, shadow=4, width=3, edge="#1c3c54")
            c.solid(ellipse(px + 118, y - 14, 13, 13), "#ffffff", depth=3, width=2.4, edge="#1c3c54")
            c.solid(ellipse(px + 116, y - 14, 6, 6), "#101820", depth=1, width=1, edge="#101820")
            for j in range(4):
                c.line(smooth([(px + 174 + 15 * j, y - 42), (px + 160 + 15 * j, y), (px + 174 + 15 * j, y + 44)]), 8, "#d8404a")
            c.line(smooth([(px + 224, y - 30), (px + 330, y - 34), (px + 440, y - 5)]), 8, RED)
            c.line(smooth([(px + 440, y + 5), (px + 330, y + 36), (px + 212, y + 38)]), 8, BLUE)
            for a, b in ((38, 74), (104, 108)):
                _oxygen(c, px + a, y + b)
            c.arrow(smooth([(px + 128, y + 104), (px + 160, y + 92), (px + 178, y + 58)]), 6, "#e07020", 20)
        else:
            # grasshopper with its air tubes
            c.solid(smooth([(px + 176, y - 38), (px + 300, y - 50), (px + 430, y - 30), (px + 520, y + 4), (px + 430, y + 32), (px + 300, y + 44), (px + 176, y + 40)], True), "#a8cc6a", depth=13, shadow=4, width=3, edge="#3a5a18")
            c.solid(smooth([(px + 110, y - 48), (px + 190, y - 54), (px + 206, y), (px + 190, y + 44), (px + 116, y + 38)], True), "#8ab84e", depth=9, width=3, edge="#3a5a18")
            c.solid(smooth([(px + 56, y - 34), (px + 90, y - 54), (px + 126, y - 36), (px + 126, y + 20), (px + 92, y + 48), (px + 66, y + 26)], True), "#9cc85c", depth=9, width=3, edge="#3a5a18")
            c.solid(ellipse(px + 88, y - 22, 12, 15), "#5a2c18", depth=4, width=2, edge="#24100a")
            for s in (0, 1):
                c.line(smooth([(px + 82 + 12 * s, y - 50), (px + 60 + 30 * s, y - 100), (px + 30 + 50 * s, y - 126)]), 3.4, "#3a5a18")
            c.line([(px + 226, y + 34), (px + 330, y - 88), (px + 398, y + 120), (px + 424, y + 122)], 11, "#3a5a18")
            c.line([(px + 226, y + 34), (px + 330, y - 88), (px + 398, y + 120), (px + 424, y + 122)], 6, "#8ab84e")
            for a in (134, 178):
                c.line([(px + a, y + 38), (px + a - 18, y + 84), (px + a - 6, y + 122), (px + a - 26, y + 124)], 6, "#3a5a18")
            c.line(smooth([(px + 130, y + 2), (px + 300, y + 4), (px + 480, y + 4)]), 9, "#3a6ab0")
            c.line(smooth([(px + 130, y + 2), (px + 300, y + 4), (px + 480, y + 4)]), 5, "#f4faff")
            for a in range(214, 470, 42):
                c.line([(px + a, y + 4), (px + a + 8, y + 32)], 6, "#3a6ab0")
                c.line([(px + a, y + 4), (px + a + 8, y + 32)], 3, "#f4faff")
                for d, e in ((-13, -23), (2, -28), (15, -21)):
                    c.line([(px + a, y + 3), (px + a + d, y + e)], 2.6, "#3a6ab0")
                c.solid(ellipse(px + a + 9, y + 34, 5, 5), "#1c2c40", depth=1, width=1.4, edge="#0c1420")
            for a in (265, 349, 475):
                _oxygen(c, px + a, y + 124)
                c.arrow([(px + a, y + 104), (px + a, y + 54)], 6, "#e07020", 20)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q95: paths of blood -----------------------------------------------------------------------------------------------
def _heart(c, x, y, k=1.0, two=False):
    c.solid(place(smooth([(0, 44), (-38, 8), (-38, -26), (-16, -36), (0, -20), (16, -36), (38, -26), (38, 8)], True), x, y, 0, k), "#d8404a", depth=11, shadow=3, width=3, edge="#5a0c18")
    if two:
        c.line(place([(0, -20), (0, 40)], x, y, 0, k), 4, "#5a0c18")


def _cells(c, x, y, across, down, dx=54, dy=46):
    for i in range(across):
        for j in range(down):
            a, b = x + (i - (across - 1) / 2) * dx, y + (j - (down - 1) / 2) * dy
            c.solid(rounded(a - 20, b - 16, a + 20, b + 16, 9), "#f8e4c8", depth=5, width=2.2, edge="#a07a4a")
            c.solid(ellipse(a, b, 6, 6), "#a88ac8", depth=2, width=1.4, edge="#5a3c7a")


def _vessel(c, points, tone):
    path = smooth(points)
    c.line(path, 17, _dark(tone))
    c.line(path, 11, tone)


def _net(c, x, y, wide, high, left, right):
    """A bed of capillaries whose colour changes from left to right."""
    for s in (-1, 0, 1):
        path = smooth([(x - wide, y), (x - wide * 0.4, y + s * high), (x + wide * 0.4, y + s * high), (x + wide, y)])
        half = len(path) // 2
        c.line(path[:half + 1], 7, left)
        c.line(path[half:], 7, right)


def make_four_ways_blood_moves(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fbf9f5")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "open":
            c.solid(rounded(px + 254, py + 54, px + 552, py + 340, 40), "#f4b4b0", depth=6, width=3, edge="#c86a68")
            _vessel(c, [(px + 134, py + 168), (px + 160, py + 96), (px + 236, py + 86), (px + 296, py + 90)], RED)
            _vessel(c, [(px + 296, py + 306), (px + 236, py + 310), (px + 160, py + 298), (px + 134, py + 230)], RED)
            _cells(c, px + 420, py + 198, 4, 4, 56, 56)
            _heart(c, px + 134, py + 196, 1.25)
            c.arrow([(px + 188, py + 56), (px + 246, py + 48)], 6, ARROW, 21)
            c.arrow([(px + 246, py + 346), (px + 188, py + 340)], 6, ARROW, 21)
        elif part == "single":
            _vessel(c, [(px + 100, py + 200), (px + 110, py + 104), (px + 190, py + 90)], BLUE)
            _vessel(c, [(px + 330, py + 90), (px + 480, py + 92), (px + 510, py + 180), (px + 498, py + 262), (px + 464, py + 290)], RED)
            _vessel(c, [(px + 260, py + 300), (px + 140, py + 300), (px + 100, py + 210)], BLUE)
            _net(c, px + 260, py + 90, 76, 28, BLUE, RED)
            _net(c, px + 362, py + 290, 104, 44, BLUE, RED)
            _cells(c, px + 362, py + 268, 3, 1)
            _cells(c, px + 362, py + 312, 3, 1)
            c.text(px + 260, py + 34, "gills", 25)
            _heart(c, px + 100, py + 204, 1.05)
        elif part == "double":
            for s in (-1, 1):
                far = px + 293 + s * 190
                left, right = (BLUE, RED) if s < 0 else (RED, BLUE)
                _vessel(c, [(px + 293 + s * 22, py + 180), (px + 293 + s * 60, py + 100), (far - s * 40, py + 92), (far, py + 140)], left)
                _vessel(c, [(far, py + 250), (far - s * 40, py + 302), (px + 293 + s * 60, py + 294), (px + 293 + s * 22, py + 214)], right)
                for q in (-1, 0, 1):
                    path = smooth([(far, py + 136), (far + q * 34, py + 168), (far + q * 34, py + 222), (far, py + 254)])
                    half = len(path) // 2
                    c.line(path[:half + 1], 7, left)
                    c.line(path[half:], 7, right)
            _cells(c, px + 483, py + 195, 2, 2, 46, 44)
            c.text(px + 103, py + 326, "lungs", 25)
            _heart(c, px + 293, py + 196, 1.25, two=True)
        else:
            # hydra: two layers of cells round a water-filled space
            outer = smooth([(px + 238, py + 348), (px + 226, py + 260), (px + 224, py + 176), (px + 262, py + 138), (px + 330, py + 138), (px + 366, py + 176), (px + 364, py + 260), (px + 352, py + 348)], True)
            for s, bends in ((-1, ((-40, -60), (-110, -70))), (1, ((40, -60), (110, -70))), (-1, ((-60, -18), (-124, 10))), (1, ((60, -18), (124, 10)))):
                (a, b), (d, e) = bends
                path = smooth([(px + 295 + s * 42, py + 156), (px + 295 + s * 42 + a, py + 156 + b), (px + 295 + s * 42 + d, py + 156 + e)])
                c.line(path, 17, "#7a5a2a")
                c.line(path, 11, "#f0c880")
            c.solid(outer, "#f0c880", depth=9, shadow=3, width=3, edge="#7a5a2a")
            c.solid(smooth([(px + 278, py + 330), (px + 262, py + 260), (px + 262, py + 184), (px + 284, py + 132), (px + 306, py + 132), (px + 328, py + 184), (px + 328, py + 260), (px + 312, py + 330)], True), "#a8d8f0", depth=4, width=2.4, edge="#4a86a8")
            for j in range(6):
                for s in (-1, 1):
                    c.solid(ellipse(px + 295 + s * 50, py + 184 + 27 * j, 8, 10), "#f8e4c8", depth=2, width=1.6, edge="#a07a4a")
                    c.solid(ellipse(px + 295 + s * 50, py + 184 + 27 * j, 3, 3), "#a88ac8", depth=1, width=1, edge="#5a3c7a")
            c.arrow([(px + 295, py + 66), (px + 295, py + 122)], 7, "#3a7ab0", 23)
            c.text(px + 295, py + 42, "water", 25)
            for y in (210, 270):
                for s in (-1, 1):
                    c.arrow([(px + 295 + s * 6, py + y), (px + 295 + s * 27, py + y)], 4, "#3a7ab0", 13)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q99: simple guts ------------------------------------------------------------------------------------------------------
def make_four_simple_guts(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6f8f2")
    gut, edge = "#e8963a", "#7a4008"
    for part, (px, py) in zip(spec.parts, corners):
        y = py + 200
        if part == "tube":
            body = smooth([(px + 44, y + 10), (px + 130, y - 46), (px + 240, y - 10), (px + 350, y + 44), (px + 460, y + 14), (px + 550, y - 50)])
            n = len(body)
            up, low = [], []
            for k, (a, b) in enumerate(body):
                d, e = body[min(k + 1, n - 1)], body[max(k - 1, 0)]
                far = math.hypot(d[0] - e[0], d[1] - e[1])
                u, v = -(d[1] - e[1]) / far, (d[0] - e[0]) / far
                f = k / (n - 1)
                w = 31 * min(1, f * 7 + 0.35) * min(1, (1 - f) * 3.4 + 0.05)
                up.append((a + u * w, b + v * w))
                low.append((a - u * w, b - v * w))
            c.solid(up + low[::-1], "#f4e4d0", depth=12, shadow=4, width=3, edge="#8a6a48")
            inner = body[: int(n * 0.9)]
            c.line(inner, 20, edge)
            c.line(inner, 14, gut)
        elif part == "parts":
            c.solid(smooth([(px + 34, y), (px + 66, y - 50), (px + 200, y - 66), (px + 400, y - 62), (px + 526, y - 44), (px + 556, y), (px + 526, y + 44), (px + 400, y + 62), (px + 200, y + 66), (px + 66, y + 50)], True), "#f0bcb0", depth=14, shadow=4, width=3, edge="#7a3a34")
            for a in range(78, 520, 24):
                c.line([(px + a, y - 52 + 6 * (a < 90)), (px + a + 3, y), (px + a, y + 52 - 6 * (a < 90))], 2, "#d89488")
            c.line([(px + 38, y), (px + 552, y)], 20, edge)
            c.line([(px + 38, y), (px + 552, y)], 14, gut)
            for a, r, h, tone in ((96, 27, 23, "#f0b050"), (208, 31, 31, "#f4d070"), (278, 27, 30, "#c8602c")):
                c.solid(ellipse(px + a, y, r, h), tone, depth=8, shadow=1, width=2.8, edge=edge)
            c.solid(rounded(px + 322, y - 17, px + 524, y + 17, 15), gut, depth=7, width=2.8, edge=edge)
            for a in range(342, 516, 22):
                c.line([(px + a, y - 14), (px + a, y + 14)], 2.4, edge)
        elif part == "branches":
            c.solid(smooth([(px + 48, y), (px + 70, y - 62), (px + 112, y - 56), (px + 136, y - 78), (px + 168, y - 60), (px + 330, y - 76), (px + 470, y - 52), (px + 550, y), (px + 470, y + 52), (px + 330, y + 76), (px + 168, y + 60), (px + 136, y + 78), (px + 112, y + 56), (px + 70, y + 62)], True), "#c8b098", depth=14, shadow=4, width=3, edge="#4a3420")
            for wide, tone in ((17, edge), (11, gut)):
                c.line([(px + 100, y), (px + 300, y)], wide, tone)
                for s in (-1, 1):
                    c.line(smooth([(px + 300, y), (px + 340, y + s * 24), (px + 500, y + s * 20)]), wide, tone)
                    for a in range(140, 290, 34):
                        c.line([(px + a, y), (px + a - 7, y + s * 38)], wide * 0.72, tone)
                    for a in range(350, 490, 34):
                        c.line([(px + a, y + s * 24), (px + a + 3, y + s * 47)], wide * 0.72, tone)
            c.solid(smooth([(px + 300, y - 9), (px + 356, y - 11), (px + 384, y), (px + 356, y + 11), (px + 300, y + 9)], True), "#f4e0d0", depth=5, width=2.6, edge=edge)
            for s in (-1, 1):
                c.solid(ellipse(px + 88, y + s * 24, 9, 8), "#fdfaf0", depth=2, width=1.8, edge="#4a3420")
                c.solid(ellipse(px + 85, y + s * 24, 4, 5), "#1c1410", depth=1, width=1, edge="#1c1410")
        else:
            for s, a, b, d, e in ((-1, 50, 50, 130, 40), (1, 50, 50, 130, 40), (-1, 64, 6, 128, -44), (1, 64, 6, 128, -44)):
                path = smooth([(px + 293 + s * 36, py + 136), (px + 293 + s * (36 + a), py + 136 - b), (px + 293 + s * (36 + d), py + 136 - e)])
                c.line(path, 18, "#4a7a3a")
                c.line(path, 12, "#a8d08a")
            c.solid(smooth([(px + 246, py + 352), (px + 230, py + 250), (px + 232, py + 160), (px + 264, py + 116), (px + 322, py + 116), (px + 354, py + 160), (px + 356, py + 250), (px + 340, py + 352)], True), "#a8d08a", depth=12, shadow=4, width=3, edge="#4a7a3a")
            c.solid(smooth([(px + 276, py + 326), (px + 258, py + 250), (px + 262, py + 170), (px + 284, py + 108), (px + 302, py + 108), (px + 324, py + 170), (px + 328, py + 250), (px + 310, py + 326)], True), gut, depth=7, width=2.8, edge=edge)
    _letters(c, corners)
    return c.save(spec.asset_id)
