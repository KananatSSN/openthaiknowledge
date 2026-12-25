"""Sap-flow, nutrient, transpiration, onion-cell and potato plates, drawn with the illustration kit.

The specs are in ``otk.sets._support.transport_diagrams``. Every picture is original.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from otk.sets._support.transport_diagrams import potato_mass, protoplast_share, water_loss

from .illustration import INK, Canvas, Point, ellipse, mix, place, rounded, smooth
from .plant_pictures import _soil, _sun
from .process_pictures import _letters, _panels

WATER = "#2f7fb8"
SUGAR = "#e08a2a"
STEM = "#7fae55"


def _way(c: Canvas, path: list[Point], colour: str, width: float = 13, head: float = 44) -> None:
    """An arrow cased in white up to its head."""
    (ax, ay), (bx, by) = path[-2:]
    back = head / math.hypot(bx - ax, by - ay)
    c.line([*path[:-1], (bx - (bx - ax) * back, by - (by - ay) * back)], width + 8, "#ffffff", 0.85)
    c.arrow(path, width, colour, head)


# ---- Q81: from leaf to root in the phloem -----------------------------------

def _sugars(c: Canvas, x0: float, x1: float, y0: float, y1: float, count: int, seed: int) -> None:
    rng, spots = Random(seed), []
    for _ in range(4000):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        if len(spots) < count and all(math.hypot(x - u, y - v) > 21 for u, v in spots):
            spots.append((x, y))
            c.solid(ellipse(x, y, 7.5, 7.5), SUGAR, depth=5, width=1.4, edge="#9a5512")


def make_sap_flow(spec) -> Path:
    c = Canvas(1200, 920)
    top, foot = 30, 890
    c.solid(rounded(90, top, 250, foot, 14), "#c06a4c", depth=16, shadow=5, edge="#74331f", width=3)
    c.shape(rounded(106, top + 10, 234, foot - 10, 8), "#e3f1fa", depth=30, light=0.2, shade=0.2)
    for k in range(24):
        y = 62 + 34.5 * k
        c.tube(smooth([(104, y - 6), (136, y + 6), (204, y + 6), (236, y - 6)], steps=8), 7, "#d08468", depth=5)
    c.solid(rounded(440, top, 640, foot, 14), "#86b29a", depth=14, shadow=5, edge="#3d6a53", width=3)
    c.shape(rounded(454, top + 12, 626, foot - 12, 8), "#eaf6ef", depth=30, light=0.2, shade=0.18)
    for y in (322, 610):
        for k in range(8):
            c.solid(rounded(454 + 21.8 * k, y - 11, 468 + 21.8 * k, y + 11, 3), "#4f8a6c", depth=4, width=1.2)
    _sugars(c, 472, 608, 60, 300, 44, 1)
    _sugars(c, 472, 608, 346, 588, 24, 2)
    _sugars(c, 472, 608, 634, 860, 10, 3)
    c.solid(rounded(652, 60, 752, 330, 20), "#6f9fb5", depth=12, shadow=4, width=2.4)
    c.shape(rounded(662, 70, 742, 320, 14), "#cfe5ec", depth=18, light=0.3, shade=0.16)
    c.solid(ellipse(704, 272, 23, 27), "#8c6bb8", depth=12, width=2)
    c.solid(rounded(772, 40, 1160, 350, 46), "#8dbb66", depth=20, shadow=6, edge="#4a7434", width=3)
    c.shape(rounded(790, 58, 1142, 332, 34), "#e9f5d8", depth=20, light=0.2, shade=0.12)
    for k in range(9):
        a = 2 * math.pi * k / 9 + 0.2
        c.solid(ellipse(966 + 142 * math.cos(a), 196 + 103 * math.sin(a), 27, 15, math.degrees(a) + 90), "#55a046",
                depth=10, width=1.8, edge="#2f6326")
    _sugars(c, 900, 1036, 150, 184, 9, 4)
    c.text(968, 224, "Leaf cell", 29, "#2f6326")
    c.solid(rounded(690, 590, 1160, 880, 46), "#c9a56c", depth=20, shadow=6, edge="#83622f", width=3)
    c.shape(rounded(708, 608, 1142, 862, 34), "#fbf4e2", depth=20, light=0.2, shade=0.12)
    rng = Random(8)
    for px, py in ((800, 820), (880, 806), (960, 826), (1040, 808), (1096, 750), (1090, 668)):
        c.solid(ellipse(px, py, 31, 22, rng.uniform(-40, 40)), "#ffffff", depth=12, width=2, edge="#8f9bb0")
    c.text(948, 654, "Root cell", 29, "#83622f")
    _way(c, [(170, 640), (170, 330)], WATER, 13, 44)
    _way(c, [(476, 790), (268, 790)], "#8b98a6", 9, 34)
    c.text(346, 838, "water", 27, "#66727f")
    _way(c, [(880, 122), (600, 122)], SUGAR)
    _way(c, [(200, 180), (490, 180)], WATER)
    _way(c, [(540, 380), (540, 570)], "#23633a", 18, 60)
    _way(c, [(570, 728), (800, 728)], SUGAR)
    c.text(346, 60, "Xylem", 29, "#74331f")
    c.line([(290, 60), (244, 72)], 3, "#74331f")
    c.text(346, 330, "Phloem", 29, "#3d6a53")
    c.line([(410, 330), (446, 330)], 3, "#3d6a53")
    places = {"load": (820, 68), "water_in": (346, 126), "flow": (590, 470), "unload": (664, 676)}
    for i, part in enumerate(spec.parts):
        c.badge(*places[part], str(i + 1), 30)
    return c.save(spec.asset_id)


# ---- Q82: what a plant lacks ------------------------------------------------

def _blade(c: Canvas, x: float, y: float, length: float, width: float, angle: float, fill: str, vein: str,
           thick: float = 1.0) -> None:
    half = [(0, 0), (0.22, -0.36), (0.50, -0.50), (0.78, -0.32), (1, 0)]
    edge = smooth([(px * length, py * width) for px, py in half])
    edge += smooth([(px * length, -py * width) for px, py in reversed(half)])
    c.solid(place(edge, x, y, angle), fill, depth=width * 0.3, shadow=3, width=2)
    c.line(place([(0, 0), (length * 0.94, 0)], x, y, angle), 3.4 * thick, vein)
    for k in range(1, 6):
        at, reach = length * (0.08 + 0.14 * k), width * 0.38 * math.sin(math.pi * (0.10 + 0.145 * k))
        for side in (-1, 1):
            rib = smooth([(at, 0), (at + reach * 0.5, side * reach * 0.6), (at + reach * 0.9, side * reach)], steps=6)
            c.line(place(rib, x, y, angle), 2.1 * thick, vein)


def _short_plant(c: Canvas, x: float, y: float, kind: str) -> None:
    """One potted-out seedling: old leaves low on the stem, young leaves at the top."""
    _soil(c, x + 14, y + 322, x + 562, y + 379, 5)
    green, pale, yellow = "#5fa548", "#a9cc7c", "#f0d95a"
    size = 0.74 if kind == "phosphorus" else 1.0
    base, cx = y + 328, x + 300
    stem = "#8a5a86" if kind == "phosphorus" else STEM
    c.tube(smooth([(cx, base), (cx - 4, base - 120 * size), (cx + 3, base - 262 * size)]), 13, stem, depth=9)
    looks = {
        "nitrogen": ((yellow, "#fbf0b0", 1), (mix(yellow, pale, 0.45), "#f6f2c0", 1), (pale, "#dcebc0", 1)),
        "sulfur": ((green, "#a8d391", 1), (green, "#a8d391", 1), (yellow, "#fbf0b0", 1)),
        "phosphorus": (("#8a4a86", "#c79ac4", 1), ("#6b5a78", "#b7a3c0", 1), ("#3f7a45", "#8fbd8c", 1)),
        "magnesium": ((yellow, "#3f8a3a", 2.3), (mix(yellow, green, 0.3), "#3f8a3a", 2.3), (green, "#a8d391", 1)),
    }[kind]
    for (height, length, width, tilt), look in zip(((62, 190, 82, 6), (142, 158, 70, 20), (222, 104, 50, 38)), looks):
        for side in (-1, 1):
            at = -tilt if side > 0 else 180 + tilt
            _blade(c, cx + 4 * side, base - height * size, length * size, width * size, at, *look)
    _blade(c, cx + 2, base - 256 * size, 58 * size, 28 * size, -84, *looks[2])


def make_nutrient_shortage(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for corner, part in zip(corners, spec.parts):
        _short_plant(c, *corner, part)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q83: water lost through a day ------------------------------------------

def make_water_loss(spec) -> Path:
    c = Canvas(1200, 800)
    x0, x1, top, foot = 100, 1150, 60, 690

    def at(hour: float, rate: float) -> Point:
        return x0 + (x1 - x0) * hour / 24, foot - (foot - top) * rate / 11.6
    for a, b, colour in ((0, 6, "#dfe5f1"), (6, 18, "#fff8df"), (18, 24, "#dfe5f1")):
        c.shape([at(a, 0), at(b, 0), at(b, 11.6), at(a, 11.6)], colour, depth=0)
    for hour in range(0, 25, 3):
        x = at(hour, 0)[0]
        c.line([(x, top), (x, foot)], 1.4, "#c6d0da")
        c.text(x, foot + 32, f"{hour}:00" if hour % 6 == 0 else "", 26)
    for rate in range(2, 11, 2):
        c.line([at(0, rate), at(24, rate)], 1.4, "#d3dbe3")
    _sun(c, at(7.7, 0)[0], 126, 25)
    for hour in (1.6, 22.4):
        x, y = at(hour, 0)[0], 126
        moon = [(x + 30 * math.cos(math.radians(a)), y + 30 * math.sin(math.radians(a))) for a in range(50, 311, 6)]
        moon += [(x + 13 + 24 * math.cos(math.radians(a)), y + 24 * math.sin(math.radians(a))) for a in range(290, 69, -6)]
        c.solid(moon, "#f4efcf", depth=8, edge="#8e99b5", width=2)
    colours = {"windy_tree": "#b3263a", "humid_tree": "#2f7fa8", "dry_tree": "#c9762b", "cam_orchid": "#5c3f86"}
    for name, colour in colours.items():
        path = [at(k / 8, water_loss(name, k / 8)) for k in range(193)]
        c.line(path, 11, "#ffffff", 0.9)
        c.line(path, 6.5, colour)
    c.arrow([(x0, foot), (x0, 34)], 4, INK, 24)
    c.line([(x0, foot), (x1, foot)], 4, INK)
    c.text(x0 + 142, 24, "water loss rate", 27)
    c.text((x0 + x1) / 2, foot + 78, "time of day", 27)
    marks = {"windy_tree": (13.9, (72, -34)), "humid_tree": (12, (0, 58)), "dry_tree": (12.5, (0, -66)),
             "cam_orchid": (3, (0, -66))}
    for i, part in enumerate(spec.parts):
        hour, (dx, dy) = marks[part]
        x, y = at(hour, water_loss(part, hour))
        c.label((x, y), (x + dx, y + dy), str(i + 1))
    return c.save(spec.asset_id)


# ---- Q84: onion skin in four baths ------------------------------------------

def _onion_field(c: Canvas, x: float, y: float, bath: str) -> None:
    """Red-onion skin down a microscope."""
    cx, cy, r = x + 306, y + 196, 178
    before = c.pixels.copy()
    share = protoplast_share(bath)
    c.shape(ellipse(cx, cy, r, r), "#fdf8f3", depth=0)
    sap = mix("#c77ac0", "#6d1f6b", (1 - share) * 0.9)
    cells = []
    for row in range(-3, 4):                # slanting ends, so neighbours share a wall
        lean = 12 if row % 2 else -12
        for k in range(-2, 3):
            cells.append((cx + 176 * k + (88 if row % 2 else 0) - 20, cy + 84 * row, lean, k))
    for px, py, lean, k in cells:
        if share == 1 and bath == "dilute":  # pressed on the wall everywhere
            body = _filled([(px - 85 - lean, py - 40), (px + 85 - lean, py - 40), (px + 85 + lean, py + 40),
                            (px - 85 + lean, py + 40)])
        elif share == 1:                    # just leaving the corners
            body = [(px + 82 * math.copysign(abs(math.cos(a)) ** 0.62, math.cos(a)) + lean * math.sin(a),
                     py + 38 * math.copysign(abs(math.sin(a)) ** 0.62, math.sin(a)))
                    for a in (2 * math.pi * j / 90 for j in range(90))]
        else:
            body = _blob(px + (10 if k % 2 else -8), py, 86 * share ** 0.6, 37 * share ** 0.4, int(py) + k)
        c.solid(body, sap, depth=22, width=2.2, edge=mix(sap, "#3a0f3a", 0.5), light=0.45)
        c.solid(ellipse(px + 34 * share, py + 6, 11, 10), "#f3dff0", depth=6, width=1.6, edge="#7b3d78")
    for px, py, lean, _ in cells:
        wall = [(px - 88 - lean, py - 42), (px + 88 - lean, py - 42), (px + 88 + lean, py + 42), (px - 88 + lean, py + 42)]
        c.outline(wall, 8, "#b99a62")
    for px, py, lean, _ in cells:
        wall = [(px - 88 - lean, py - 42), (px + 88 - lean, py - 42), (px + 88 + lean, py + 42), (px - 88 + lean, py + 42)]
        c.outline(wall, 4, "#ecd9ac")
    hole = ellipse(cx, cy, r, r)
    c.restore(before, [*hole, hole[0], (c.width, cy), (c.width, 0), (0, 0), (0, c.height), (c.width, c.height),
                       (c.width, cy), hole[0]])
    c.outline(hole, 7, "#3c4a59")


def _filled(wall: list[Point]) -> list[Point]:
    """The wall's own outline, so the protoplast presses on it everywhere."""
    out = []
    for (ax, ay), (bx, by) in zip(wall, [*wall[1:], wall[0]]):
        out += [(ax + (bx - ax) * t / 6, ay + (by - ay) * t / 6) for t in range(6)]
    return out


