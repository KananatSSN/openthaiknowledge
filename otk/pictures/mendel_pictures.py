"""Pea-cross, hand-pollination, Punnett-square, seed-tray and pen-box plates.

Drawn with the illustration kit from ``otk.sets._support.mendel_diagrams``. Every picture
is original.
"""

from __future__ import annotations

import math
from pathlib import Path

from otk.sets._support.mendel_diagrams import PEN_BOXES, SQUARES, child, gametes, looks, tray

from .body_pictures import _leaf
from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

STEM = "#6f9f4a"
PURPLE, WHITE = "#a565c4", "#fbf8fd"


def _flower(c: Canvas, x: float, y: float, size: float, colour: str, opened: bool = False) -> None:
    """A pea flower from the front: a broad back petal, two wings and the keel between them."""
    def at(points):
        return place(points, x, y, 0, size)
    edge = mix(colour, "#4a2f66", 0.55)
    c.solid(at(smooth([(0, 34), (-46, 22), (-74, -18), (-58, -60), (-20, -66), (0, -52), (20, -66), (58, -60), (74, -18), (46, 22)], True)),
            colour, depth=22 * size, shadow=3, width=2.2, edge=edge)
    for a in (-52, -26, 0, 26, 52):
        r = math.radians(a - 90)
        c.line(at(smooth([(0, 14), (26 * math.cos(r), 26 * math.sin(r)), (50 * math.cos(r), 50 * math.sin(r))])), 2, edge, 0.45)
    spread = 34 if opened else 18
    for side in (-1, 1):
        c.solid(at(smooth([(0, -10), (side * spread, -18), (side * (spread + 20), 14), (side * (spread + 4), 46), (side * 6, 40)], True)),
                mix(colour, "#6b2f8f" if colour != WHITE else "#d9cde6", 0.28), depth=14 * size, width=2, edge=edge)
    if not opened:
        c.solid(at(smooth([(0, 0), (13, 16), (9, 44), (0, 54), (-9, 44), (-13, 16)], True)), mix(colour, "#ffffff", 0.45), depth=9 * size,
                width=1.8, edge=edge)


# ---- Q106: a trait that hides and comes back --------------------------------

