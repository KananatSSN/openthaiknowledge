"""Animal signals, Mendel's four steps, alleles on chromosomes, sorted peas and pea plants.

Drawn with the illustration kit from ``otk.sets._support.peapod_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.peapod_diagrams import CROSSES, PEAS

from .carpel_pictures import leaf, stem
from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

ARROW = "#3a4a60"
PURPLE, WHITE = "#a86ad0", "#fdfbf4"


def _dark(tone: str) -> str:
    return mix(tone, "#1c2430", 0.6)


# ---- Q76: signals ---------------------------------------------------------------------------------------------
def _bee(c, x, y, k, turn):
    for s in (-1, 1):
        for t, far in ((62, 42), (100, 32)):
            wing = place(smooth([(0, 0), (far * 0.5, -9), (far, 0), (far * 0.5, 9)], True), x, y, turn + 90 + s * t, k)
            c.solid(wing, "#e8f4fa", depth=2, width=1.8, edge="#5a7a90")
    c.solid(place(ellipse(0, 18, 14, 24), x, y, turn, k), "#f0b430", depth=6 * k, shadow=1, width=2.2, edge="#3a2410")
    for b in (10, 20, 30):
        c.line(place([(-12, b), (12, b)], x, y, turn, k), 4 * k, "#3a2410")
    c.solid(place(ellipse(0, -8, 11, 11), x, y, turn, k), "#c8842c", depth=4, width=2, edge="#3a2410")
    c.solid(place(ellipse(0, -23, 9, 8), x, y, turn, k), "#5a3a14", depth=3, width=2, edge="#241408")


def make_four_signals_between_animals(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        if part == "whale":
            c.solid(rounded(px + 1, py + 1, px + 575, py + 390, 23), "#4a94c4", depth=0, width=2, edge="#c3ced9")
            for x, y, k, s in ((px + 176, py + 214, 1.0, 1), (px + 482, py + 116, 0.5, -1)):
                body = [(118, 4), (84, -44), (10, -58), (-70, -30), (-118, -10), (-150, -40), (-164, -34), (-146, -4), (-166, 26), (-150, 32), (-114, 8), (-60, 26), (20, 48), (90, 38)]
                c.solid(smooth([(x + s * a * k, y + b * k) for a, b in body], True), "#3a5470", depth=17 * k, shadow=3, width=3, edge="#14202e")
                c.solid(smooth([(x + s * a * k, y + b * k) for a, b in [(112, 14), (60, 16), (0, 14), (-40, 22), (20, 44), (86, 36)]], True), "#dce8f0", depth=5 * k, width=2, edge="#5a7088")
                c.solid(smooth([(x + s * a * k, y + b * k) for a, b in [(40, 26), (20, 70), (-4, 84), (4, 40)]], True), "#2c4258", depth=4 * k, width=2.4, edge="#14202e")
                c.solid(ellipse(x + s * 76 * k, y - 2 * k, 5 * k, 5 * k), "#f4f8fa", depth=1, width=1.8, edge="#14202e")
            for k in range(4):
                r = 34 + 30 * k
                c.line([(px + 300 + r * math.cos(math.radians(t)) * 1.05, py + 196 + r * math.sin(math.radians(t))) for t in range(-58, 23, 5)], 7 - k, "#fdf4b0")
        elif part == "ants":
            c.solid(rounded(px + 1, py + 1, px + 575, py + 390, 23), "#ecdcb8", depth=0, width=2, edge="#c3ced9")
            path = smooth([(px + 60, py + 300), (px + 160, py + 210), (px + 270, py + 236), (px + 370, py + 160), (px + 470, py + 130)])
            c.line(path, 40, "#c8a0d8", alpha=0.45)
            for k in range(0, len(path), 2):
                c.solid(ellipse(path[k][0] + (7 if k % 4 else -7), path[k][1] + (5 if k % 4 else -6), 4, 4), "#a05ac0", depth=1, width=1, edge="#6a2a8a")
            for f in (0.08, 0.3, 0.52, 0.74):
                k = int(f * (len(path) - 1))
                (x, y), (d, e) = path[k], path[k + 1]
                t = math.degrees(math.atan2(e - y, d - x))
                for u in (-7, 2, 11):
                    for s in (-1, 1):
                        c.line(place([(u, s * 4), (u + (u - 2) * 0.5, s * 17), (u + (u - 2) * 0.9, s * 25)], x, y, t), 2.8, "#4a1c10")
                for s in (-1, 1):
                    c.line(place(smooth([(29, s * 4), (38, s * 12), (47, s * 10)]), x, y, t), 2.4, "#4a1c10")
                for u, r, q in ((-20, 15, 11), (3, 10, 7), (22, 10, 9)):
                    c.solid(place(ellipse(u, 0, r, q), x, y, t), "#a0402c", depth=4, shadow=1, width=2.2, edge="#4a1c10")
            c.solid(smooth([(px + 484, py + 84), (px + 520, py + 64), (px + 552, py + 92), (px + 546, py + 140), (px + 502, py + 150), (px + 476, py + 120)], True), "#e8404a", depth=9, shadow=3, width=2.8, edge="#6a0f1c")
            c.solid(ellipse(px + 52, py + 318, 46, 27), "#a87a4e", depth=9, shadow=2, width=2.8, edge="#5a3a1c")
            c.solid(ellipse(px + 52, py + 312, 15, 8), "#2a1a0c", depth=1, width=2, edge="#1a1008")
        elif part == "firefly":
            c.solid(rounded(px + 1, py + 1, px + 575, py + 390, 23), "#1c2c44", depth=0, width=2, edge="#c3ced9")
            for k in range(17):
                a = px + 24 + 33 * k
                far = 62 + 32 * math.sin(k * 1.9)
                c.solid(smooth([(a - 6, py + 386), (a - 3, py + 386 - far * 0.6), (a + 9 * math.sin(k), py + 386 - far), (a + 5, py + 386 - far * 0.5), (a + 7, py + 386)], True), "#2f5a3a", depth=2, width=1.6, edge="#14301c")
            for x, y, k, t in ((px + 200, py + 170, 1.5, -24), (px + 440, py + 232, 1.0, 26)):
                q = place([(0, 34)], x, y, t, k)[0]
                for r, al in ((74, 0.16), (52, 0.24), (32, 0.4)):
                    c.shape(ellipse(q[0], q[1], r * k, r * k), "#f4f08a", depth=0, alpha=al)
                for s in (-1, 1):
                    c.solid(place(smooth([(0, -6), (s * 36, -4), (s * 42, 18), (s * 14, 24)], True), x, y, t, k), "#c8d8e4", depth=2, width=1.8, edge="#5a7084")
                    for b in (-4, 6, 16):
                        c.line(place([(s * 11, b), (s * 22, b + 11)], x, y, t, k), 2.6, "#0f0c08")
                    c.line(place(smooth([(s * 4, -30), (s * 12, -44), (s * 22, -48)]), x, y, t, k), 2.4, "#c8a060")
                c.solid(place(smooth([(0, 48), (11, 38), (12, 20), (-12, 20), (-11, 38)], True), x, y, t, k), "#f8f460", depth=5, width=2.2, edge="#a8a010")
                for s in (-1, 1):
                    c.solid(place(smooth([(0, -12), (s * 13, -9), (s * 15, 12), (s * 7, 26), (0, 22)], True), x, y, t, k), "#4a3420", depth=4, width=2.2, edge="#0f0c08")
                c.solid(place(ellipse(0, -17, 12, 9), x, y, t, k), "#d86a4a", depth=4, width=2.2, edge="#0f0c08")
                c.solid(place(ellipse(0, -28, 7, 6), x, y, t, k), "#2a2018", depth=2, width=1.8, edge="#0f0c08")
        else:
            c.solid(rounded(px + 1, py + 1, px + 575, py + 390, 23), "#f0bc50", depth=0, width=2, edge="#c3ced9")
            for row in range(7):
                for col in range(10):
                    a, b = px + 38 + 56 * col + (28 if row % 2 else 0), py + 40 + 50 * row
                    if a < px + 548 and b < py + 362:
                        c.solid([(a + 28 * math.cos(math.radians(60 * j + 30)), b + 28 * math.sin(math.radians(60 * j + 30))) for j in range(6)], "#d89a30", depth=5, width=2.4, edge="#a86a14")
            for s in (-1, 1):
                loop = [(px + 288 + s * (72 - 72 * math.cos(math.radians(t))) * 1.05, py + 196 - s * 0 + 84 * math.sin(math.radians(t)) * -1) for t in range(-62, 246, 7)]
                c.arrow(loop, 6, "#fffbe8", 21)
            wag = [(px + 288 + (9 if k % 2 else -9), py + 262 - 15 * k) for k in range(9)]
            c.line([(px + 288, py + 276), *wag, (px + 288, py + 126)], 6, "#7a2c08")
            _bee(c, px + 288, py + 108, 1.25, 0)
            for a, b, t in ((108, 330, 40), (196, 340, 14), (386, 340, -16), (476, 322, -42)):
                _bee(c, px + a, py + b, 0.9, t)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- pea flowers and plants --------------------------------------------------------------------------------------
def _flower(c, x, y, tone, k=1.0):
    edge = "#4a1c70" if tone == PURPLE else "#8a8468"
    for s in (-1, 1):
        c.solid(smooth([(x, y + 14 * k), (x + s * 40 * k, y - 4 * k), (x + s * 44 * k, y - 42 * k), (x + s * 14 * k, y - 50 * k), (x, y - 34 * k)], True), tone, depth=6 * k, shadow=1, width=2.4, edge=edge)
    c.solid(smooth([(x, y - 22 * k), (x + 19 * k, y - 4 * k), (x + 13 * k, y + 19 * k), (x, y + 26 * k), (x - 13 * k, y + 19 * k), (x - 19 * k, y - 4 * k)], True), mix(tone, "#4a1c70", 0.25) if tone == PURPLE else "#f0ead4", depth=5 * k, width=2.2, edge=edge)


# ---- Q77: Mendel's steps ---------------------------------------------------------------------------------------------
def make_mendels_four_steps(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f6faf0")
    for part, (px, py) in zip(spec.parts, corners):
        if part == "pure":
            for row, tone in enumerate((PURPLE, WHITE)):
                y = py + 118 + 166 * row
                _flower(c, px + 120, y, tone, 1.15)
                c.arrow([(px + 180 + 26 * math.cos(math.radians(t)), y - 24 + 26 * math.sin(math.radians(t))) for t in range(-140, 121, 10)], 5, ARROW, 19)
                c.arrow([(px + 232, y), (px + 280, y)], 8, ARROW, 25)
                for k in range(4):
                    _flower(c, px + 326 + 66 * k, y, tone, 0.62)
            c.line([(px + 60, py + 202), (px + 548, py + 202)], 2, "#ccd8bc")
        elif part == "cross":
            for x, tone in ((px + 136, PURPLE), (px + 440, WHITE)):
                stem(c, smooth([(x, py + 364), (x + 4, py + 290), (x, py + 236)]), 8)
                leaf(c, x, py + 316, 70, 28, 24)
                leaf(c, x, py + 316, 70, 28, 156)
                _flower(c, x, py + 210, tone, 1.45)
            for k in range(3):
                c.line([(px + 432 + 8 * k, py + 218), (px + 430 + 10 * k, py + 186)], 3, "#7a8a3a")
            c.line([(px + 236, py + 60), (px + 380, py + 168)], 13, "#6a3c14")
            c.line([(px + 236, py + 60), (px + 380, py + 168)], 8, "#c88a4a")
            c.solid(place(smooth([(0, -11), (34, -8), (54, 0), (34, 8), (0, 11)], True), px + 376, py + 165, 37), "#f0d8a0", depth=4, width=2.4, edge="#6a3c14")
            for a, b in ((414, 190), (424, 200), (408, 204), (420, 184), (400, 192)):
                c.solid(ellipse(px + a, py + b, 5, 5), "#f8d030", depth=2, width=1.6, edge="#7a5a08")
            c.arrow(smooth([(px + 172, py + 136), (px + 206, py + 96), (px + 262, py + 92)]), 7, ARROW, 24)
        elif part == "selfing":
            x = px + 288
            stem(c, smooth([(x, py + 370), (x + 5, py + 300), (x, py + 236)]), 9)
            leaf(c, x, py + 330, 84, 32, 22)
            leaf(c, x, py + 330, 84, 32, 158)
            _flower(c, x, py + 206, PURPLE, 1.6)
            c.shape(smooth([(x - 26, py + 268), (x - 106, py + 210), (x - 104, py + 108), (x, py + 62), (x + 104, py + 108), (x + 106, py + 210), (x + 26, py + 268)], True), "#e4eef4", depth=6, alpha=0.42)
            c.outline(smooth([(x - 26, py + 268), (x - 106, py + 210), (x - 104, py + 108), (x, py + 62), (x + 104, py + 108), (x + 106, py + 210), (x + 26, py + 268)], True), 4, "#6a8496")
            c.line([(x - 30, py + 268), (x + 30, py + 268)], 8, "#b0503a")
            c.arrow([(x + 80 * math.cos(math.radians(t)), py + 178 + 70 * math.sin(math.radians(t))) for t in range(-140, -36, 6)], 7, ARROW, 24)
            c.text(px + 478, py + 170, "bag", 24)
            c.line([(px + 448, py + 170), (px + 396, py + 170)], 2.6, ARROW)
        else:
            for x0, tone, n, k in ((px + 78, PURPLE, 6, 0), (px + 384, WHITE, 2, 1)):
                c.solid(rounded(x0 - 22, py + 88, x0 + (250 if not k else 170), py + 292, 14), "#ffffff", depth=3, shadow=3, width=2.8, edge="#a8b89a")
                for j in range(n):
                    _flower(c, x0 + 32 + (82 * (j % 3) if not k else 84 * j), py + 148 + 92 * (j // 3) + (46 if k else 0), tone, 0.76)
            c.text(px + 192, py + 334, "705 purple", 26)
            c.text(px + 460, py + 334, "224 white", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q78: alleles ----------------------------------------------------------------------------------------------------------
def make_alleles_on_their_places(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f4f6fc")
    tones = {"A": "#e8902a", "a": "#3aa0a0", "B": "#8a5ad0", "b": "#d0508a"}

    def rod(x, y, tone, marks, half=134):
        c.solid(rounded(x - 25, y - half, x + 25, y - 34, 24), tone, depth=9, shadow=2, width=3, edge=_dark(tone))
        c.solid(rounded(x - 25, y - 26, x + 25, y + half, 24), tone, depth=9, shadow=2, width=3, edge=_dark(tone))
        c.solid(ellipse(x, y - 30, 14, 12), _dark(tone), depth=3, width=2, edge=_dark(tone))
        for letter, b in marks:
            c.solid(rounded(x - 26, y + b - 19, x + 26, y + b + 19, 6), tones[letter], depth=4, width=2.8, edge=_dark(tones[letter]))
            c.text(x, y + b, letter, 28, "#ffffff")
    for part, (px, py) in zip(spec.parts, corners):
        x, y = px + 300, py + 198
        if part == "parted":
            for s, letter, tone in ((-1, "A", "#a8c4e8"), (1, "a", "#f0b0c0")):
                c.solid(ellipse(x + s * 124, y, 100, 162), "#fdf4dc", depth=9, shadow=4, width=3.4, edge="#a88a40")
                rod(x + s * 124, y, tone, [(letter, 52)], 122)
        else:
            left, right = {"mixed": ([("A", 52)], [("a", 52)]), "alike": ([("A", 52)], [("A", 52)]), "two": ([("A", 14), ("B", 88)], [("a", 14), ("b", 88)])}[part]
            c.solid(ellipse(x, y, 176, 166), "#fdf4dc", depth=9, shadow=4, width=3.4, edge="#a88a40")
            rod(x - 62, y, "#a8c4e8", left)
            rod(x + 62, y, "#f0b0c0", right)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q79: peas ----------------------------------------------------------------------------------------------------------------
def make_sixteen_peas_sorted(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f6ee")
    for part, (px, py) in zip(spec.parts, corners):
        kinds = [kind for kind, n in enumerate(PEAS[part]) for _ in range(n)]
        c.solid(rounded(px + 86, py + 40, px + 520, py + 350, 26), "#c89a64", depth=9, shadow=5, width=3.4, edge="#5a3a14")
        c.solid(rounded(px + 102, py + 56, px + 504, py + 334, 18), "#ecd4ac", depth=5, width=2.4, edge="#8a6430")
        for k, kind in enumerate(kinds):
            x, y = px + 154 + 99 * (k % 4), py + 92 + 68 * (k // 4)
            tone, edge = ("#f4cc30", "#7a5a08") if kind < 2 else ("#7ab848", "#2a5210")
            if kind % 2 == 0:
                c.solid(ellipse(x, y, 28, 28), tone, depth=13, shadow=3, width=2.6, edge=edge)
            else:
                c.solid([(x + (27 + 3.4 * math.sin(5 * t + k)) * math.cos(t), y + (25 + 3.4 * math.sin(5 * t + k)) * math.sin(t)) for t in [math.radians(6 * j) for j in range(60)]], tone, depth=9, shadow=3, width=2.6, edge=edge)
                for a, b, d, e in ((-14, -8, 2, -14), (-6, 4, 14, -2), (-10, 14, 6, 12)):
                    c.line(smooth([(x + a, y + b), (x + (a + d) / 2, y + (b + e) / 2 + 5), (x + d, y + e)]), 3, edge)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q80: pea plants -------------------------------------------------------------------------------------------------------------
def make_sixteen_pea_plants_from_a_cross(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#eef6fa")
    for part, (px, py) in zip(spec.parts, corners):
        kinds = [kind for kind, n in enumerate(CROSSES[part][2:]) for _ in range(n)]
        for row in range(2):
            line = py + 188 + 178 * row
            c.solid(rounded(px + 66, line, px + 552, line + 15, 6), "#a87a4e", depth=3, width=2.2, edge="#5a3a1c")
            for col in range(8):
                kind = kinds[8 * row + col]
                x, tall = px + 100 + 60 * col, kind < 2
                far = 116 if tall else 40
                stem(c, smooth([(x, line), (x + 3, line - far * 0.5), (x, line - far)]), 4)
                for j in range(4 if tall else 2):
                    b = line - 13 - (24 if tall else 13) * j
                    for s in (-1, 1):
                        leaf(c, x, b, 24, 11, -24 if s > 0 else 204)
                _flower(c, x, line - far - 6, PURPLE if kind % 2 == 0 else WHITE, 0.44)
    x = 420
    _flower(c, x, 862, PURPLE, 0.56)
    c.text(x + 84, 857, "purple", 25)
    _flower(c, x + 250, 862, WHITE, 0.56)
    c.text(x + 326, 857, "white", 25, INK)
    _letters(c, corners)
    return c.save(spec.asset_id)