def _blob(x: float, y: float, rx: float, ry: float, seed: int) -> list[Point]:
    rng = Random(seed)
    ring = []
    for k in range(10):
        a, r = 2 * math.pi * k / 10, 1 + rng.uniform(-0.07, 0.07)
        ring.append((x + rx * r * math.cos(a), y + ry * r * math.sin(a)))
    return smooth(ring, True)


def make_onion_cells(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for corner, part in zip(corners, spec.parts):
        _onion_field(c, *corner, part)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q85: potato strips after two hours -------------------------------------

def _strip(c: Canvas, x: float, y: float, length: float, thick: float, sag: float, angle: float = 0) -> None:
    """A potato strip; ``sag`` bends a limp one."""
    top = smooth([(-length / 2, sag), (-length / 4, sag * 0.25), (0, 0), (length / 4, sag * 0.25), (length / 2, sag)])
    body = [*((px, py - thick / 2) for px, py in top), *((px, py + thick / 2) for px, py in reversed(top))]
    c.solid(place(body, x, y, angle), "#f5e2a0", depth=thick * 0.5, shadow=3, edge="#b3913f", width=2.4)
    c.line(place([(px, py - thick * 0.2) for px, py in top[6:-6]], x, y, angle), 2.4, "#fdf6d8", 0.9)


def _bath_and_balance(c: Canvas, x: float, y: float, bath: str) -> None:
    mass = potato_mass(bath)
    size, sag = (mass / 5) ** 1.4, max(0.0, 5 - mass) * 40
    bx, by = x + 170, y + 80
    c.shape(rounded(bx - 88, by + 70, bx + 88, by + 262, 18), "#cfe7f5", depth=22, shade=0.16)
    _strip(c, bx, by + 178, 122 * size, 38 * size, sag, -14 if not sag else 0)
    c.shape(ellipse(bx, by + 72, 88, 12), "#e6f4fb", depth=4)
    c.outline(ellipse(bx, by + 72, 88, 12), 1.8, "#8dbdd6")
    glass = [(bx - 100, by + 6), (bx - 92, by + 22), (bx - 92, by + 248), (bx - 76, by + 266), (bx + 76, by + 266),
             (bx + 92, by + 248), (bx + 92, by + 22), (bx + 100, by + 6)]
    c.line(glass, 7, "#9fb4c6")
    c.line([(px - 1.5, py - 1.5) for px, py in glass], 2.4, "#eef5fa")
    c.tube([(bx - 72, by + 40), (bx - 72, by + 220)], 5, "#ffffff", alpha=0.6)
    c.arrow([(x + 284, y + 214), (x + 334, y + 214)], 8, "#8b98a6", 28)
    sx = x + 448
    _strip(c, sx, y + 164, 122 * size, 38 * size, sag * 0.45)
    c.solid(rounded(sx - 92, y + 190, sx + 92, y + 206, 7), "#c9d2db", depth=7, shadow=3, edge="#74818e")
    c.solid(rounded(sx - 16, y + 206, sx + 16, y + 232, 3), "#a5b1bd", depth=6)
    c.solid([(sx - 84, y + 230), (sx + 84, y + 230), (sx + 106, y + 338), (sx - 106, y + 338)], "#5d6b7a", depth=16,
            shadow=5, edge="#303a45")
    c.solid(rounded(sx - 78, y + 252, sx + 78, y + 312, 8), "#dcefd2", depth=6, light=0.2, edge="#2b343d")
    c.text(sx, y + 283, f"{mass:.2f} g", 34, "#1f3b24")


def make_potato_strips(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for corner, part in zip(corners, spec.parts):
        _bath_and_balance(c, *corner, part)
    _letters(c, corners)
    return c.save(spec.asset_id)