def make_pea_cross(spec) -> Path:
    c = Canvas(1200, 880)
    line = "#8b98a6"
    for y, words in ((128, "P"), (420, "F1"), (718, "F2")):
        c.text(70, y, words, 40)
    for path in ([(480, 128), (720, 128)], [(600, 128), (600, 318)], [(600, 512), (600, 580)], [(270, 580), (930, 580)]):
        c.line(path, 5, line)
    for x in (270, 490, 710, 930):
        c.arrow([(x, 578), (x, 630)], 5, line, 20)
    c.arrow([(600, 250), (600, 326)], 5, line, 20)
    c.solid(ellipse(600, 128, 30, 30), "#ffffff", depth=0, edge=line, width=3)
    for a in (45, 135):
        c.line(place([(-15, 0), (15, 0)], 600, 128, a), 5, INK)
    _flower(c, 390, 130, 1.28, PURPLE)
    _flower(c, 810, 130, 1.28, WHITE)
    _flower(c, 600, 422, 1.28, PURPLE)
    for x, colour in ((270, PURPLE), (490, PURPLE), (710, PURPLE), (930, WHITE)):
        _flower(c, x, 724, 1.16, colour)
    c.arrow([*smooth([(694, 380), (770, 350), (800, 420), (770, 490), (704, 462)])], 5, line, 22)
    c.text(946, 420, "self-pollinated", 27, "#5b6875")
    places = {"purple_parent": ((344, 100), (230, 60)), "white_parent": ((856, 100), (970, 60)),
              "first_generation": ((548, 400), (420, 350)), "white_grandchild": ((972, 700), (1090, 650))}
    for i, part in enumerate(spec.parts):
        c.label(*places[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q107: crossing peas by hand --------------------------------------------

def _stamens(c: Canvas, x: float, y: float, anthers: bool) -> None:
    """The pistil with ten stamens round it, seen from the side."""
    for k in range(-3, 4):
        if k:
            top = y - 66 + 5 * abs(k) if anthers else y - 20 + 4 * abs(k)
            c.line(smooth([(x + 5 * k, y + 42), (x + 11 * k, y), (x + 15 * k, top)]), 4, "#dfe6b8")
            if anthers:
                c.solid(ellipse(x + 15 * k, top - 7, 7, 10), "#f2c230", depth=5, width=1.6, edge="#a87a14")
    c.solid(smooth([(x - 12, y + 46), (x - 13, y + 10), (x - 4, y - 20), (x - 3, y - 82), (x + 3, y - 82), (x + 4, y - 20), (x + 13, y + 10),
                    (x + 12, y + 46)], True), "#9cc66a", depth=9, width=2)
    c.solid(ellipse(x, y - 86, 9, 7), "#cfe39a", depth=5, width=1.8)


def _stalk(c: Canvas, x: float, y: float) -> None:
    c.tube(smooth([(x + 300, y + 376), (x + 296, y + 330), (x + 300, y + 280)]), 12, STEM, depth=7)
    for side in (-1, 1):
        _leaf(c, x + 298, y + 348, 118, 52, -18 if side > 0 else 198)


def _cut(c: Canvas, x: float, y: float) -> None:
    _stalk(c, x, y)
    _flower(c, x + 300, y + 226, 1.75, PURPLE, opened=True)
    _stamens(c, x + 300, y + 214, True)
    steel = "#c3cdd7"
    pivot = (x + 414, y + 118)
    for turn, side in ((157, 1), (187, -1)):
        c.solid(place([(0, -8), (100, -2), (102, 2), (0, 8)], *pivot, turn), steel, depth=6, shadow=2, width=2, edge="#66727f")
        end = place([(-74, 0)], *pivot, turn)[0]
        c.tube([pivot, end], 11, steel, depth=6)
        hx, hy = place([(-98, 0)], *pivot, turn)[0]
        c.line([*ellipse(hx, hy, 29, 21, turn), ellipse(hx, hy, 29, 21, turn)[0]], 9, "#3f6fb5")
    c.solid(ellipse(*pivot, 8, 8), "#8b98a6", depth=5, width=1.8)


def _brush(c: Canvas, x: float, y: float) -> None:
    _stalk(c, x, y)
    _flower(c, x + 300, y + 226, 1.75, PURPLE, opened=True)
    _stamens(c, x + 300, y + 214, False)
    tip = (x + 306, y + 118)
    c.solid(place(smooth([(0, 0), (22, -15), (58, -12), (58, 12), (22, 15)], True), *tip, -28), "#a9743e", depth=8, width=2)
    c.solid(place(rounded(54, -13, 88, 13, 4), *tip, -28), "#c3cdd7", depth=7, width=2, edge="#66727f")
    c.solid(place([(86, -10), (206, -6), (206, 6), (86, 10)], *tip, -28), "#d9544a", depth=8, shadow=2, width=2)
    for dx, dy in ((-4, -4), (6, -12), (10, 4), (18, -18), (22, 0), (28, -10), (-10, 8), (-16, 0), (2, 10), (34, -22), (-22, 12), (14, 16)):
        c.solid(ellipse(tip[0] + dx, tip[1] + dy, 5, 5), "#f6cf3a", depth=3, width=1.3, edge="#a87a14")


def _bagged(c: Canvas, x: float, y: float) -> None:
    _stalk(c, x, y)
    c.solid(smooth([(x + 286, y + 268), (x + 204, y + 212), (x + 192, y + 110), (x + 212, y + 40), (x + 300, y + 30), (x + 388, y + 40),
                    (x + 408, y + 110), (x + 396, y + 212), (x + 314, y + 268)], True), "#e9dcc0", depth=34, shadow=5, width=2.6,
            edge="#a08a5c")
    for points in ([(286, 256), (256, 190), (250, 110)], [(300, 256), (302, 180), (296, 90)], [(314, 256), (344, 190), (352, 120)]):
        c.line(smooth([(x + px, y + py) for px, py in points]), 2.6, "#b9a577", 0.8)
    c.solid([(x + 284, y + 262), (x + 316, y + 262), (x + 330, y + 300), (x + 270, y + 300)], "#e9dcc0", depth=8, width=2.2, edge="#a08a5c")
    c.tube([(x + 280, y + 266), (x + 320, y + 266)], 9, "#c8504a", depth=5)
    for side in (-1, 1):
        c.line(smooth([(x + 318, y + 266), (x + 344, y + 262 + 18 * side), (x + 362, y + 268 + 24 * side)]), 4.5, "#c8504a")


def _pea(c: Canvas, x: float, y: float, r: float, yellow: bool = True, plump: bool = True) -> None:
    colour = "#f2cf3f" if yellow else "#7fb84a"
    edge = "#a8831a" if yellow else "#46751f"
    if plump:
        c.solid(ellipse(x, y, r, r), colour, depth=r * 0.9, shadow=1.5, width=1.8, edge=edge)
        return
    ring = [(x + r * (0.94 + 0.10 * math.cos(7 * a)) * math.cos(a), y + r * (0.94 + 0.10 * math.cos(7 * a)) * math.sin(a))
            for a in (2 * math.pi * k / 70 for k in range(70))]
    c.solid(ring, colour, depth=r * 0.7, shadow=1.5, width=1.8, edge=edge)
    for turn in (20, 95, 160):
        c.line(place(smooth([(-r * 0.6, 0), (-r * 0.1, r * 0.2), (r * 0.5, -r * 0.05)], steps=5), x, y, turn), 1.8, edge, 0.85)


def _pod(c: Canvas, x: float, y: float) -> None:
    def at(points):
        return place(points, x + 300, y + 214, -14)
    c.tube(smooth(at([(-272, -22), (-250, -10), (-222, 0)])), 11, STEM, depth=7)
    c.solid(at(smooth([(-228, 0), (-170, -58), (0, -76), (170, -58), (236, 0), (170, 58), (0, 76), (-170, 58)], True)), "#7fb552", depth=22,
            shadow=6, width=3)
    c.solid(at(smooth([(-206, 0), (-150, -42), (0, -58), (152, -42), (208, 0), (152, 42), (0, 58), (-150, 42)], True)), "#cfe6a6", depth=16,
            width=2, edge="#5d8a36")
    for k, r in zip(range(-3, 4), (27, 32, 35, 36, 35, 32, 27)):
        px, py = at([(54 * k + 1.5 * k, 0)])[0]
        _pea(c, px, py, r * 0.8, True)
    for dx, turn in ((-236, 150), (-226, 205)):
        px, py = at([(dx, 0)])[0]
        c.solid(place(smooth([(0, 0), (20, -9), (44, 0), (20, 9)], True), px + 14, py, turn - 180), STEM, depth=6, width=1.8)


def make_hand_pollination(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    draw = {"cut_anthers": _cut, "brush_pollen": _brush, "cover_flower": _bagged, "ripe_pod": _pod}
    for corner, part in zip(corners, spec.parts):
        draw[part](c, *corner)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q108: Punnett squares --------------------------------------------------

def _square(c: Canvas, x: float, y: float, parents: tuple[str, str]) -> None:
    mother, father = (gametes(parent) for parent in parents)
    rows, columns = len(mother), len(father)
    big = len(parents[0]) == 2
    wide, tall = (104, 112) if big else (76, 66)
    x0, y0 = x + 322 - wide * columns / 2, y + 218 - tall * rows / 2
    size = 27 if big else 19
    for k, name in enumerate(father):
        c.text(x0 + wide * (k + 0.5), y0 - 22, name, size, "#2f5f94")
    for k, name in enumerate(mother):
        c.text(x0 - (28 if big else 26), y0 + tall * (k + 0.5), name, size, "#a83f50")
    for row, a in enumerate(mother):
        for column, b in enumerate(father):
            left, top = x0 + wide * column, y0 + tall * row
            c.solid([(left, top), (left + wide, top), (left + wide, top + tall), (left, top + tall)], "#ffffff", depth=0, width=2,
                    edge="#8b98a6")
            young = child(a, b)
            _pea(c, left + wide / 2, top + tall * 0.37, 25 if big else 15.5, *looks(young))
            c.text(left + wide / 2, top + tall * (0.80 if big else 0.79), young, 22 if big else 16)


def make_punnett_squares(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for corner, part in zip(corners, spec.parts):
        _square(c, *corner, SQUARES[part])
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q109: trays of sixteen seeds -------------------------------------------

def make_seed_trays(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for (x, y), part in zip(corners, spec.parts):
        c.solid(rounded(x + 112, y + 34, x + 500, y + 358, 26), "#b98a5a", depth=16, shadow=6, width=3)
        c.solid(rounded(x + 128, y + 50, x + 484, y + 342, 16), "#f3e6cf", depth=12, light=0.1, shade=0.3, width=2, edge="#8a6238")
        for k, (yellow, plump) in enumerate(tray(part)):
            _pea(c, x + 176 + 87 * (k % 4), y + 90 + 71 * (k // 4), 27, yellow, plump)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q110: pens shared between two boxes ------------------------------------

PENS = {"red": "#d8443a", "blue": "#3f78c4", "black": "#4a525c"}


def _pen(c: Canvas, x: float, foot: float, colour: str, lean: float, pencil: bool) -> None:
    def at(points):
        return place(points, x, foot, lean)
    if pencil:
        c.solid(at([(-12, 0), (-12, -176), (0, -210), (12, -176), (12, 0)]), "#f0d2a2", depth=5, shadow=2, width=2)
        c.shape(at([(-12, 0), (-12, -176), (-4, -170), (4, -176), (12, -170), (12, 0)]), PENS[colour], depth=8)
        c.outline(at([(-12, 0), (-12, -176), (0, -210), (12, -176), (12, 0)]), 2, "#22282f")
        c.solid(at([(-4.5, -197), (0, -210), (4.5, -197)]), "#22282f", depth=0, width=1)
        return
    c.solid(at(rounded(-13, -206, 13, 0, 11)), PENS[colour], depth=10, shadow=2, width=2)
    c.solid(at(rounded(-14, -206, 14, -132, 11)), mix(PENS[colour], "#1c2430", 0.22), depth=9, width=2)
    c.solid(at(rounded(9, -196, 17, -138, 3)), "#d6dde4", depth=3, width=1.4)


def make_pen_boxes(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for (x, y), part in zip(corners, spec.parts):
        for k, pens in enumerate(PEN_BOXES[part]):
            cx = x + 176 + 246 * k
            c.solid([(cx - 88, y + 210), (cx + 88, y + 210), (cx + 100, y + 236), (cx - 100, y + 236)], "#8f6a42", depth=6, width=2)
            for j, colour in enumerate(pens):
                off = j - (len(pens) - 1) / 2
                _pen(c, cx + 46 * off, y + 300, colour, 9 * off, colour == "black")
            c.solid([(cx - 100, y + 232), (cx + 100, y + 232), (cx + 90, y + 350), (cx - 90, y + 350)], "#d6a868", depth=14, shadow=5,
                    width=2.6)
            c.line([(cx - 96, y + 252), (cx + 96, y + 252)], 3, "#b98a4c")
    _letters(c, corners)
    return c.save(spec.asset_id)
