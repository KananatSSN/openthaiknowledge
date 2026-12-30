"""One-celled life, homes of protists, fungus spores, bodies cut across and animals of the shore.

Drawn with the illustration kit from ``otk.sets._support.zoospore_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


def ring(x, y, rx, ry, start=0, stop=360, step=6):
    """Points along an ellipse from one angle to another."""
    return [(x + rx * math.cos(math.radians(t)), y + ry * math.sin(math.radians(t))) for t in range(start, stop + 1, step)]


def jellyfish(c, x, y, k=1.0):
    for n in range(9):
        a = x + (n - 4) * 24 * k
        c.line(smooth([(a, y + 6 * k), (a + 9 * k, y + 60 * k), (a - 9 * k, y + 110 * k), (a + 6 * k, y + (150 + 14 * (n % 3)) * k)]), 3.4 * k, "#8a5ab0")
    for n in (-1, 0, 1):
        c.tube(smooth([(x + n * 26 * k, y), (x + n * 34 * k + 8 * k, y + 50 * k), (x + n * 30 * k - 8 * k, y + 100 * k)]), 15 * k, "#e0a8d8", depth=4)
    c.solid(smooth([(x - 122 * k, y + 14 * k), (x - 108 * k, y - 56 * k), (x - 56 * k, y - 104 * k), (x, y - 116 * k), (x + 56 * k, y - 104 * k), (x + 108 * k, y - 56 * k), (x + 122 * k, y + 14 * k), (x + 80 * k, y + 3 * k), (x + 40 * k, y + 15 * k), (x, y + 3 * k), (x - 40 * k, y + 15 * k), (x - 80 * k, y + 3 * k)], True), "#d0a8e8", depth=20 * k, shadow=4, width=3.2, edge="#5a2a80")
    for s in (-1, 1):
        c.outline(ellipse(x + s * 29 * k, y - 50 * k, 19 * k, 14 * k), 4 * k, "#8a4ab0")


# ---- Q41: who has a nucleus? ------------------------------------------------------------------------------
def make_who_has_a_nucleus(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f4f8fa")

    def loop(x, y, rx, ry):
        pts = [(x + rx * (1 + 0.2 * math.sin(7 * t)) * math.cos(t), y + ry * (1 + 0.2 * math.sin(7 * t)) * math.sin(t)) for t in [math.radians(3 * k) for k in range(121)]]
        c.line(pts, 6, "#7a3a8a")
        c.line(pts, 3, "#c88ad8")

    def dots(spots, tone="#8a6a4a"):
        for a, b in spots:
            c.shape(ellipse(a, b, 4, 4), tone, depth=0)
    for part, (px, py) in zip(spec.parts, corners):
        x, y = px + 300, py + 200
        if part == "yeast":
            c.solid(ellipse(x + 146, y - 70, 74, 66), "#c8a860", depth=10, shadow=3, width=3, edge="#6a4a10")
            c.solid(ellipse(x + 142, y - 67, 62, 54), "#fdf2d4", depth=5, width=2, edge="#a88a40")
            c.solid(ellipse(x - 26, y + 8, 172, 146), "#c8a860", depth=14, shadow=4, width=3.4, edge="#6a4a10")
            c.solid(ellipse(x - 26, y + 8, 157, 131), "#fdf2d4", depth=9, width=2.4, edge="#a88a40")
            c.solid(ellipse(x - 72, y - 16, 53, 49), "#a898d8", depth=10, width=5, edge="#4a3a80")
            c.solid(ellipse(x - 62, y - 24, 16, 15), "#5a4896", depth=4, width=1.8, edge="#2c2058")
            c.solid(ellipse(x + 44, y + 54, 46, 40), "#cfe8f4", depth=6, width=2.8, edge="#4a84a4")
            for a, b, t in ((-88, 78, 20), (-14, 92, -10), (52, -34, 40)):
                c.solid(place(ellipse(0, 0, 27, 13), x + a, y + b, t), "#e8925a", depth=5, width=2.4, edge="#7a3410")
                c.line(place([(-16, -5), (-8, 6), (0, -6), (8, 6), (16, -5)], x + a, y + b, t), 2.4, "#7a3410")
        elif part == "bare":
            c.solid(smooth([(x - 158, y - 30), (x - 110, y - 104), (x - 20, y - 84), (x + 60, y - 120), (x + 140, y - 70), (x + 122, y + 6), (x + 164, y + 70), (x + 86, y + 118), (x, y + 84), (x - 84, y + 122), (x - 146, y + 62)], True), "#fbe4d0", depth=12, shadow=4, width=4.4, edge="#c08048")
            loop(x, y, 70, 40)
            dots([(x - 110, y - 50), (x - 96, y + 60), (x - 20, y - 58), (x + 60, y - 74), (x + 104, y - 26), (x + 112, y + 62), (x + 30, y + 74), (x - 120, y + 8), (x + 96, y + 20)])
        elif part == "green":
            c.solid(ellipse(x, y, 196, 146), "#4a8a8a", depth=14, shadow=4, width=3.4, edge="#123c3c")
            c.solid(ellipse(x, y, 181, 131), "#d4f0e4", depth=6, width=2.4, edge="#2a6a60")
            for k in (164, 144, 124):
                c.outline(ellipse(x, y, k, k * 0.71), 8, "#1c6a3a")
                c.outline(ellipse(x, y, k, k * 0.71), 4.6, "#5aba6a")
            loop(x, y, 60, 32)
            dots([(x - 78, y - 30), (x + 78, y + 28), (x - 70, y + 36), (x + 70, y - 34), (x, y + 60), (x + 4, y - 60)])
        else:
            for k in range(3):
                c.line(smooth([(x + 166, y - 14 + 14 * k), (x + 196, y - 40 + 34 * k), (x + 222, y - 10 + 20 * k), (x + 256, y - 44 + 40 * k)]), 4.6, "#7a5a2a")
            c.solid(rounded(x - 186, y - 90, x + 180, y + 90, 88), "#d8925a", depth=14, shadow=4, width=3.4, edge="#6a3410")
            c.solid(rounded(x - 171, y - 75, x + 165, y + 75, 74), "#fdeedd", depth=7, width=2.4, edge="#a8683a")
            loop(x - 10, y, 86, 34)
            dots([(x - 134, y - 24), (x - 126, y + 32), (x - 70, y - 54), (x + 20, y - 56), (x + 104, y - 38), (x + 128, y + 10), (x + 92, y + 48), (x - 20, y + 58), (x - 84, y + 54)])
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q42: homes of protists -----------------------------------------------------------------------------------
def make_where_four_protists_live(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#fdf2f0")

    def red(x, y, r=52):
        c.solid(ellipse(x, y, r, r), "#e0606a", depth=12, shadow=2, width=2.8, edge="#7a141c")
        c.solid(ellipse(x, y, r * 0.44, r * 0.44), "#f0a0a0", depth=4, width=1.4, edge="#c0505a")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "pond":
            c.solid(rounded(px, py, px + 576, py + 391, 24), "#d4ecf4", depth=0, width=2, edge="#c3ced9")
            for a, b, r in ((160, 130, 62), (330, 96, 52), (470, 190, 66), (270, 262, 70), (110, 304, 48), (430, 324, 46)):
                x, y = px + a, py + b
                c.solid(ellipse(x, y, r, r), "#e8f8d8", depth=8, shadow=3, width=4, edge="#4a8a3a")
                cup = ring(x, y, r * 0.84, r * 0.84, 35, 325, 10) + [(x + p, y + q) for p, q in [(r * 0.44 * math.cos(math.radians(t)), r * 0.44 * math.sin(math.radians(t))) for t in range(325, 34, -10)]]
                c.solid(cup, "#4aa83a", depth=7, width=2.4, edge="#1c5a14")
                c.solid(ellipse(x + r * 0.1, y, r * 0.24, r * 0.24), "#a898d8", depth=3, width=1.8, edge="#4a3a80")
            for a, b, r in ((60, 200, 8), (230, 170, 6), (380, 220, 9), (520, 74, 7), (350, 356, 6), (200, 366, 5)):
                c.solid(ellipse(px + a, py + b, r, r), "#f4fbfe", depth=2, width=1.8, edge="#7ab0c8")
        elif part == "inside":
            for a, b, r in ((120, 118, 50), (250, 82, 48), (112, 260, 52), (508, 92, 48), (512, 300, 50), (238, 330, 46)):
                red(px + a, py + b, r)
            x, y = px + 356, py + 204
            c.solid(ellipse(x, y, 118, 116), "#e87a80", depth=14, shadow=4, width=3.4, edge="#7a141c")
            for k in range(9):
                t = math.radians(40 * k)
                u, v = x + 66 * math.cos(t), y + 64 * math.sin(t)
                c.solid(place(ellipse(0, 0, 25, 14), u, v, 40 * k), "#8a78d0", depth=5, width=2.4, edge="#32285a")
                c.solid(place(ellipse(9, 0, 7, 7), u, v, 40 * k), "#4a2a80", depth=2, width=1.4, edge="#1c1440")
            c.solid(blob(x, y, 21, 19, 0.12, 4), "#5a3a1c", depth=4, width=2, edge="#2a1a0a")
        elif part == "between":
            for a, b, r in ((90, 130, 48), (240, 84, 46), (500, 90, 50), (110, 316, 50), (300, 330, 48), (506, 318, 50)):
                red(px + a, py + b, r)
            x, y = px + 306, py + 204
            top = [(-190, -8), (-130, -44), (-70, -10), (-10, -50), (50, -14), (106, -44), (160, -22)]
            low = [(-190, 2), (-120, 26), (-50, 34), (20, 30), (90, 20), (160, -10)]
            c.solid([(x + a, y + b) for a, b in smooth([(-178, 2), *((p, q - 20 * (k % 2)) for k, (p, q) in enumerate(top) if 0 < k < 6), (158, -10)])] + [(x + a, y + b) for a, b in reversed(smooth([(p, q - 22) for p, q in low]))], "#d8c8f0", depth=4, width=2.4, edge="#6a4a9a")
            c.solid([(x + a, y + b) for a, b in smooth([(-190, -4), (-120, -4), (-40, 2), (40, 0), (110, -10), (166, -20)])] + [(x + a, y + b) for a, b in reversed(smooth(low))], "#8a6ac0", depth=8, shadow=3, width=2.8, edge="#32185a")
            c.solid(ellipse(x - 10, y + 16, 25, 13), "#4a2a80", depth=5, width=2, edge="#1c1040")
            c.solid(ellipse(x - 148, y + 8, 7, 7), "#4a2a80", depth=2, width=1.6, edge="#1c1040")
            c.line(smooth([(x + 158, y - 18), (x + 192, y - 34), (x + 210, y + 2), (x + 244, y - 16)]), 4.6, "#6a4a9a")
        else:
            c.solid(rounded(px, py, px + 576, py + 391, 24), "#fbf6e4", depth=0, width=2, edge="#c3ced9")
            for k in range(8):
                a = px + 24 + 67 * k
                c.solid(rounded(a, py + 262, a + 62, py + 382, 9), "#f4b4a4", depth=7, width=2.6, edge="#8a4a3a")
                c.solid(ellipse(a + 31, py + 344, 14, 17), "#8a6ab0", depth=4, width=2, edge="#3a2456")
                for j in range(6):
                    c.line([(a + 8 + 9.4 * j, py + 262), (a + 8 + 9.4 * j, py + 247)], 4, "#c87a68")
            for a, b, t in ((130, 168, -10), (310, 158, 4), (474, 172, 12)):
                x, y = px + a, py + b
                for s in (-1, 1):
                    for dx, dy, ex, ey in ((40, -34, 74, -66), (44, 6, 84, 2), (20, 58, 46, 88), (6, 66, 12, 100)):
                        c.line(place(smooth([(s * dx, dy), (s * (dx + ex) / 2 + 6 * s, (dy + ey) / 2 + 6), (s * ex, ey)]), x, y, t), 3.6, "#2a6a5a")
                c.solid(place(smooth([(0, -72), (44, -54), (52, -10), (28, 44), (0, 74), (-28, 44), (-52, -10), (-44, -54)], True), x, y, t), "#8ad0b8", depth=11, shadow=3, width=3, edge="#1c5a4a")
                for s in (-1, 1):
                    c.solid(place(ellipse(s * 20, -26, 14, 18), x, y, t), "#ffffff", depth=3, width=2.4, edge="#1c5a4a")
                    c.shape(place(ellipse(s * 20, -25, 6, 8), x, y, t), "#14342a", depth=0)
                c.line(place([(-12, 16), (12, 20)], x, y, t), 4, "#1c5a4a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q43: spores of fungi -------------------------------------------------------------------------------------------
def make_spores_that_swim_or_drift(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f6f0")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "swim":
            c.solid(rounded(px, py, px + 576, py + 391, 24), "#d8edf6", depth=0, width=2, edge="#c3ced9")
            x, y = px + 160, py + 230
            for t in (60, 84, 110):
                c.line(smooth([(x, y + 60), (x + 60 * math.cos(math.radians(t)), y + 100), (x + 100 * math.cos(math.radians(t)), y + 140)]), 5, "#8a6a3a")
            c.solid(ellipse(x, y, 84, 82), "#e8c078", depth=13, shadow=3, width=3.2, edge="#6a4a10")
            c.solid(rounded(x + 46, y - 100, x + 88, y - 46, 14), "#e8c078", depth=5, width=2.8, edge="#6a4a10")
            for a, b in ((-40, -24), (-6, -44), (32, -30), (-44, 18), (-6, 0), (34, 10), (-20, 44), (20, 46), (62, -70)):
                c.solid(ellipse(x + a, y + b, 14, 14), "#fbf0d0", depth=4, width=2, edge="#8a6a2a")
            for a, b, t in ((330, 110, -20), (440, 190, 12), (330, 250, 30), (470, 306, -8)):
                c.line(place(smooth([(-14, 0), (-40, -12), (-66, 11), (-92, -9), (-114, 5)]), px + a, py + b, t), 4.4, "#6a4a10")
                c.solid(place(smooth([(28, 0), (14, -18), (-10, -15), (-19, 0), (-10, 15), (14, 18)], True), px + a, py + b, t), "#fbe4a8", depth=7, shadow=2, width=2.8, edge="#6a4a10")
                c.solid(place(ellipse(4, 0, 8, 8), px + a, py + b, t), "#8a6ab0", depth=3, width=1.6, edge="#3a2456")
        elif part == "ball":
            c.solid(rounded(px + 40, py + 350, px + 536, py + 372, 9), "#d8a868", depth=5, width=2.6, edge="#6a4218")
            for a, h, r in ((170, 190, 46), (306, 118, 60), (440, 204, 42)):
                c.line([(px + a, py + 350), (px + a, py + h)], 11, "#8a8a94")
                c.line([(px + a, py + 350), (px + a, py + h)], 6, "#e8e8ee")
                for s in (-1, 1):
                    c.line(smooth([(px + a, py + 346), (px + a + s * 20, py + 366), (px + a + s * 44, py + 382)]), 4, "#8a8a94")
                c.solid(ellipse(px + a, py + h, r, r), "#5a5a66", depth=10, shadow=3, width=3, edge="#1c1c26")
                c.solid(ellipse(px + a, py + h, r - 9, r - 9), "#d8d8e0", depth=3, width=1.8, edge="#3a3a46")
                for k in range(26):
                    t, q = 2.4 * k, (r - 15) * math.sqrt((k + 0.5) / 26)
                    c.shape(ellipse(px + a + q * math.cos(t), py + h + q * math.sin(t), 4.6, 4.6), "#2a2a34", depth=1)
            c.line([(px + 60, py + 348), (px + 520, py + 348)], 6, "#c8c8d0")
        elif part == "sack":
            for k, a in enumerate((130, 230, 330, 430)):
                x = px + a + 14
                c.solid(smooth([(x, py + 48), (x + 33, py + 80), (x + 35, py + 250), (x + 15, py + 350), (x - 15, py + 350), (x - 35, py + 250), (x - 33, py + 80)], True), "#fbe0b8", depth=8, shadow=2, width=3, edge="#8a5a20")
                for j in range(8):
                    c.solid(place(ellipse(0, 0, 21, 11.5), x, py + 82 + 28 * j, -20 if j % 2 else 20), "#c8642a", depth=5, width=2, edge="#5a2408")
            for a in (80, 194, 294, 394, 508):
                c.line([(px + a, py + 356), (px + a, py + 96)], 8, "#a8885a")
                c.line([(px + a, py + 356), (px + a, py + 96)], 4, "#f0dcb8")
            c.solid(rounded(px + 50, py + 346, px + 540, py + 372, 11), "#d8a868", depth=5, width=2.8, edge="#6a4218")
        else:
            c.solid(rounded(px + 50, py + 326, px + 540, py + 372, 11), "#e0b8a0", depth=6, width=2.8, edge="#7a4a34")
            for a in (146, 302, 456):
                x = px + a
                for s, q in ((-1.5, 20), (-0.5, 4), (0.5, 4), (1.5, 20)):
                    tip = (x + s * 36, py + 96 + q)
                    c.line([(x + s * 20, py + 160), tip], 7, "#7a4a34")
                    c.line([(x + s * 20, py + 160), tip], 3.4, "#f4dccc")
                    c.solid(ellipse(tip[0], tip[1] - 14, 15, 18), "#8a4a2a", depth=6, shadow=2, width=2.4, edge="#3a1a0a")
                c.solid(smooth([(x - 40, py + 168), (x - 26, py + 146), (x + 26, py + 146), (x + 40, py + 168), (x + 30, py + 260), (x + 17, py + 330), (x - 17, py + 330), (x - 30, py + 260)], True), "#f4dccc", depth=10, shadow=2, width=3, edge="#7a4a34")
                c.solid(ellipse(x, py + 224, 11, 11), "#a898d8", depth=3, width=1.8, edge="#4a3a80")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q46: bodies cut across -------------------------------------------------------------------------------------------
def make_four_bodies_cut_across(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c)
    outer, muscle, gut, space = "#5a9ad8", "#e0505a", "#f0c840", "#fbfdfe"
    for part, (px, py) in zip(spec.parts, corners):
        x, y = px + 306, py + 200
        rx, ry = (204, 158) if part != "packed" else (222, 122)
        c.solid(ellipse(x, y, rx, ry), outer, depth=10, shadow=5, width=3.2, edge=_dark(outer))
        if part == "two":
            c.solid(ellipse(x, y, rx - 24, ry - 24), "#e8dcf4", depth=2, width=2, edge="#8a7aa8")
            c.solid(ellipse(x, y, rx - 70, ry - 66), gut, depth=6, width=2.8, edge=_dark(gut))
            c.solid(ellipse(x, y, rx - 96, ry - 92), space, depth=5, width=2.4, edge=_dark(gut))
            continue
        c.solid(ellipse(x, y, rx - 24, ry - 24), muscle, depth=6, width=2.4, edge=_dark(muscle))
        if part == "packed":
            c.solid(ellipse(x, y, rx - 40, ry - 40), "#f0a0a0", depth=3, width=1.6, edge=_dark(muscle))
            for k in range(74):
                t, q = 2.4 * k, math.sqrt((k + 0.5) / 74)
                a, b = x + (rx - 52) * q * math.cos(t), y + (ry - 50) * q * math.sin(t)
                if ((a - x) / 80) ** 2 + ((b - y) / 46) ** 2 > 1:
                    c.solid(ellipse(a, b, 11, 9), "#f8c8c4", depth=3, width=1.6, edge="#b0505a")
        else:
            c.solid(ellipse(x, y, rx - 50, ry - 48), space, depth=6, width=2.4, edge=_dark(muscle))
            if part == "full":
                for s in (-1, 1):
                    c.line([(x, y + s * 46), (x, y + s * (ry - 44))], 9, _dark(muscle))
                    c.line([(x, y + s * 46), (x, y + s * (ry - 44))], 5, muscle)
                c.solid(ellipse(x, y, 82, 66), muscle, depth=6, width=2.6, edge=_dark(muscle))
        g = (62, 48) if part != "packed" else (68, 35)
        c.solid(ellipse(x, y, *g), gut, depth=6, width=2.8, edge=_dark(gut))
        c.solid(ellipse(x, y, g[0] - 21, g[1] - 19), "#fbf8ec", depth=4, width=2, edge=_dark(gut))
    for a, tone, word, off in ((104, outer, "outer layer", 92), (404, muscle, "muscle layer", 104), (712, gut, "gut layer", 80), (964, "#e8dcf4", "jelly", 54)):
        c.solid(rounded(a - 20, 842, a + 20, 872, 7), tone, depth=4, width=2.4, edge=_dark(tone))
        c.text(a + off + 14, 857, word, 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q47: animals of the shore --------------------------------------------------------------------------------------------
def make_four_animals_of_the_shore(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#e4f1f7")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "jelly":
            jellyfish(c, px + 306, py + 162, 1.16)
        elif part == "bristle":
            path = smooth([(px + 80, py + 250), (px + 150, py + 160), (px + 260, py + 150), (px + 330, py + 230), (px + 430, py + 262), (px + 520, py + 176)])
            for k in range(2, len(path) - 2, 3):
                (a, b), (d, e) = path[k], path[k + 1]
                t = math.degrees(math.atan2(e - b, d - a))
                for s in (-1, 1):
                    c.solid(place(smooth([(-9, s * 24), (-4, s * 42), (6, s * 46), (9, s * 24)], True), a, b, t), "#e8a090", depth=3, width=2, edge="#7a3a2c")
                    for j in (-5, 2, 8):
                        c.line(place([(j, s * 42), (j - 3, s * 58)], a, b, t), 2.4, "#5a3a1c")
            c.tube(path, 48, "#c8604a", depth=13, shadow=4)
            for k in range(2, len(path) - 2, 3):
                (a, b), (d, e) = path[k], path[k + 1]
                c.line(place([(0, -23), (0, 23)], a, b, math.degrees(math.atan2(e - b, d - a))), 2.8, "#6a2214")
            a, b = path[-1]
            c.solid(ellipse(a, b, 28, 26), "#c8604a", depth=8, width=2.8, edge="#6a2214")
            for t in (-90, -60, -24, 6):
                c.line(place(smooth([(20, 0), (38, -4), (52, 3)]), a, b, t), 4, "#6a2214")
            for q in (-10, 8):
                c.solid(ellipse(a + 8, b + q - 4, 4.6, 4.6), "#1c1410", depth=1, width=1, edge="#1c1410")
        elif part == "smooth":
            c.solid(rounded(px, py, px + 576, py + 391, 24), "#f4ead8", depth=0, width=2, edge="#c3ced9")
            for k in range(30):
                a, b = px + 24 + 528 * (k * 0.7549 % 1), py + 24 + 342 * (k * 0.5698 % 1)
                c.solid(blob(a, b, 12 + k % 6, 9 + k % 5, 0.15, k), ("#d8bc90", "#c8a474", "#e4d0ac")[k % 3], depth=3, width=1.6, edge="#a08458")
            path = smooth([(px + 80, py + 210), (px + 150, py + 110), (px + 240, py + 130), (px + 290, py + 230), (px + 370, py + 290), (px + 460, py + 230), (px + 516, py + 130)])
            n = len(path)
            left, right = [], []
            for k in range(n - 1):
                (a, b), (d, e) = path[k], path[k + 1]
                far = math.hypot(d - a, e - b) or 1
                w = 25 * min(1.0, 3.2 * k / n + 0.05, 5 * (n - 1 - k) / n + 0.3)
                left.append((a - (e - b) / far * w, b + (d - a) / far * w))
                right.append((a + (e - b) / far * w, b - (d - a) / far * w))
            c.solid([*left, *reversed(right)], "#f4eef0", depth=12, shadow=5, width=3, edge="#7a5a6a")
            c.line(path[8:-6], 9, "#d8b0a0")
        else:
            x, y = px + 306, py + 208
            for k in range(44):
                t = math.radians(360 / 44 * k)
                far = 176 if k % 2 else 154
                c.line([(x + 96 * math.cos(t), y + 90 * math.sin(t)), (x + far * math.cos(t), y + far * 0.96 * math.sin(t))], 7, "#2a1440")
                c.line([(x + 96 * math.cos(t), y + 90 * math.sin(t)), (x + (far - 5) * math.cos(t), y + (far - 5) * 0.96 * math.sin(t))], 3.4, "#8a5ab0")
            c.solid(ellipse(x, y, 112, 106), "#6a3a90", depth=24, shadow=5, width=3.4, edge="#2a1440")
            for k in range(5):
                for s in (-7, 7):
                    for j in range(5):
                        t = math.radians(72 * k - 90 + s)
                        c.solid(ellipse(x + (26 + 17 * j) * math.cos(t), y + (25 + 16 * j) * math.sin(t), 4.4, 4.4), "#e0c0f0", depth=2, width=1.2, edge="#2a1440")
            c.solid(ellipse(x, y, 11, 11), "#e0c0f0", depth=3, width=1.8, edge="#2a1440")
    _letters(c, corners)
    return c.save(spec.asset_id)
