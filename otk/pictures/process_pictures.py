"""Junction, pathway, molecule, transport and inheritance plates.

Drawn with the illustration kit from the specs in
``otk.sets._support.process_diagrams``. Every picture is original.
"""

from __future__ import annotations

import math
from pathlib import Path

from .cell_pictures import MATERNAL, PATERNAL, _golgi, _nucleus
from .illustration import INK, LEADER, Canvas, Point, ellipse, mix, place, rounded, smooth

MEMBRANE = "#c98a5a"
CYTOPLASM = "#fdeee2"
OUTSIDE = "#e9f3f9"
CARGO = "#8c5bb0"


def _panels(c: Canvas, fill: str = "#f6f9fb") -> list[Point]:
    """Four framed panels, A-D; returns their top-left corners. Letters are drawn last."""
    corners = [(12, 12), (612, 12), (12, 427), (612, 427)]
    for x, y in corners:
        c.solid(rounded(x, y, x + 576, y + 391, 24), fill, depth=0, edge="#c3ced9", width=2)
    return corners


def _letters(c: Canvas, corners: list[Point]) -> None:
    for letter, (x, y) in zip("ABCD", corners):
        c.badge(x + 42, y + 42, letter)


# ---- Q3: cell junctions -----------------------------------------------------

JUNCTION_PLACES = {
    "tight": ((600, 118), (70, 150)),
    "desmosome": ((640, 330), (1130, 250)),
    "gap": ((612, 545), (1130, 520)),
    "hemidesmosome": ((330, 704), (70, 640)),
}


