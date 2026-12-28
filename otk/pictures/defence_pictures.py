"""Inflamed skin, four immune cells at work and antibody levels after an injection.

Drawn with the illustration kit from ``otk.sets._support.defence_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from .illustration import INK, LEADER, Canvas, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

RED = "#c0392b"
GERM, VIRUS = "#6fa84e", "#d9702f"


def _germ(c: Canvas, x, y, angle, size=1.0) -> None:
    c.solid(place(rounded(-22, -9, 22, 9, 9), x, y, angle, size), GERM, depth=8 * size, shadow=1, width=2, edge="#3f6a26")
    for dx in (-10, 0, 10):
        c.line(place([(dx, -9), (dx + 2, -16)], x, y, angle, size), 2, "#3f6a26")
        c.line(place([(dx, 9), (dx + 2, 16)], x, y, angle, size), 2, "#3f6a26")


def _virus(c: Canvas, x, y, r=12) -> None:
    for k in range(9):
        a = math.radians(40 * k)
        c.line([(x + r * 0.8 * math.cos(a), y + r * 0.8 * math.sin(a)), (x + r * 1.5 * math.cos(a), y + r * 1.5 * math.sin(a))], 2.4, "#8a3f12")
        c.shape(ellipse(x + r * 1.55 * math.cos(a), y + r * 1.55 * math.sin(a), 2.8, 2.8), "#8a3f12", depth=0)
    c.solid(ellipse(x, y, r, r), VIRUS, depth=r * 0.8, width=1.8, edge="#8a3f12")


def _antibody(c: Canvas, x, y, angle, size=1.0, colour="#7a4fa3") -> None:
    c.line(place([(0, 0), (0, 22)], x, y, angle, size), 7 * size, colour)
    for side in (-1, 1):
        c.line(place([(0, 0), (side * 15, -17)], x, y, angle, size), 7 * size, colour)
        c.line(place([(side * 8, 0), (side * 20, -13)], x, y, angle, size), 4 * size, mix(colour, "#ffffff", 0.45))


def _neutrophil(c: Canvas, x, y, rx, ry, angle=0.0) -> None:
    c.solid(ellipse(x, y, rx, ry, angle), "#dfe6f6", depth=ry * 0.8, shadow=3, width=2.2, edge="#5b6a9a")
    turn = math.radians(angle)
    lobes = [(-0.42, -0.1), (0.0, 0.22), (0.42, -0.08)]
    spots = [(x + rx * u * math.cos(turn) - ry * v * math.sin(turn), y + rx * u * math.sin(turn) + ry * v * math.cos(turn)) for u, v in lobes]
    c.line(spots, 7, "#6b479e")
    for sx, sy in spots:
        c.solid(ellipse(sx, sy, ry * 0.36, ry * 0.36), "#7d55b0", depth=ry * 0.3, width=1.6)


def _macrophage(c: Canvas, x, y, size=1.0) -> None:
    ring = [(x + size * (72 + 13 * math.sin(5 * a + 1) + 6 * math.sin(9 * a)) * math.cos(a), y + size * (58 + 11 * math.sin(5 * a + 1)) * math.sin(a))
            for a in (2 * math.pi * k / 90 for k in range(90))]
    c.solid(ring, "#f4d9a4", depth=30 * size, shadow=4, width=2.6, edge="#a07a34")
    c.solid(blob(x - 16 * size, y - 6 * size, 26 * size, 20 * size, 0.08, 4), "#8c6bb8", depth=12 * size, width=1.8)


# ---- Q75: inflammation ------------------------------------------------------

def make_inflamed_skin(spec) -> Path:
    c = Canvas(1200, 860)
    c.shape(rounded(20, 190, 1180, 846, 24), "#fbe3d4", depth=0, shadow=6)
    # Skin in layers, broken where the splinter goes in.
    gap = (560, 650)
    for a, b in ((20, gap[0]), (gap[1], 1180)):
        c.shape([(a, 190), (b, 190), (b, 320), (a, 320)], "#f0b79a", depth=0)
        for row, (y, tall, fill) in enumerate(((190, 24, "#e8c9ae"), (214, 24, "#f2c4a4"), (238, 40, "#f4b896"), (278, 42, "#eda684"))):
            wide = 74 if row < 2 else 46
            n = round((b - a) / wide)
            for k in range(n):
                left = a + (b - a) * k / n
                c.solid(rounded(left + 1, y + 1, left + (b - a) / n - 1, y + tall - 1, 8), fill, depth=8, width=1.6, edge="#b3785a")
                if row > 1:
                    c.solid(ellipse(left + (b - a) / n / 2, y + tall / 2, 8, 8), "#a8604a", depth=4, width=1)
    c.solid([(536, 40), (566, 26), (640, 430), (628, 470), (612, 436)], "#a8743c", depth=14, shadow=5, width=2.8)
    for off in (0, 9):
        c.line([(556 + off, 60), (618 + off, 400)], 2, "#7a4f22", 0.6)
    for x, y, turn in ((584, 392, 30), (668, 378, -40), (690, 446, 20), (560, 470, 80), (654, 520, -20), (600, 540, 40), (738, 402, 70)):
        _germ(c, x, y, turn, 0.92)
    # A widened vessel; white cells squeeze out through its wall.
    c.shape([(20, 660), (1180, 660), (1180, 800), (20, 800)], "#e07a68", depth=0)
    c.shape([(20, 676), (1180, 676), (1180, 784), (20, 784)], "#f6c6bc", depth=0)
    for k in range(16):
        x = 20 + 72.5 * k
        for y in (660, 784):
            if not (y == 660 and 780 < x + 36 < 880):
                c.solid(rounded(x + 2, y, x + 70, y + 16, 7), "#e58f7e", depth=6, width=1.8, edge="#9c3f30")
    rng = Random(75)
    for k in range(13):
        x, y = 70 + 86 * k, 730 + rng.uniform(-24, 24)
        if not 760 < x < 900:
            c.solid(ellipse(x, y, 25, 17, rng.uniform(-40, 40)), "#d8483a", depth=11, shadow=1, width=1.6, edge="#7d1f16")
    c.arrow([(960, 822), (1110, 822)], 6, RED, 26)
    _neutrophil(c, 830, 668, 22, 50)
    _neutrophil(c, 806, 552, 46, 38)
    _neutrophil(c, 1010, 726, 40, 32)
    # A mast cell sheds its grains; a macrophage takes in bacteria.
    c.solid(blob(250, 480, 76, 62, 0.05, 6), "#c9dcf2", depth=30, shadow=4, width=2.6, edge="#4a6fa0")
    c.solid(ellipse(246, 480, 24, 21), "#7d6ab8", depth=12, width=1.8)
    for k in range(16):
        a, r = rng.uniform(0, 6.28), rng.uniform(34, 56)
        c.solid(ellipse(250 + 1.15 * r * math.cos(a), 480 + 0.92 * r * math.sin(a), 7, 7), "#2f5fa8", depth=4, width=1)
    for x, y in ((344, 500), (366, 540), (330, 560), (372, 590), (300, 586), (330, 616), (398, 566), (274, 612), (366, 632)):
        c.solid(ellipse(x, y, 6.5, 6.5), "#2f5fa8", depth=4, width=1)
    _macrophage(c, 976, 470, 1.18)
    _germ(c, 1012, 498, 20, 0.7)
    _germ(c, 946, 510, -30, 0.7)
    _germ(c, 872, 442, 10, 0.92)
    tips = {"skin": ((300, 256), (300, 96)), "mast_cell": ((206, 446), (96, 390)), "neutrophil": ((790, 574), (690, 620)), "macrophage": ((1040, 446), (1130, 380))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q76: four cells at work ------------------------------------------------

def _lymphocyte(c: Canvas, x, y, r, colour) -> None:
    c.solid(ellipse(x, y, r, r), colour, depth=r * 0.6, shadow=4, width=2.6)
    c.solid(ellipse(x, y, r * 0.66, r * 0.64), "#7d55b0", depth=r * 0.4, width=1.8)


def make_immune_cells(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        if part == "cytotoxic_t":                          # touches the infected cell and opens holes in it
            c.solid(rounded(px + 296, py + 92, px + 520, py + 340, 34), "#f6cfa8", depth=34, shadow=4, width=3, edge="#a87444")
            c.solid(ellipse(px + 430, py + 150, 38, 32), "#a8705a", depth=16, width=2)
            for x, y in ((366, 146), (380, 250), (440, 230), (478, 288), (408, 306)):
                _virus(c, px + x, py + y, 10)
            _lymphocyte(c, px + 178, py + 212, 82, "#8fc0e6")
            for dy in (-34, 0, 34):
                c.line([(px + 252, py + 212 + dy), (px + 278, py + 212 + dy)], 9, "#2f5f94")
                c.solid(rounded(px + 280, py + 203 + dy, px + 308, py + 221 + dy, 4), "#ffffff", depth=0, width=2.6, edge="#c0392b")
                c.solid(ellipse(px + 330, py + 212 + dy, 7, 7), RED, depth=4, width=1.2)
        elif part == "helper_t":                           # sends signals to two other cells
            _lymphocyte(c, px + 170, py + 206, 72, "#a5d6a0")
            _lymphocyte(c, px + 456, py + 118, 54, "#f0c98c")
            _lymphocyte(c, px + 456, py + 290, 54, "#8fc0e6")
            for sign in (-1, 1):
                for k in range(8):
                    t = 0.10 + 0.105 * k
                    c.solid(ellipse(px + 246 + 156 * t + (5 if k % 2 else -5), py + 206 + sign * (12 + 74 * t) + (7 if k % 2 else -7), 6.5, 6.5), "#3f8a4a", depth=4, width=1.2)
                c.arrow([(px + 330, py + 206 + sign * 26), (px + 388, py + 206 + sign * 58)], 5, LEADER, 20)
        elif part == "plasma_cell":                        # pours out antibodies that coat free viruses
            c.solid(ellipse(px + 164, py + 210, 96, 74, -10), "#f0c98c", depth=36, shadow=4, width=2.8)
            for k in range(4):
                c.line(smooth([(px + 172 + 14 * k, py + 156 + 6 * k), (px + 196 + 13 * k, py + 206), (px + 172 + 14 * k, py + 258 - 5 * k)]), 3.2, "#b97f34", 0.8)
            c.solid(ellipse(px + 122, py + 212, 40, 38), "#7d55b0", depth=18, width=2)
            for x, y, turn in ((290, 150, 60), (306, 214, 95), (286, 276, 130), (352, 100, 40), (352, 326, 150)):
                _antibody(c, px + x, py + y, turn)
            for x, y in ((432, 136), (460, 280)):
                _virus(c, px + x, py + y, 21)
                for a in (20, 110, 200, 290):
                    ax, ay = px + x + 49 * math.sin(math.radians(a)), py + y - 49 * math.cos(math.radians(a))
                    _antibody(c, ax, ay, a + 180 + 0, 0.8)
        else:                                              # wraps round a germ and takes it in
            x, y = px + 270, py + 210
            mouth = smooth([(x + 118, y - 96), (x + 176, y - 62), (x + 156, y - 34), (x + 96, y - 34), (x + 62, y), (x + 96, y + 36), (x + 158, y + 36), (x + 176, y + 66),
                            (x + 114, y + 98), (x + 10, y + 112), (x - 92, y + 88), (x - 134, y + 14), (x - 100, y - 76), (x + 4, y - 112)], True)
            c.solid(mouth, "#f4d9a4", depth=44, shadow=5, width=3, edge="#a07a34")
            c.solid(blob(x - 52, y - 24, 40, 32, 0.08, 4), "#8c6bb8", depth=18, width=2)
            for dx, dy, r in ((-16, 62, 27), (-76, 50, 21)):
                c.solid(ellipse(x + dx, y + dy, r, r), "#fdf6e4", depth=8, width=2, edge="#a07a34")
                _germ(c, x + dx, y + dy, 30, 0.62 if r > 24 else 0.45)
            _germ(c, x + 122, y + 1, 0, 1.2)
            _germ(c, x + 236, y - 58, 40, 1.1)
            _germ(c, x + 244, y + 66, -30, 1.1)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q77: antibodies after an injection -------------------------------------

def make_antibody_levels(spec) -> Path:
    from otk.sets._support.defence_diagrams import ANTIBODY_CURVES
    c = Canvas(1200, 800)
    x0, x1, y0, y1 = 130, 1040, 660, 80

    def at(week, value):
        return x0 + (x1 - x0) * week / 10, y0 + (y1 - y0) * value / 108
    for value in (25, 50, 75, 100):
        c.line([at(0, value), at(10, value)], 1.6, "#d5dbe2")
        c.text(x0 - 40, at(0, value)[1], str(value), 25, "#5b6876")
    c.text(x0 - 34, y0, "0", 25, "#5b6876")
    for week in range(11):
        c.line([at(week, 0), (at(week, 0)[0], y0 + 9)], 3, INK)
        c.text(at(week, 0)[0], y0 + 34, str(week), 25, "#5b6876")
    c.line([at(0, 108), at(0, 0), at(10, 0)], 4, INK)
    for week, words in ((1, "1st injection"), (5, "2nd injection")):
        c.line([at(week, 0), at(week, 104)], 2.6, "#8b98a6")
        c.text(at(week, 0)[0] + 90, 92, words, 23, "#5b6876")
    c.text(250, 34, "Antibody in blood (%)", 27)
    c.text((x0 + x1) / 2, 744, "Time (weeks)", 27)
    colours = {"one_vaccine": "#3f6fae", "two_vaccines": "#2f7d4f", "antiserum": "#c9762b", "salt_water": "#5b6876"}
    ends = {"salt_water": 42, "antiserum": -16, "one_vaccine": -34}
    for name in ("salt_water", "antiserum", "two_vaccines", "one_vaccine"):
        points = [at(k, v) for k, v in enumerate(ANTIBODY_CURVES[name])]
        if name == "antiserum":
            path = [points[0], at(1, 0), points[1]] + smooth(points[1:], steps=8)
        elif name == "two_vaccines":
            path = points[:2] + smooth(points[1:6], steps=8) + smooth(points[5:], steps=8)
        elif name == "one_vaccine":
            path = smooth(points[5:], steps=8)
        else:
            path = points
        c.line(path, 13, "#ffffff", 0.9)
        c.line(path, 7, colours[name])
        if name == "one_vaccine":                          # the first dose does the same in both
            c.line(points[:2] + smooth(points[1:6], steps=8), 7, colours[name])
        end = path[-1]
        c.line([end, (1086, end[1] + ends.get(name, 0))], 3, colours[name])
        c.badge(1108, end[1] + ends.get(name, 0), str(spec.parts.index(name) + 1), 25)
    return c.save(spec.asset_id)
