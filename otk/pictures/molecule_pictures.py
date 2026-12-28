"""Glucose stores, membrane tails, ribonuclease, straw polysaccharides and changed proteins.

Drawn with the illustration kit from ``otk.sets._support.molecule_diagrams``. Every picture
is original; molecules are schematic and not to scale.
"""

from __future__ import annotations

import math
from pathlib import Path
from random import Random

from .illustration import INK, Canvas, blob, ellipse, place, rounded, smooth
from .process_pictures import _coil, _letters, _panels, _straight, _sugar, _tree

GLUCOSE = "#e9a83c"
SULFUR = "#f4d03f"


def _hexagon(c: Canvas, x: float, y: float, r: float, colour: str = GLUCOSE) -> None:
    c.solid([(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(0, 360, 60)],
            colour, depth=r * 0.7, width=1.8)


def _joined(c: Canvas, spots) -> None:
    for a, b in zip(spots, spots[1:]):
        c.line([a, b], 4, INK)


# ---- Q1: one amount of glucose, stored four ways ----------------------------

def _store(c: Canvas, x: float, y: float, molecules: int) -> None:
    c.solid(rounded(x + 100, y + 22, x + 552, y + 369, 74), "#a9d3bf", depth=20, shadow=6, width=2.6)
    c.solid(rounded(x + 113, y + 35, x + 539, y + 356, 62), "#eef8f6", depth=26, width=1.8, edge="#a9d3bf", shade=0.1)
    cx, cy, r = x + 326, y + 196, 13
    if molecules == 1:                              # one branched molecule of 48 units
        chains = [[(cx - 156 + 26 * k, cy) for k in range(13)]]                          # 13
        for start, way in ((1, -1), (5, -1), (9, -1), (3, 1), (7, 1)):                    # 5 x 5 = 25
            sx, sy = chains[0][start]
            chains.append([(sx, sy)] + [(sx + 14 * k, sy + way * 23 * k) for k in range(1, 6)])
        for parent, at, way in ((1, 3, -1), (2, 3, -1), (3, 3, -1), (4, 3, 1), (5, 3, 1)):  # 5 x 2 = 10
            sx, sy = chains[parent][at]
            chains.append([(sx, sy)] + [(sx - 25 * k, sy + way * 9 * k) for k in range(1, 3)])
        spots = []
        for chain in chains:
            _joined(c, chain)
            spots += [s for s in chain if s not in spots]
        assert len(spots) == 48
        for s in spots:
            _hexagon(c, *s, r)
        return
    rng, units = Random(molecules), 48 // molecules
    columns, rows = {48: (8, 6), 24: (6, 4), 8: (2, 4)}[molecules]
    for k in range(molecules):
        gx = cx + (k % columns - (columns - 1) / 2) * (400 / columns)
        gy = cy + (k // columns - (rows - 1) / 2) * (292 / rows)
        gx, gy = gx + rng.uniform(-5, 5), gy + rng.uniform(-5, 5)
        turn = rng.uniform(-35, 35) if units == 2 else rng.uniform(-6, 6)
        chain = place([((i - (units - 1) / 2) * 28, 7 * (-1) ** i if units > 2 else 0) for i in range(units)], gx, gy, turn)
        _joined(c, chain)
        for s in chain:
            _hexagon(c, *s, r)


def make_glucose_stores(spec) -> Path:
    from otk.sets._support.molecule_diagrams import STORES
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (x, y) in zip(spec.parts, corners):
        _store(c, x, y, STORES[part])
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q2: straight and bent tails --------------------------------------------

def _tail(x: float, y: float, way: int, doubles: int, lean: int) -> tuple[list, list]:
    """An 18-carbon zigzag from a head at (x, y); each double bond bends it."""
    bends = {0: (), 1: (9,), 2: (9, 12), 3: (9, 12, 15)}[doubles]
    spots, turn = [(x, y)], 0.0
    for k in range(1, 18):
        turn += {1: 30, 2: 25, 3: 22}[doubles] * lean if k in bends else 0
        a = math.radians(90 * way + (turn + (24 if k % 2 else -24)) * way)
        px, py = spots[-1]
        spots.append((px + 9.6 * math.cos(a), py + 9.6 * math.sin(a)))
    return spots, [(spots[k - 1], spots[k]) for k in bends]


def _membrane(c: Canvas, x: float, y: float, doubles: int) -> None:
    step = {0: 41, 1: 58, 2: 68, 3: 78}[doubles]
    count = int(400 // step) + 1
    left = x + (338 if doubles == 3 else 330) - step * (count - 1) / 2
    # Bent tails reach less far in, so the two layers lie closer together.
    reach = max(p[1] for p in _tail(0, 14, 1, doubles, 1)[0]) + 5
    c.shape(rounded(x + 92, y + 196 - reach, x + 562, y + 196 + reach, 20), "#fdf3d8", depth=0)
    for way, hy in ((1, y + 196 - reach), (-1, y + 196 + reach)):
        for k in range(count):
            hx = left + step * k
            for side in (-1, 1):
                spots, kinks = _tail(hx + 9 * side, hy + 14 * way, way, doubles, 1)
                c.line(spots, 5.5, "#c48a1c")
                for a, b in kinks:
                    c.line([a, b], 13, "#c8362d")
            c.solid(ellipse(hx, hy, 19, 19), "#5b8fc9", depth=13, shadow=2, width=2)


def make_membrane_tails(spec) -> Path:
    from otk.sets._support.molecule_diagrams import TAILS
    c = Canvas(1200, 830)
    corners = _panels(c, "#ffffff")
    for part, (x, y) in zip(spec.parts, corners):
        _membrane(c, x, y, TAILS[part][0])
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q3: ribonuclease with and without its bonds ----------------------------

_NATIVE = [(250, 86), (330, 62), (420, 84), (448, 146), (400, 186), (322, 168), (262, 188), (236, 250), (284, 304), (362, 316),
           (440, 296), (470, 236), (418, 226), (350, 238), (312, 262)]
_OPEN = [(116, 150), (156, 96), (214, 122), (226, 196), (206, 270), (250, 326), (310, 300), (320, 226), (330, 146), (380, 96),
         (432, 134), (430, 214), (424, 290), (476, 326), (528, 284)]
_LOOPED = [(120, 250), (150, 176), (220, 158), (262, 214), (232, 286), (300, 326), (344, 262), (316, 182), (340, 104), (408, 82),
           (446, 140), (420, 206), (452, 268), (512, 262), (536, 196)]
_KNOT = [(170, 110), (250, 70), (318, 124), (262, 190), (182, 214), (190, 294), (278, 318), (330, 250), (392, 172), (470, 120),
         (520, 190), (456, 244), (396, 300), (470, 334), (536, 300)]


def _ribonuclease(c: Canvas, x: float, y: float, state: str) -> None:
    knots = {"native": _NATIVE, "unfolded_linked": _LOOPED, "unfolded_reduced": _OPEN, "scrambled": _KNOT}[state]
    path = smooth([(x + px, y + py) for px, py in knots], steps=20)
    c.line(path, 25, "#34557c")
    c.tube(path, 20, "#7fb2de", depth=13)
    # Eight cysteines, at the same places along the chain in every panel.
    marks = [path[int(len(path) * f)] for f in (0.06, 0.18, 0.31, 0.43, 0.56, 0.68, 0.80, 0.94)]
    pairs = {"native": ((0, 3), (1, 2), (4, 7), (5, 6)), "unfolded_linked": ((0, 3), (1, 2), (4, 7), (5, 6)),
             "scrambled": ((0, 2), (1, 5), (3, 4), (6, 7)), "unfolded_reduced": ()}[state]
    for a, b in pairs:
        c.line([marks[a], marks[b]], 12, "#8a6d10")
        c.line([marks[a], marks[b]], 7.5, SULFUR)
    for k, (mx, my) in enumerate(marks):
        c.solid(ellipse(mx, my, 12.5, 12.5), SULFUR, depth=8, width=2, edge="#8a6d10")
        if not pairs:
            before, after = path[max(int(len(path) * (0.06 + 0.125 * k)) - 8, 0)], (mx, my)
            dx, dy = after[0] - before[0], after[1] - before[1]
            size = math.hypot(dx, dy) or 1
            nx, ny = -dy / size * 34, dx / size * 34
            c.line([(mx, my), (mx + nx * 0.6, my + ny * 0.6)], 3, "#8a6d10")
            c.text(mx + nx, my + ny, "SH", 17, "#7a5b06")
    if state == "native":                           # its substrate sits in the pocket
        c.solid(blob(x + 352, y + 122, 30, 21, 0.1, 4), "#e4705a", depth=13, shadow=2)


def make_rnase_states(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (x, y) in zip(spec.parts, corners):
        _ribonuclease(c, x, y, part)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q4: polysaccharides in a barn ------------------------------------------

def _xylan(c: Canvas, x: float, y: float) -> None:
    """A beta-linked xylose chain with arabinose side groups."""
    for row in (0, 1):
        cy = y + 122 + 164 * row
        spots = [(x + 104 + 84 * k, cy) for k in range(6)]
        c.line([(x + 50, cy), (x + 548, cy)], 5, INK)
        for k in ((1, 4) if row == 0 else (0, 3)):
            sx = spots[k][0]
            way = 1 if row == 0 else -1
            c.line([(sx, cy), (sx, cy + 62 * way)], 5, INK)
            pent = [(sx + 25 * math.sin(2 * math.pi * i / 5), cy + 66 * way - 25 * math.cos(2 * math.pi * i / 5)) for i in range(5)]
            c.solid(pent, "#6fb58b", depth=14, shadow=2)
        for sx, sy in spots:
            _sugar(c, sx, sy, 0, 1, "", 28, "#c78bc0")


def make_straw_polymers(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    bonds = {"cellulose": "β-1,4", "amylose": "α-1,4", "glycogen": "α-1,4 + α-1,6", "arabinoxylan": "β-1,4 + α-1,3"}
    for part, (x, y) in zip(spec.parts, corners):
        if part == "cellulose":
            _straight(c, x, y - 26, "OH", "#e9b44c")
        elif part == "amylose":
            _coil(c, x, y - 18)
        elif part == "glycogen":
            _tree(c, x, y - 14)
        else:
            _xylan(c, x, y - 12)
        c.text(x + 306, y + 367, bonds[part], 21, "#7a3b2e")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q5: one amino acid changed ---------------------------------------------

_BEADS = ("#7fb2de", "#e9b44c", "#8fc07a", "#7fb2de", "#c58ad0", "#8fc07a", "#e9b44c", "#7fb2de", "#8fc07a", "#c58ad0", "#7fb2de",
          "#e9b44c")
SWAPPED = "#d8362c"


def _protein(c: Canvas, x: float, y: float, kind: str) -> None:
    beads = list(_BEADS[:7] if kind == "shortened" else _BEADS)
    if kind == "harmful_swap":
        beads[5] = SWAPPED
    elif kind == "harmless_swap":
        beads[10] = SWAPPED
    spots = [(x + 122 + 37.5 * k, y + 62 + 6 * (-1) ** k) for k in range(len(beads))]
    _joined(c, spots)
    for (px, py), colour in zip(spots, beads):
        c.solid(ellipse(px, py, 18.5, 18.5), colour, depth=12, shadow=2, width=2)
    c.arrow([(x + 288, y + 98), (x + 288, y + 138)], 6, "#6b7a89", 22)
    cx, cy = x + 288, y + 262
    good = [(-128, -44), (-70, -92), (-24, -88), (-20, -44), (24, -38), (30, -86), (84, -88), (132, -34), (126, 44), (66, 92),
            (-20, 98), (-96, 78), (-138, 24)]
    bad = [(-128, -34), (-86, -84), (-30, -70), (8, -84), (44, -58), (86, -74), (136, -22), (112, 30), (128, 74), (52, 92),
           (-24, 72), (-92, 94), (-140, 36)]
    stub = [(-70, -30), (-24, -62), (30, -46), (66, -8), (50, 42), (-4, 60), (-60, 36)]
    shape = {"harmful_swap": bad, "shortened": stub}.get(kind, good)
    c.solid(smooth([(cx + px, cy + py) for px, py in shape], True), "#9cc3e6", depth=40, shadow=6, width=2.8)
    if kind == "harmful_swap":
        c.solid(ellipse(cx + 26, cy - 48, 17, 17), SWAPPED, depth=11, width=2)
    elif kind == "harmless_swap":
        c.solid(ellipse(cx + 84, cy + 58, 17, 17), SWAPPED, depth=11, width=2)
    fits = shape is good
    lx, ly = (cx + 2, cy - 70) if fits else (cx + 214, cy - 62)
    c.solid(rounded(lx - 23, ly - 27, lx + 23, ly + 23, 10), "#f2994a", depth=14, shadow=3, width=2.2)


def make_protein_changes(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (x, y) in zip(spec.parts, corners):
        _protein(c, x, y, part)
    _letters(c, corners)
    return c.save(spec.asset_id)