def make_cell_junctions(spec) -> Path:
    """Two neighbouring cells on their basement membrane, with four kinds of junction."""
    c = Canvas(1200, 830)
    c.solid(rounded(150, 735, 1050, 772, 16), "#e2c98f", depth=16, shadow=5, edge="#a98a4a")
    for k in range(29):
        x = 172 + 30 * k
        c.line(smooth([(x, 746), (x + 9, 758), (x + 20, 750)], steps=5), 2.6, "#b5964f", 0.8)
    for x0, x1, nucleus in ((150, 580, 340), (620, 1050, 860)):
        c.solid(rounded(x0, 50, x1, 705, 40), MEMBRANE, depth=16, shadow=8, edge="#80502c")
        c.solid(rounded(x0 + 15, 65, x1 - 15, 690, 30), CYTOPLASM, depth=22, shade=0.12,
                edge="#a96f45", width=1.8)
        _nucleus(c, nucleus, 380, 92)
    # Tight junction: rows of sealing beads that close the gap.
    for k in range(5):
        y = 88 + 25 * k
        for x in (588, 612):
            c.solid(ellipse(x, y, 14, 11), "#4fa39a", depth=10, width=1.6)
    # Desmosome: a plaque in each cell, filaments fanning inward, strands across the gap.
    for k in range(7):
        y = 296 + 13 * k
        c.line(smooth([(578, y), (600, y + 4 * (-1) ** k), (622, y)], steps=6), 4.4, "#3d7a4b")
    for side in (-1, 1):
        for k in range(7):
            y = 300 + 11 * k
            fan = smooth([(600 + side * 38, y), (600 + side * 78, y + (k - 3) * 9),
                          (600 + side * 128, y + (k - 3) * 22)])
            c.line(fan, 3.4, "#6f9c55")
        c.solid(rounded(*sorted((600 + side * 30, 600 + side * 52))[:1], 286,
                        max(600 + side * 30, 600 + side * 52), 384, 10), "#5c8f3f", depth=10)
    # Gap junction: channels through both membranes, with small molecules passing.
    for k in range(3):
        y = 500 + 45 * k
        for wall in (-13, 13):
            for side in (-1, 1):
                x0, x1 = sorted((600 + side * 2, 600 + side * 42))
                c.solid(rounded(x0, y + wall - 6, x1, y + wall + 6, 6), "#d99a2b", depth=8,
                        width=1.6)
        for x in (540, 572, 604, 640, 668):
            c.shape(ellipse(x + 7 * (k - 1), y, 4.6, 4.6), PATERNAL, depth=4)
    # Hemidesmosome: half a desmosome, holding the cell to the basement membrane.
    for k in range(7):
        x = 297 + 11 * k
        c.line(smooth([(x, 672), (x + (k - 3) * 6, 630), (x + (k - 3) * 15, 588)]), 3.4, "#c48a98")
        c.line([(x, 700), (x, 742)], 4.4, "#8d3350")
    c.solid(rounded(284, 668, 376, 690, 10), "#b8506d", depth=10)
    for i, part in enumerate(spec.parts):
        c.label(*JUNCTION_PLACES[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q8: where foods join respiration ---------------------------------------

def _pill(c: Canvas, x: float, y: float, words: str, colour: str, half: float) -> None:
    c.solid(rounded(x - half, y - 32, x + half, y + 32, 26), colour, depth=20, shadow=5)
    c.text(x, y, words, 27, "#ffffff")


def make_respiration_map(spec) -> Path:
    """Glucose to the electron transport chain; numbered arrows mark four ways in."""
    c = Canvas(1200, 900)
    c.solid(rounded(16, 14, 1184, 886, 40), "#fdf3e7", depth=16, shade=0.1, edge="#dcc3a4")
    c.solid(rounded(478, 268, 1150, 852, 150), "#e08a4f", depth=26, shadow=8, edge="#96491d")
    c.solid(rounded(502, 292, 1126, 828, 130), "#fbdcc0", depth=18, edge="#b8622c", shade=0.14)
    c.text(980, 236, "Mitochondrion", 26, "#96491d")
    c.text(128, 60, "Cytosol", 26, "#94744c")
    flow = "#54606e"
    c.arrow([(300, 134), (300, 236)], 8, flow, 30)
    c.arrow([(300, 304), (300, 436)], 8, flow, 30)
    c.arrow([(396, 470), (538, 470)], 8, flow, 30)
    c.arrow([(690, 504), (716, 562)], 8, flow, 30)
    # The cycle: four arcs, each with its own arrowhead.
    centre = (764, 672)
    for k in range(4):
        arc = [(centre[0] + 98 * math.cos(math.radians(a)), centre[1] + 98 * math.sin(math.radians(a)))
               for a in range(-122 + 90 * k, -48 + 90 * k, 4)]
        c.arrow([*arc[:-6], arc[-1]], 15, "#3f8f5a", 40)
    c.text(centre[0], centre[1] - 17, "Krebs", 27, "#23633a")
    c.text(centre[0], centre[1] + 17, "cycle", 27, "#23633a")
    c.arrow([(872, 640), (960, 590)], 8, flow, 30)
    _pill(c, 300, 100, "Glucose", "#c0504d", 100)
    _pill(c, 300, 270, "G3P", "#c9762b", 76)
    _pill(c, 300, 470, "Pyruvate", "#a8892a", 104)
    _pill(c, 660, 470, "Acetyl CoA", "#4d8f86", 118)
    _pill(c, 1010, 548, "ETC", "#5a6fb5", 72)
    ways = {"g3p": ((96, 270), (216, 270)), "pyruvate": ((96, 470), (188, 470)),
            "acetyl_coa": ((660, 150), (660, 430)), "krebs": ((330, 720), (652, 690))}
    for i, part in enumerate(spec.parts):
        start, end = ways[part]
        c.line([start, end], 15, "#ffffff", 0.9)
        c.arrow([start, end], 8, "#b3263a", 34)
        c.badge(*start, str(i + 1), 31)
    return c.save(spec.asset_id)


# ---- Q11: polysaccharides ---------------------------------------------------

def _sugar(c: Canvas, x: float, y: float, angle: float, up: int, group: str, r: float = 34,
           colour: str = "#e9b44c") -> None:
    """One ring; its CH2OH stub points up or down, and ``group`` hangs on the other side."""
    ring = [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a)) * 0.82)
            for a in range(0, 360, 60)]
    if group:
        c.line(place([(-r * 0.45, up * r * 0.6), (-r * 0.6, up * (r + 16))], x, y, angle), 3.4, INK)
        c.line(place([(r * 0.45, -up * r * 0.6), (r * 0.6, -up * (r + 20))], x, y, angle), 3.4, INK)
        (hx, hy), = place([(-r * 0.6, up * (r + 22))], x, y, angle)
        c.shape(ellipse(hx, hy, 8, 8), "#5f7486", depth=6)
        (gx, gy), = place([(r * 0.6, -up * (r + 36))], x, y, angle)
        c.text(gx, gy, group, 17, "#1f5fa8" if group.startswith("N") else "#7a3b2e")
    c.solid(place(ring, x, y, angle), colour, depth=14, shadow=3)
    (ox, oy), = place([(r * 0.5, up * r * 0.71)], x, y, angle)
    c.shape(ellipse(ox, oy, 6.5, 6.5), "#cc3b33", depth=5)


