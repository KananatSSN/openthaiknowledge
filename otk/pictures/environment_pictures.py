"""Climate, pond, haemoglobin, shivering and animal-behaviour plates, drawn with the illustration kit.

The specs are in ``otk.sets._support.environment_diagrams``. Every picture is original.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from otk.sets._support.environment_diagrams import CLIMATES

from .homeostasis_pictures import _half_brain
from .illustration import INK, Canvas, Point, blob, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels
from .transport_pictures import _way

GRASS = "#93bf62"


# ---- Q101: climate graphs ---------------------------------------------------

def make_climate_graphs(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for (x, y), part in zip(corners, spec.parts):
        warmth, rain = CLIMATES[part]
        x0, x1, top, foot = x + 136, x + 506, y + 70, y + 334
        for k in range(5):
            level = foot - (foot - top) * k / 4
            c.line([(x0, level), (x1, level)], 1.6 if k != 2 else 2.4, "#d5dde5" if k != 2 else "#aab6c2")
            c.text(x0 - 28, level, str(-40 + 20 * k).replace("-", "−"), 20, "#b3263a")
            c.text(x1 + 30, level, str(100 * k), 20, "#23639a")
        step = (x1 - x0) / 12
        for k, fall in enumerate(rain):
            if fall:
                left = x0 + step * k + 4
                tall = max((foot - top) * fall / 400, 2.5)
                c.solid(rounded(left, foot - tall, left + step - 8, foot, min(4, tall / 2)), "#5aa0d6", depth=8, width=1.4)
            c.text(x0 + step * (k + 0.5), foot + 20, "JFMAMJJASOND"[k], 18)
        path = [(x0 + step * (k + 0.5), foot - (foot - top) * (t + 40) / 80) for k, t in enumerate(warmth)]
        c.line(smooth(path), 9, "#ffffff", 0.9)
        c.line(smooth(path), 5, "#c8352c")
        for point in path:
            c.solid(ellipse(*point, 5.5, 5.5), "#ffffff", depth=0, width=2.6, edge="#c8352c")
        c.line([(x0, foot), (x1, foot)], 3, INK)
        c.text(x0 - 26, y + 36, "°C", 23, "#b3263a")
        c.text(x1 + 26, y + 36, "mm", 23, "#23639a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q102: a pond that is fed too much --------------------------------------

def _fish(c: Canvas, x: float, y: float, size: float, colour: str, dead: bool = False, left: bool = False) -> None:
    turn = 180 if dead else 0
    flip = -1 if left != dead else 1

    def at(points):
        return place([(px * flip, py) for px, py in points], x, y, turn, size)
    c.solid(at([(-34, 0), (-62, -20), (-54, 0), (-62, 20)]), mix(colour, "#26323f", 0.15), depth=6 * size, width=1.6)
    c.solid(at(smooth([(-10, -16), (6, -32), (22, -14)])), mix(colour, "#26323f", 0.15), depth=5 * size, width=1.6)
    c.solid(at(smooth([(-40, 0), (-14, -18), (20, -17), (44, 0), (20, 17), (-14, 18)], True)), colour, depth=14 * size, width=2)
    ex, ey = at([(28, -4)])[0]
    if dead:
        for a in (45, 135):
            c.line(place([(-5, 0), (5, 0)], ex, ey, a, size), 2.4, INK)
    else:
        c.shape(ellipse(ex, ey, 4.6 * size, 4.6 * size), "#ffffff", depth=0)
        c.shape(ellipse(ex, ey, 2.7 * size, 2.7 * size), INK, depth=0)


def _weed(c: Canvas, x: float, y: float, tall: float, colour: str) -> None:
    c.line(smooth([(x, y), (x - 7, y - tall * 0.35), (x + 6, y - tall * 0.7), (x, y - tall)]), 4, mix(colour, "#26323f", 0.2))
    for k in range(int(tall / 15)):
        side = 1 if k % 2 else -1
        c.solid(place(ellipse(13, 0, 14, 5), x, y - 12 - 15 * k, -28 if side > 0 else 208), colour, depth=4, width=1.2)


def _pond(c: Canvas, x: float, y: float, kind: str) -> None:
    water = {"clear": "#8fd0ee", "feeding": "#8fcbe0", "bloom": "#7fae7a", "rotting": "#8d8a5c"}[kind]
    c.shape(rounded(x + 2, y + 98, x + 574, y + 389, 22), "#a87f5c", depth=0)
    c.shape([(x + 2, y + 96), (x + 574, y + 96), (x + 574, y + 122), (x + 2, y + 122)], "#eaf4fb", depth=0)
    c.shape([(x + 3, y + 112), (x + 573, y + 112), (x + 573, y + 136), (x + 3, y + 136)], GRASS, depth=8)
    basin = [(x + 60, y + 128), *smooth([(x + 74, y + 200), (x + 118, y + 300), (x + 210, y + 346), (x + 340, y + 350),
                                         (x + 450, y + 312), (x + 498, y + 210), (x + 514, y + 128)])]
    c.solid(basin, water, depth=20, light=0.3, shade=0.3, width=3, edge="#5f452f")
    c.line([(x + 62, y + 131), (x + 512, y + 131)], 5, mix(water, "#ffffff", 0.55))
    if kind in ("clear", "feeding"):
        for px, tall in ((160, 92), (196, 116), (400, 108), (436, 76), (300, 62)):
            _weed(c, x + px, y + (338 if 180 < px < 420 else 318), tall, "#4f9a4a")
        _fish(c, x + 262, y + 206, 0.92, "#e58f3a")
        _fish(c, x + 366, y + 258, 0.72, "#5f8fc9", left=True)
    if kind == "feeding":
        c.solid(smooth([(x + 520, y + 128), (x + 512, y + 62), (x + 526, y + 34), (x + 562, y + 34), (x + 568, y + 62), (x + 566, y + 128)]),
                "#f2ead4", depth=14, shadow=2, width=2.2, edge="#8f7a4e")
        c.text(x + 540, y + 84, "NPK", 19, "#3f7a2e")
        rng = Random(4)
        for _ in range(36):
            t = rng.random()
            c.solid(ellipse(x + 506 - 170 * t + rng.uniform(-14, 14), y + 118 + 118 * t ** 1.5 + rng.uniform(-14, 14), 4.6, 4.6),
                    "#ffffff", depth=3, width=1.3, edge="#7d5bb0")
    if kind == "bloom":
        rng = Random(6)
        for _ in range(330):
            depth = rng.random() ** 2.4 * 120
            px = rng.uniform(72 + depth * 0.28, 502 - depth * 0.2)
            c.solid(ellipse(x + px, y + 134 + depth, 6.5, 5.5), rng.choice(("#4f9f35", "#6cba44", "#3f8a2e")), depth=4, width=0.9)
        for px, tall in ((196, 52), (400, 46)):
            _weed(c, x + px, y + 336, tall, "#a7a35a")
        _fish(c, x + 290, y + 294, 0.72, "#5f8fc9")
    if kind == "rotting":
        rng = Random(8)
        for _ in range(120):
            px, py = rng.uniform(120, 460), 344 - abs(rng.gauss(0, 34))
            if ((px - 290) / 190) ** 2 + ((py - 180) / 172) ** 2 < 1:
                c.solid(ellipse(x + px, y + py, 5, 4), rng.choice(("#5d5230", "#6f6a35", "#4a4128")), depth=3, width=0.8)
        for _ in range(60):
            px, py = rng.uniform(150, 440), rng.uniform(190, 320)
            c.tube(place([(-5, 0), (5, 0)], x + px, y + py, rng.uniform(0, 180)), 5, "#e6d9f0", depth=3)
        _fish(c, x + 210, y + 128, 0.86, "#b9b29a", dead=True)
        _fish(c, x + 372, y + 130, 0.72, "#a9b0b8", dead=True, left=True)
    c.outline(rounded(x, y, x + 576, y + 391, 24), 2, "#c3ced9")


def make_pond_changes(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eaf4fb")
    for corner, part in zip(corners, spec.parts):
        _pond(c, *corner, part)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q103: what haemoglobin carries -----------------------------------------

def _molecule(c: Canvas, x: float, y: float, atoms: str, turn: float = 0) -> None:
    looks = {"O": ("#d8382e", 15, "#ffffff"), "C": ("#4a525c", 15, "#ffffff")}
    for k, atom in enumerate(atoms):
        px, py = place([((k - (len(atoms) - 1) / 2) * 23, 0)], x, y, turn)[0]
        colour, r, ink = looks[atom]
        c.solid(ellipse(px, py, r, r), colour, depth=10, shadow=2, width=1.8)
        c.text(px, py, atom, 17, ink)


def _haemoglobin(c: Canvas, x: float, y: float, gas: str) -> None:
    tones = {"oxygen": ("#e8786c", "#ee9a8c"), "monoxide": ("#e0628a", "#ea8cab"), "dioxide": ("#a87a9c", "#bb95b2"),
             "empty": ("#8f6f94", "#a78bac")}[gas]
    for k, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        px, py = x + 80 * sx, y + 74 * sy
        c.solid(blob(px, py, 92, 84, 0.06, 11 + k), tones[k % 2 if sy < 0 else 1 - k % 2], depth=38, shadow=5, width=2.6)
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        hx, hy = x + 74 * sx, y + 66 * sy
        c.solid(place(rounded(-34, -23, 34, 23, 9), hx, hy, 18 * sx * sy), "#7d1f24", depth=9, width=2)
        c.solid(ellipse(hx, hy, 14, 14), "#f0b43c", depth=8, width=1.8, edge="#8a5a10")
        c.text(hx, hy, "Fe", 14)
        if gas in ("oxygen", "monoxide"):
            _molecule(c, hx + 34 * sx, hy + 36 * sy, "OO" if gas == "oxygen" else ("CO" if sx > 0 else "OC"), 40 * sx * sy)
        if gas == "dioxide":
            ex, ey = x + 200 * sx, y + 74 * sy
            c.line([(x + 146 * sx, y + 74 * sy), (ex + 8 * sx, ey)], 7, "#33293d")
            _molecule(c, ex + 8 * sx, ey, "OCO", 90)


def make_haemoglobin_gases(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for (x, y), part in zip(corners, spec.parts):
        _haemoglobin(c, x + 300, y + 196, part)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q104: from cold skin to shivering --------------------------------------

def _flake(c: Canvas, x: float, y: float, r: float) -> None:
    for k in range(6):
        a = math.pi * k / 3
        tip = (x + r * math.cos(a), y + r * math.sin(a))
        c.line([(x, y), tip], 3.4, "#4f9fd6")
        for side in (-0.7, 0.7):
            mid = (x + 0.6 * r * math.cos(a), y + 0.6 * r * math.sin(a))
            c.line([mid, (mid[0] + 0.32 * r * math.cos(a + side), mid[1] + 0.32 * r * math.sin(a + side))], 2.8, "#4f9fd6")


def make_shiver_path(spec) -> Path:
    c = Canvas(1200, 860)
    _half_brain(c, 600, 150, 1.75)
    # The skin, cut to show its layers.
    c.solid(rounded(50, 560, 400, 800, 12), "#f6d79a", depth=16, shadow=6, edge="#b08a4a", width=2.6)
    c.shape([(52, 566), (398, 566), (398, 700), (52, 700)], "#f0b7a0", depth=0)
    c.solid([(50, 562), *smooth([(50, 612), (92, 624), (134, 610), (176, 624), (218, 610), (260, 624), (302, 610), (344, 624), (400, 612)]),
             (400, 562)], "#e39c84", depth=10, width=2, edge="#a85843")
    c.shape(rounded(50, 552, 400, 570, 6), "#f6d6c4", depth=6)
    for px, py in ((92, 744), (156, 760), (222, 742), (290, 760), (352, 744), (120, 782), (256, 782), (330, 786)):
        c.solid(ellipse(px, py, 29, 21), "#fbe9ae", depth=10, width=1.6, edge="#c9a24e")
    for x, y, r in ((96, 486, 26), (176, 440, 20), (238, 500, 24), (320, 452, 26)):
        _flake(c, x, y, r)
    # The spinal cord, cut across.
    c.solid(ellipse(610, 650, 118, 92), "#f7edd4", depth=24, shadow=6, edge="#a8906a", width=3)
    horn = [(-14, -10), (-40, -56), (-58, -50), (-44, -4), (-62, 40), (-34, 56), (-12, 14)]
    grey = [*horn, *((-px, py) for px, py in reversed(horn))]
    c.solid(place(smooth(grey, True), 610, 650), "#c9a5a8", depth=12, width=2)
    # A muscle with its fibres.
    muscle = smooth([(830, 690), (900, 616), (1000, 596), (1096, 626), (1160, 690), (1096, 752), (1000, 782), (900, 762)], True)
    c.solid(muscle, "#c9483e", depth=40, shadow=6, width=3)
    for k in range(-3, 4):
        c.line(smooth([(862, 690 + 5 * k), (930, 690 + 20 * k), (1000, 690 + 23 * k), (1070, 690 + 20 * k), (1132, 690 + 5 * k)]), 2.6,
               "#8f2a24", 0.8)
    for side in (-1, 1):                    # it trembles
        for k in range(2):
            c.line(smooth([(936, 690 + side * (118 + 16 * k)), (968, 690 + side * (128 + 16 * k)), (1000, 690 + side * (118 + 16 * k)),
                           (1032, 690 + side * (128 + 16 * k)), (1064, 690 + side * (118 + 16 * k))]), 4, "#8b98a6")
    sense, act = "#2f6fb5", "#d9822b"

    def nerve(points, colour):
        path = smooth(points)
        c.line(path, 15, mix(colour, "#1c2430", 0.4))
        c.tube(path, 10, colour, depth=6)
    nerve([(208, 596), (214, 660), (330, 676), (440, 610), (520, 588), (572, 612)], sense)
    nerve([(572, 612), (556, 540), (572, 440), (612, 330), (622, 262), (600, 200)], sense)
    nerve([(616, 198), (646, 262), (644, 330), (668, 440), (672, 540), (656, 688)], act)
    nerve([(656, 688), (730, 716), (800, 700), (872, 690)], act)
    c.solid(ellipse(208, 594, 13, 16), sense, depth=7, width=2.2)
    for px, py in ((572, 612), (656, 688)):
        c.solid(ellipse(px, py, 11, 11), "#ffffff", depth=4, width=2.6)
    _way(c, [(494, 520), (524, 400)], "#8b98a6", 6, 24)
    _way(c, [(726, 400), (742, 520)], "#8b98a6", 6, 24)
    places = {"skin": ((208, 590), (36, 640)), "sensory_nerve": ((400, 640), (450, 750)), "hypothalamus": ((586, 192), (400, 290)),
              "muscle": ((1060, 660), (1140, 520))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q105: learned and unlearned behaviour ----------------------------------

def _meadow(c: Canvas, x: float, y: float, top: float) -> None:
    c.solid(rounded(x + 10, y + top, x + 566, y + 381, 18), GRASS, depth=14, edge="#5e8a3c", width=2)
    rng = Random(int(top))
    for _ in range(40):
        px, py = x + rng.uniform(30, 540), y + rng.uniform(top + 18, 370)
        c.line([(px - 4, py - 9), (px, py), (px + 4, py - 9)], 2, "#6d9c46")


def _duckling(c: Canvas, x: float, y: float, size: float) -> None:
    def at(points):
        return place(points, x, y, 0, size)
    for dx in (-10, 12):
        c.line(at([(dx, 24), (dx, 44), (dx + 12, 46)]), 5 * size, "#e58a2c")
    c.solid(at(smooth([(-50, -10), (-34, 20), (2, 32), (34, 18), (36, -8), (6, -14), (-26, -6)], True)), "#f8d64e", depth=18 * size,
            shadow=2, width=2, edge="#b98f1c")
    c.solid(at(smooth([(-22, -2), (0, -8), (18, 4), (0, 16), (-18, 12)], True)), "#f0c232", depth=8 * size, width=1.6, edge="#b98f1c")
    c.solid(at([(52, -40), (80, -32), (52, -24)]), "#ee8f2e", depth=5, width=1.6)
    c.solid(at(ellipse(34, -36, 25, 24)), "#f8d64e", depth=14 * size, width=2, edge="#b98f1c")
    c.shape(at(ellipse(42, -40, 4, 4)), INK, depth=0)


def _ducklings(c: Canvas, x: float, y: float) -> None:
    _meadow(c, x, y, 214)
    c.solid(ellipse(x + 458, y + 222, 58, 58), "#d8382e", depth=36, shadow=6, width=2.6)
    c.shape(ellipse(x + 438, y + 200, 13, 9, -35), "#ffffff", depth=0, alpha=0.7)
    c.line(smooth([(x + 500, y + 186), (x + 534, y + 140), (x + 560, y + 96)]), 3.4, "#7d8c9b")
    for px, py, size in ((102, 262, 0.92), (216, 246, 0.98), (328, 262, 0.92)):
        _duckling(c, x + px, y + py, size)


def _crow(c: Canvas, x: float, y: float, size: float, left: bool) -> None:
    flip = -1 if left else 1

    def at(points):
        return place([(px * flip, py) for px, py in points], x, y, 0, size)
    coat = "#39424f"
    c.solid(at([(-26, 2), (-70, 20), (-60, 30), (-20, 18)]), coat, depth=6, width=1.6)
    c.solid(at(smooth([(-36, 6), (-20, -16), (10, -20), (30, -6), (22, 16), (-6, 24)], True)), coat, depth=16 * size, width=1.8)
    c.solid(at([(42, -32), (66, -24), (42, -18)]), "#5b6674", depth=4, width=1.4)
    c.solid(at(ellipse(28, -26, 18, 16)), coat, depth=10 * size, width=1.8)
    c.shape(at(ellipse(34, -29, 4, 4)), "#ffffff", depth=0)
    c.shape(at(ellipse(35, -29, 2, 2)), INK, depth=0)
    for dx in (-4, 8):
        c.line(at([(dx, 20), (dx, 34)]), 3, "#5b6674")


def _scarecrow(c: Canvas, x: float, y: float) -> None:
    _meadow(c, x, y, 296)
    cx = x + 300
    c.tube([(cx, y + 336), (cx, y + 90)], 13, "#9a7348", depth=7)
    c.tube([(cx - 138, y + 158), (cx + 138, y + 158)], 12, "#9a7348", depth=7)
    c.solid([(cx - 112, y + 140), (cx + 112, y + 140), (cx + 116, y + 182), (cx + 54, y + 186), (cx + 62, y + 286), (cx - 62, y + 286),
             (cx - 54, y + 186), (cx - 116, y + 182)], "#c8504a", depth=18, shadow=3, width=2.4)
    for dx in (-26, 26):
        c.line([(cx + dx, y + 146), (cx + dx, y + 282)], 4, "#e58f7a")
    c.solid(place(rounded(-17, -17, 17, 17, 3), cx + 30, y + 246, 8), "#5f8fc9", depth=5, width=1.8)
    for side in (-1, 1):
        for k in range(5):
            c.line([(cx + side * 114, y + 150 + 6 * k), (cx + side * (142 + 4 * (k % 2)), y + 142 + 10 * k)], 3.4, "#e0b84a")
    c.solid(ellipse(cx, y + 100, 38, 36), "#eed9a4", depth=18, width=2.4, edge="#9a7d42")
    c.solid([(cx - 62, y + 78), (cx + 62, y + 78), (cx + 34, y + 68), (cx + 24, y + 30), (cx - 24, y + 30), (cx - 34, y + 68)], "#b98f42",
            depth=10, width=2.2)
    for dx in (-13, 13):
        c.shape(ellipse(cx + dx, y + 98, 4.6, 4.6), INK, depth=0)
    c.line(smooth([(cx - 14, y + 116), (cx, y + 122), (cx + 14, y + 116)]), 3, INK)
    _crow(c, cx - 96, y + 106, 0.9, False)
    _crow(c, cx + 100, y + 106, 0.9, True)
    _crow(c, x + 470, y + 290, 0.9, True)


def _toad(c: Canvas, x: float, y: float) -> None:
    _meadow(c, x, y, 262)
    skin = "#8f8a52"

    def at(points):
        return place(points, x + 212, y + 226, 0, 1.18)
    c.solid(at(smooth([(-92, 30), (-104, 62), (-60, 76), (-24, 66), (-36, 34)], True)), skin, depth=14, width=2.2)
    c.solid(at(smooth([(-96, 34), (-84, -14), (-40, -50), (14, -62), (62, -46), (84, -16), (74, 18), (30, 46), (-40, 54)], True)), skin,
            depth=36, shadow=5, width=2.6)
    c.shape(at(smooth([(-20, 42), (24, 40), (70, 14), (54, 34), (26, 48)], True)), "#e6dcae", depth=8)
    c.solid(at(smooth([(28, 30), (22, 58), (30, 74), (58, 76), (50, 56), (52, 28)], True)), skin, depth=10, width=2.2)
    for dx, dy, r in ((-60, -4, 8), (-34, -26, 9), (-6, -36, 7), (-46, 20, 7), (-14, -4, 9), (12, -16, 6), (-72, 18, 6), (0, 20, 7)):
        c.solid(at(ellipse(dx, dy, r, r * 0.85)), "#a7a062", depth=6, width=1.4)
    c.solid(at(ellipse(40, -54, 18, 17)), "#a7a062", depth=9, width=2)
    c.solid(at(ellipse(43, -55, 11, 11)), "#f0c93c", depth=5, width=1.6)
    c.shape(at(ellipse(44, -55, 8, 3.4)), INK, depth=0)
    c.line(at(smooth([(84, -14), (62, -2), (30, -2)])), 3.4, "#5b5630")
    bx, by = x + 446, y + 150
    for turn in (-58, -100):
        c.solid(place(smooth([(0, 0), (22, -15), (54, -9), (54, 9), (22, 13)], True), bx, by - 14, turn), "#dcecf6", depth=6, width=1.8,
                edge="#8aa3b5", alpha=0.95)
    c.solid(ellipse(bx, by, 45, 27), "#f2c230", depth=16, shadow=3, width=2.2)
    for dx, half in ((-10, 26), (12, 25), (30, 19)):
        c.line([(bx + dx, by - half + 3), (bx + dx, by + half - 3)], 8, "#3a2f22")
    c.solid([(bx + 43, by - 5), (bx + 62, by), (bx + 43, by + 5)], "#3a2f22", depth=2, width=1)
    c.solid(ellipse(bx - 45, by - 2, 18, 17), "#3a2f22", depth=9, width=1.6)
    c.shape(ellipse(bx - 51, by - 6, 4, 5), "#ffffff", depth=0)
    for dy in (-20, -28):
        c.line(smooth([(bx - 52, by - 16), (bx - 64, by + dy - 8), (bx - 76, by + dy - 4)]), 2.6, "#3a2f22")


def _web(c: Canvas, x: float, y: float) -> None:
    cx, cy = x + 316, y + 186
    for points in ([(x + 60, y + 384), (x + 84, y + 250), (x + 70, y + 120), (x + 104, y + 8)],
                   [(x + 530, y + 384), (x + 548, y + 250), (x + 520, y + 130), (x + 540, y + 8)]):
        c.tube(smooth(points), 19, "#8f6a4a", depth=11, shadow=2)
    spokes = [math.radians(a) for a in (4, 32, 62, 92, 122, 150, 180, 208, 238, 270, 302, 332)]
    reach = [min(212 / max(abs(math.cos(a)), 0.01), 166 / max(abs(math.sin(a)), 0.01)) for a in spokes]
    silk = "#7f8fa3"
    for a, r in zip(spokes, reach):
        c.line([(cx, cy), (cx + r * math.cos(a), cy + r * math.sin(a))], 2.4, silk)
    ends = list(zip(spokes, reach))
    for ring in range(1, 9):
        share = ring / 9
        for (a, r), (b, s) in zip(ends, [*ends[1:], ends[0]]):
            p: Point = (cx + share * r * math.cos(a), cy + share * r * math.sin(a))
            q: Point = (cx + share * s * math.cos(b), cy + share * s * math.sin(b))
            sag = ((p[0] + q[0]) / 2 * 0.93 + cx * 0.07, (p[1] + q[1]) / 2 * 0.93 + cy * 0.07)
            c.line(smooth([p, sag, q], steps=6), 1.9, silk)
    for side in (-1, 1):
        for k, (dx, dy, ex, ey) in enumerate(((40, -44, 66, -78), (54, -16, 92, -34), (54, 14, 92, 40), (38, 40, 62, 82))):
            c.line(smooth([(cx + side * 10, cy - 6 + 5 * k), (cx + side * dx, cy + dy), (cx + side * ex, cy + ey)]), 5, "#4a3325")
    c.solid(ellipse(cx, cy + 26, 27, 34), "#b9793a", depth=16, shadow=3, width=2.2)
    for dy in (12, 26, 40):
        c.line(smooth([(cx - 14, cy + dy + 4), (cx, cy + dy - 3), (cx + 14, cy + dy + 4)]), 4, "#f3d9a0")
    c.solid(ellipse(cx, cy - 12, 17, 16), "#7d5230", depth=9, width=2)


def make_animal_behaviour(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#eef6fb")
    draw = {"ducklings": _ducklings, "scarecrow": _scarecrow, "toad": _toad, "web": _web}
    for corner, part in zip(corners, spec.parts):
        draw[part](c, *corner)
    _letters(c, corners)
    return c.save(spec.asset_id)