def _bond(c: Canvas, a: Point, b: Point) -> None:
    c.line([a, b], 5, INK)
    c.shape(ellipse((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 7.5, 7.5), "#cc3b33", depth=5)


def _straight(c: Canvas, x: float, y: float, group: str, colour: str) -> None:
    """Two parallel chains; every second unit is turned over (beta links)."""
    for row in (0, 1):
        cy = y + 116 + 176 * row
        spots = [(x + 110 + 121 * k, cy) for k in range(4)]
        c.line([(x + 48, cy), (x + 536, cy)], 5, INK)
        for a, b in zip(spots, spots[1:]):
            _bond(c, a, b)
        for k, (sx, sy) in enumerate(spots):
            _sugar(c, sx, sy, 0, -1 if k % 2 == 0 else 1, group, colour=colour)


def _coil(c: Canvas, x: float, y: float) -> None:
    """An unbranched helix (alpha links)."""
    turns = [(x + 60 + 452 * t / 84, y + 204 - 84 * math.sin(t * 2 * math.pi / 21),
              math.cos(t * 2 * math.pi / 21)) for t in range(85)]
    for back in (True, False):
        run: list[Point] = []
        for px, py, depth in turns:
            if (depth > 0) == back:
                run.append((px, py))
            elif len(run) > 1:
                c.line(run, 6, INK, 0.45 if back else 1)
                run = []
        if len(run) > 1:
            c.line(run, 6, INK, 0.45 if back else 1)
        for px, py, depth in turns[::3]:
            if (depth > 0) == back:
                _sugar(c, px, py, 0, 1, "", 17 if back else 21,
                       mix("#8fc07a", "#ffffff", 0.45 if back else 0))


def _tree(c: Canvas, x: float, y: float) -> None:
    """A highly branched chain (alpha links with many branch points)."""
    step = 35
    main = [(x + 62 + step * k, y + 200) for k in range(13)]
    chains = [main]
    # (unit it leaves the main chain at, up or down, its length, unit it forks at, fork's length)
    for unit, way, count, fork, more in ((1, -1, 5, 1, 4), (7, -1, 5, 0, 4), (4, 1, 5, 1, 4),
                                         (10, 1, 2, 0, 2)):
        for level, (parent, length) in enumerate(((unit, count), (fork, more))):
            px, py = (main if level == 0 else chains[-1][2:])[parent]
            chains.append([(px, py), (px + 20, py + way * 29)]
                          + [(px + 40 + step * k, py + way * 58) for k in range(length)])
    for chain in chains:
        for a, b in zip(chain, chain[1:]):
            c.line([a, b], 5, INK)
    for px, py in sorted({spot for chain in chains for spot in chain}):
        _sugar(c, px, py, 0, 1, "", 15, "#d98a8a")


def make_polymer_panels(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (x, y) in zip(spec.parts, corners):
        if part == "amylose":
            _coil(c, x, y)
        elif part == "glycogen":
            _tree(c, x, y)
        else:
            _straight(c, x, y, "OH" if part == "cellulose" else "NHCOCH₃", "#e9b44c")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q13: steroids ----------------------------------------------------------

def _steroid_atoms() -> dict[int | str, Point]:
    """Standard flat layout, bond length 1, y downwards, centred on ring A."""
    h = math.sqrt(3) / 2
    at: dict[int | str, Point] = {
        1: (0, -1), 2: (-h, -0.5), 3: (-h, 0.5), 4: (0, 1), 5: (h, 0.5), 10: (h, -0.5),
        6: (2 * h, 1), 7: (3 * h, 0.5), 8: (3 * h, -0.5), 9: (2 * h, -1), 11: (2 * h, -2),
        12: (3 * h, -2.5), 13: (4 * h, -2), 14: (4 * h, -1)}
    apothem, around = 0.5 / math.tan(math.pi / 5), 0.5 / math.sin(math.pi / 5)
    cx, cy = 4 * h + apothem, -1.5
    for atom, a in ((17, 288), (16, 0), (15, 72)):
        at[atom] = (cx + around * math.cos(math.radians(a)), cy + around * math.sin(math.radians(a)))
    at[19] = (h, -1.5)
    at[18] = (4 * h, -3)
    at["O3"] = (-2 * h, 1)
    x, y = at[17]
    at["O17"] = (x + 0.31, y - 0.95)
    at[20] = (x + 0.31, y - 0.95)
    x, y = at[20]
    at[21] = (x - 0.80, y - 0.60)
    at["O20"] = at[22] = (x + 0.87, y - 0.50)
    at[23] = (x + 1.74, y)
    at[24] = (x + 2.61, y - 0.50)
    at[25] = (x + 3.48, y)
    at[26] = (x + 4.35, y - 0.50)
    at[27] = (x + 3.48, y + 1)
    return at


def make_steroid_panels(spec) -> Path:
    from otk.sets._support.process_diagrams import steroid_bonds

    c = Canvas(1200, 830)
    corners = _panels(c)
    atoms = _steroid_atoms()
    rings = ((1, 2, 3, 4, 5, 10), (5, 6, 7, 8, 9, 10), (8, 9, 11, 12, 13, 14), (13, 17, 16, 15, 14))
    for name, (x, y) in zip(spec.parts, corners):
        bonds = steroid_bonds(name)
        size = 45
        used = {a for bond in bonds for a in bond[:2]}
        xs, ys = [atoms[a][0] for a in used], [atoms[a][1] for a in used]
        ox = x + 300 - size * (min(xs) + max(xs)) / 2
        oy = y + 206 - size * (min(ys) + max(ys)) / 2

        def at(atom, ox=ox, oy=oy):
            return (ox + size * atoms[atom][0], oy + size * atoms[atom][1])
        for ring in rings:
            c.shape([at(a) for a in ring], "#e7eef6", depth=0)
        for a, b, order in bonds:
            (ax, ay), (bx, by) = at(a), at(b)
            if isinstance(b, str):      # stop short of the letter
                bx, by = ax + (bx - ax) * 0.68, ay + (by - ay) * 0.68
            length = math.hypot(bx - ax, by - ay)
            nx, ny = (ay - by) / length, (bx - ax) / length
            if order == 1:
                c.line([(ax, ay), (bx, by)], 4, INK)
            elif isinstance(b, str):
                for s in (-4.5, 4.5):
                    c.line([(ax + nx * s, ay + ny * s), (bx + nx * s, by + ny * s)], 4, INK)
            else:                       # second line inside the ring that holds the bond
                ring = next(r for r in rings if a in r and b in r)
                mx = sum(at(k)[0] for k in ring) / len(ring) - (ax + bx) / 2
                my = sum(at(k)[1] for k in ring) / len(ring) - (ay + by) / 2
                s = 9 if nx * mx + ny * my > 0 else -9
                tx, ty = (bx - ax) * 0.14, (by - ay) * 0.14
                c.line([(ax, ay), (bx, by)], 4, INK)
                c.line([(ax + tx + nx * s, ay + ty + ny * s), (bx - tx + nx * s, by - ty + ny * s)],
                       4, INK)
        for a, b, order in bonds:
            if isinstance(b, str):
                px, py = at(b)
                words = "O" if order == 2 else ("HO" if b == "O3" else "OH")
                shift = 0 if order == 2 else (-11 if b == "O3" else 11)
                c.text(px + shift, py, words, 28, "#c02f2a")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q14: transport across the membrane -------------------------------------

def _water(c: Canvas, x: float, y: float, path: list[Point]) -> None:
    """Cytoplasm under ``path``, then the membrane along it."""
    foot = [p for p in rounded(x + 1, y + 1, x + 575, y + 390, 23) if p[1] > y + 300]
    c.shape([(x + 1, path[0][1]), *path, (x + 575, path[-1][1]), *foot], CYTOPLASM, depth=0)
    c.line(path, 21, mix(MEMBRANE, "#1c2430", 0.4))
    c.tube(path, 16, MEMBRANE, depth=10)
    c.line(path, 3, "#fbe6cf", 0.9)


def _pocket(x: float, y: float, cx: float, depth: float) -> list[Point]:
    """A flat membrane dipping into a round pocket that opens upwards at ``cx``."""
    ring = [(cx + 46 * math.sin(math.radians(a)), y + depth - 46 * math.cos(math.radians(a)))
            for a in range(-28, -333, -8)]
    left = [(x + 10, y), (cx - 74, y), (cx - 40, y + 3)]
    right = [(cx + 40, y + 3), (cx + 74, y), (x + 566, y)]
    return smooth(left[:2], steps=2) + smooth([left[1], left[2], *ring, right[0], right[1]], steps=3) \
        + [right[2]]


def _vesicle(c: Canvas, x: float, y: float, r: float, dots, colour: str) -> None:
    c.solid(ellipse(x, y, r, r), MEMBRANE, depth=10, shadow=3)
    c.solid(ellipse(x, y, r - 11, r - 11), OUTSIDE, depth=8, edge="#a96f45", width=1.6)
    for dx, dy in dots:
        c.shape(ellipse(x + dx, y + dy, 7, 7), colour, depth=6)


DOTS = ((-12, -8), (10, -12), (0, 6), (-14, 12), (15, 10))


def _exocytosis(c, x, y):
    path = _pocket(x, y + 150, x + 350, 58)
    _water(c, x, y, path)
    for dx, dy in ((-16, 60), (12, 66), (0, 40), (-6, 10), (12, -22), (-20, -34), (30, -50), (4, -62)):
        c.shape(ellipse(x + 350 + dx, y + 150 + dy, 7, 7), CARGO, depth=6)
    _golgi(c, x + 116, y + 312, 0)
    _vesicle(c, x + 238, y + 272, 38, DOTS, CARGO)
    c.arrow([(x + 278, y + 248), (x + 312, y + 228)], 7, LEADER, 26)
    c.arrow([(x + 424, y + 112), (x + 424, y + 42)], 8, LEADER, 30)


def _pinocytosis(c, x, y):
    path = _pocket(x, y + 150, x + 236, 58)
    _water(c, x, y, path)
    blue = "#3f8fc4"
    for dx, dy in ((-150, -60), (-96, -92), (-60, -44), (8, -60), (60, -96), (110, -52), (180, -84),
                   (240, -46), (0, -16), (-14, 56), (12, 62), (0, 34)):
        c.shape(ellipse(x + 236 + dx, y + 150 + dy, 6, 6), blue, depth=5)
    _vesicle(c, x + 372, y + 300, 40, DOTS, blue)
    c.arrow([(x + 162, y + 76), (x + 162, y + 124)], 7, LEADER, 26)
    c.arrow([(x + 288, y + 236), (x + 334, y + 270)], 7, LEADER, 26)


def _phagocytosis(c, x, y):
    cx, top = x + 296, y + 196
    path = smooth([(x + 10, top), (cx - 190, top), (cx - 142, top - 40), (cx - 104, top - 116),
                   (cx - 58, top - 124), (cx - 62, top - 86), (cx - 96, top - 28), (cx - 78, top + 34),
                   (cx, top + 56), (cx + 78, top + 34), (cx + 96, top - 28), (cx + 62, top - 86),
                   (cx + 58, top - 124), (cx + 104, top - 116), (cx + 142, top - 40), (cx + 190, top),
                   (x + 566, top)])
    _water(c, x, y, path)
    rod = place(rounded(-62, -25, 62, 25, 25), cx, top - 22, -16)
    for k in range(-2, 3):
        c.line(place([(k * 24, -24), (k * 24 + 5, -38)], cx, top - 22, -16), 3, "#3d7a4b")
        c.line(place([(k * 24, 24), (k * 24 - 5, 38)], cx, top - 22, -16), 3, "#3d7a4b")
    c.solid(rod, "#79b35c", depth=20, shadow=3)
    c.line(place(smooth([(-34, 2), (-14, -8), (6, 8), (30, -4)]), cx, top - 22, -16), 4, "#3d7a4b")
    c.arrow([(cx, y + 30), (cx, y + 96)], 8, LEADER, 30)


def _pump(c, x, y):
    top, cx = y + 190, x + 300
    _water(c, x, y, [(x + 10, top), (x + 566, top)])
    for side in (-1, 1):
        c.solid(place(smooth([(12, -62), (40, -66), (62, -30), (54, 30), (40, 66), (12, 62), (22, 0)],
                             True), cx, top, 0) if side == 1 else
                [(2 * cx - px, py) for px, py in
                 place(smooth([(12, -62), (40, -66), (62, -30), (54, 30), (40, 66), (12, 62),
                               (22, 0)], True), cx, top, 0)], "#5f86c9", depth=24, shadow=4)
    red = "#d0683c"
    for dx, dy in ((-190, -110), (-150, -60), (-110, -124), (-84, -72), (-30, -136), (44, -112),
                   (100, -70), (118, -132), (170, -96), (210, -56), (232, -128), (0, 4),
                   (-120, 92), (150, 116)):
        c.shape(ellipse(cx + dx, top + dy, 9, 9), red, depth=7)
    c.arrow([(cx, top + 130), (cx, top + 34)], 8, LEADER, 30)
    c.solid(ellipse(cx + 126, top + 62, 46, 26), "#f3c33c", depth=16, shadow=3)
    c.text(cx + 126, top + 62, "ATP", 24)


def make_transport_panels(spec) -> Path:
    draw = {"exocytosis": _exocytosis, "pinocytosis": _pinocytosis,
            "phagocytosis": _phagocytosis, "pump": _pump}
    c = Canvas(1200, 830)
    corners = _panels(c, OUTSIDE)
    for part, (x, y) in zip(spec.parts, corners):
        draw[part](c, x, y)
        c.outline(rounded(x, y, x + 576, y + 391, 24), 2, "#c3ced9")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q18: pooled families ---------------------------------------------------

def _person(c: Canvas, x: float, y: float, male: bool, share: float, r: float = 48) -> None:
    """Pedigree symbol: square male, circle female, filled by the share affected."""
    shape = rounded(x - r, y - r, x + r, y + r, 5) if male else ellipse(x, y, r, r)
    c.solid(shape, "#ffffff", depth=0, shadow=5, edge=INK, width=4)
    if share:
        inside = shape if share == 1 else [(min(px, x), py) for px, py in shape]
        c.shape(inside, MATERNAL, depth=18)
        c.outline(shape, 4, INK)


def make_inheritance_crosses(spec) -> Path:
    c = Canvas(1200, 600)
    for k, (parent, sons, daughters) in enumerate(spec.crosses):
        x = 305 + 590 * k
        c.solid(rounded(x - 280, 14, x + 280, 586, 26), "#f6f9fb", depth=0, edge="#c3ced9", width=2)
        c.line([(x - 110, 130), (x + 110, 130)], 4, INK)
        c.line([(x, 130), (x, 262)], 4, INK)
        c.line([(x - 110, 350), (x - 110, 262), (x + 110, 262), (x + 110, 350)], 4, INK)
        _person(c, x - 110, 130, True, float(parent == "father"))
        _person(c, x + 110, 130, False, float(parent == "mother"))
        for px, male, share in ((x - 110, True, sons), (x + 110, False, daughters)):
            _person(c, px, 386, male, float(share))
            c.text(px, 478, f"{int(share * 100)}%", 34)
        c.badge(x, 532, str(k + 1))
    return c.save(spec.asset_id)


# ---- Q19: additive genes ----------------------------------------------------

def make_polygene_bars(spec) -> Path:
    """Offspring numbers by phenotype; the shade deepens with each contributing allele."""
    c = Canvas(1200, 700)
    classes = 2 * spec.pairs + 1
    step = 960 / classes
    top = math.comb(2 * spec.pairs, spec.pairs)
    for k in range(classes):
        # The end classes must stay visible in print: every bar has to be counted.
        height = max(500 * math.comb(2 * spec.pairs, k) / top, 18)
        x = 150 + step * k
        colour = mix("#f7dfb8", "#7a2f1d", k / (classes - 1))
        c.solid(rounded(x + 5, 600 - height, x + step - 5, 600, min(8, height / 2.2)), colour,
                depth=min(16, height), shadow=4 if height > 20 else 0)
    c.arrow([(120, 602), (120, 60)], 4, INK, 24)
    c.arrow([(118, 602), (1150, 602)], 4, INK, 24)
    c.text(70, 78, "N", 34, italic=True)
    c.text(640, 655, "phenotype", 30)
    return c.save(spec.asset_id)
