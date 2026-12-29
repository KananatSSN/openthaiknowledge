"""Kinds of lipid, ends of sugars, side chains, water's bonds and an enzyme's energy hill.

Drawn with the illustration kit from ``otk.sets._support.compound_diagrams``. Every picture is
original; chains and energies are schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels

BOND = "#33404d"
RED, BLUE = "#c8372d", "#2f62b5"


def _chain(c: Canvas, x: float, y: float, bonds: int, doubles=(), step: float = 21, heading: float = 0) -> tuple[float, float]:
    """A zigzag of carbons; it turns after every double bond, drawn red."""
    turn = 1
    for k in range(bonds):
        a = math.radians(heading + (30 if k % 2 else -30))
        nx, ny = x + step * math.cos(a), y + step * math.sin(a)
        if k in doubles:
            ox, oy = 7 * math.sin(a), -7 * math.cos(a)
            c.line([(x, y), (nx, ny)], 5.4, RED)
            c.line([(x + ox, y + oy), (nx + ox, ny + oy)], 5.4, RED)
            heading += 34 * turn
            turn = -turn
        else:
            c.line([(x, y), (nx, ny)], 4.6, BOND)
        x, y = nx, ny
    return x, y


def _ring(cx: float, cy: float, r: float, sides: int = 6, start: float = 0) -> list[tuple[float, float]]:
    return [(cx + r * math.cos(math.radians(start + 360 * k / sides)), cy + r * math.sin(math.radians(start + 360 * k / sides)))
            for k in range(sides)]


# ---- Q4: kinds of lipid -----------------------------------------------------
def make_lipid_kinds(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        if part in ("straight_fat", "bent_oil"):
            c.solid(rounded(px + 84, py + 96, px + 128, py + 330, 20), "#e9c46a", depth=14, shadow=4, width=2.6)
            for k in range(3):
                y = py + 130 + 83 * k
                c.line([(px + 126, y), (px + 158, y)], 4.6, BOND)
                c.solid(ellipse(px + 142, y, 12, 12), RED, depth=7, shadow=1.5, width=2)
                if part == "straight_fat":
                    _chain(c, px + 158, y, 19)
                else:
                    _chain(c, px + 158, y, 17, ((6, 9), (6, 9, 12), (6, 9))[k])
        elif part == "phospholipid":
            for dy in (-42, 42):
                c.line([(px + 178, py + 204), (px + 214, py + 204 + dy)], 5, BOND)
            c.solid(rounded(px + 156, py + 146, px + 196, py + 262, 18), "#e9c46a", depth=13, shadow=3, width=2.6)
            c.line([(px + 122, py + 204), (px + 158, py + 204)], 5, BOND)
            c.solid(ellipse(px + 100, py + 204, 46, 46), "#e08a2e", depth=24, shadow=5, width=2.8)
            c.text(px + 100, py + 204, "PO₄", 28, "#ffffff")
            _chain(c, px + 214, py + 162, 17)
            _chain(c, px + 214, py + 246, 16, (8,))
        else:
            r, x, y = 47, px + 150, py + 250
            w = r * math.sqrt(3)
            rings = [_ring(x, y, r, 6, 30), _ring(x + w, y, r, 6, 30), _ring(x + 1.5 * w, y - 1.5 * r, r, 6, 30)]
            last = rings[2]                                # the five-sided ring shares this one's right side
            a, b = last[0], last[5]
            five = [a, b, (b[0] + 0.95 * r, b[1] - 0.31 * r), (b[0] + 1.54 * r, (a[1] + b[1]) / 2), (a[0] + 0.95 * r, a[1] + 0.31 * r)]
            for shape in (*rings, five):
                c.shape(shape, "#f6e3b0", depth=0)
            for shape in (*rings, five):
                c.outline(shape, 5, BOND)
            tip = _chain(c, *five[2], 7, step=30, heading=-12)
            for x, y in (rings[2][5], rings[1][3]):       # the two methyl groups, on shared corners
                c.line([(x, y), (x, y - 34)], 5, BOND)
            c.line([rings[0][2], (rings[0][2][0] - 30, rings[0][2][1] + 18)], 5, BOND)
            c.text(rings[0][2][0] - 56, rings[0][2][1] + 30, "HO", 27, RED)
            assert tip[0] < px + 570
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q5: ends of sugars -----------------------------------------------------
def _sugar(c: Canvas, x: float, y: float, r: float, colour: str = "#f2c14e", sides: int = 6) -> None:
    c.solid(_ring(x, y, r, sides, 0 if sides == 6 else 180), colour, depth=r * 0.4, shadow=3, width=2.8)


def make_sugar_ends(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c)

    def free_end(x, y, r):
        c.line([(x + r, y), (x + r + 26, y)], 6, BOND)
        c.solid(ellipse(x + r + 34, y, 15, 15), RED, depth=9, shadow=2, width=2.2)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 288, py + 205
        if part == "glucose":
            _sugar(c, cx - 14, cy, 66)
            free_end(cx - 14, cy, 66)
        elif part in ("maltose", "sucrose"):
            c.line([(cx - 60, cy), (cx + 40, cy)], 7, BOND)
            c.solid(ellipse(cx - 8, cy, 13, 13), "#8a97a5", depth=7, width=2.2)
            _sugar(c, cx - 98, cy, 62)
            if part == "maltose":
                _sugar(c, cx + 82, cy, 62)
                free_end(cx + 82, cy, 62)
            else:
                _sugar(c, cx + 80, cy, 58, "#8cc084", 5)
        else:
            spots = [(px + 72 + 31 * k, py + 218 + 74 * math.sin(k * 0.95)) for k in range(14)]
            c.line(smooth(spots), 7, BOND)
            for x, y in spots:
                _sugar(c, x, y, 21)
            free_end(*spots[-1], 21)
    c.solid(ellipse(330, 856, 13, 13), RED, depth=8, width=2.2)
    c.text(620, 856, "= end that can open to an aldehyde", 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q6: side chains --------------------------------------------------------
def make_side_chains(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        ax, ay = px + 150, py + 204                       # the carbon every amino acid shares
        c.solid(rounded(px + 186, py + 112, px + 556, py + 296, 60), "#e6f0dc", depth=0, width=2, edge="#b8cfa2")
        for dy, words, colour in ((-92, "NH₃⁺", BLUE), (92, "COO⁻", RED)):
            c.line([(ax, ay), (ax, ay + 0.74 * dy)], 5, BOND)
            c.text(ax, ay + dy, words, 30, colour)
        c.line([(ax, ay), (ax - 44, ay)], 5, BOND)
        c.text(ax - 62, ay, "H", 30)
        s, up = 52, 26
        zig = [(ax, ay), (ax + s, ay - up), (ax + 2 * s, ay + up), (ax + 3 * s, ay - up), (ax + 4 * s, ay + up), (ax + 5 * s, ay - up)]
        if part == "glutamate":
            c.line(zig[:4], 5, BOND)
            x, y = zig[3]
            c.line([(x - 4, y), (x - 4, y - 32)], 4.6, BOND)
            c.line([(x + 5, y), (x + 5, y - 32)], 4.6, BOND)
            c.text(x, y - 48, "O", 30, RED)
            c.line([(x, y), (x + 38, y + 20)], 5, BOND)
            c.text(x + 62, y + 28, "O⁻", 30, RED)
        elif part == "lysine":
            c.line([*zig[:5], (zig[4][0] + 32, zig[4][1] - 32)], 5, BOND)
            c.text(zig[5][0] + 28, zig[5][1] - 8, "NH₃⁺", 30, BLUE)
        elif part == "cysteine":
            c.line([*zig[:2], (zig[1][0] + 34, zig[1][1] + 34)], 5, BOND)
            c.text(zig[2][0] + 10, zig[2][1] + 6, "SH", 30, "#8a6d00")
        else:
            c.line(zig[:3], 5, BOND)
            (x, y), r = zig[2], 48
            ring = _ring(x + r, y, r, 6, 0)
            c.outline(ring, 5, BOND)
            inner = _ring(x + r, y, r * 0.76, 6, 0)
            for k in (0, 2, 4):
                c.line([inner[k], inner[k + 1]], 4.6, BOND)
            c.line([ring[0], (ring[0][0] + 26, ring[0][1])], 5, BOND)
            c.text(ring[0][0] + 54, ring[0][1], "OH", 30, RED)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q8: water --------------------------------------------------------------
def make_water_bonds(spec) -> Path:
    c = Canvas(1200, 830)
    c.solid(rounded(12, 12, 1188, 818, 30), "#e8f3fb", depth=0, width=2.4, edge="#b6cfe2")
    arm = 118

    def atoms(x, y, turn):
        return [(x + arm * math.cos(math.radians(turn + s * 52.25)), y + arm * math.sin(math.radians(turn + s * 52.25))) for s in (-1, 1)]
    waters = {"middle": (590, 395, 40), "right": (960, 336, 20), "low": (520, 652, 190), "left": (250, 300, 25), "far": (215, 630, -60)}
    # Dashed: from a hydrogen of one molecule to the oxygen of the next.
    links = [("middle", 0, "right"), ("middle", 1, "low"), ("left", 1, "middle"), ("low", 0, "far")]
    for giver, which, taker in links:
        hx, hy = atoms(*waters[giver])[which]
        ox, oy, _ = waters[taker]
        for k in range(13):
            if k % 2 == 0:
                a, b = k / 13, (k + 1) / 13
                c.line([(hx + (ox - hx) * a, hy + (oy - hy) * a), (hx + (ox - hx) * b, hy + (oy - hy) * b)], 7, "#5a7fa3")
    for x, y, turn in waters.values():
        for hx, hy in atoms(x, y, turn):
            c.line([(x, y), (hx, hy)], 25, "#4a5663")
            c.tube([(x, y), (hx, hy)], 19, "#a9b6c2", depth=8)
            c.solid(ellipse(hx, hy, 33, 33), "#f7f9fb", depth=18, shadow=4, width=2.6, edge="#7d8b99")
            c.text(hx, hy, "H", 27)
        c.solid(ellipse(x, y, 58, 58), "#dc4b3c", depth=32, shadow=6, width=3)
        c.text(x, y, "O", 38, "#ffffff")
    bond, _ = atoms(*waters["right"])
    hx, hy = atoms(*waters["middle"])[1]
    ox, oy, _ = waters["low"]
    far = atoms(*waters["left"])[0]
    tips = {"covalent": ((960 + 0.62 * (bond[0] - 960), 336 + 0.62 * (bond[1] - 336)), (900, 130)),
            "hydrogen_bond": ((hx + 0.36 * (ox - hx), hy + 0.36 * (oy - hy)), (760, 600)),
            "oxygen": ((620, 352), (640, 150)), "hydrogen": ((far[0] - 6, far[1] - 22), (250, 90))}
    for i, part in enumerate(spec.parts):
        c.label(*tips[part], str(i + 1))
    return c.save(spec.asset_id)


# ---- Q9: an enzyme's energy hill --------------------------------------------
def make_energy_hill(spec) -> Path:
    from otk.sets._support.compound_diagrams import ENERGY_ARROWS, LEVELS
    c = Canvas(1200, 830)
    left, right, top, base = 90, 1150, 60, 740

    def y_of(level):
        return base - (base - top) * level / 100

    def curve(peak):
        points = []
        for k in range(181):
            t = k / 180
            rise = LEVELS["substrate"] + (LEVELS["product"] - LEVELS["substrate"]) / (1 + math.exp(-(t - 0.56) / 0.035))
            hill = math.exp(-((t - 0.48) / 0.125) ** 2)
            points.append((left + 40 + 590 * t, y_of(rise + hill * (peak - rise))))
        return points
    without, helped = curve(LEVELS["peak"]), curve(LEVELS["enzyme_peak"])
    for name in ("peak", "enzyme_peak", "substrate"):      # levels carried across to the arrows
        start = {"peak": 420, "enzyme_peak": 420, "substrate": 300}[name]
        for k in range(int((1130 - start) / 24)):
            c.line([(start + 24 * k, y_of(LEVELS[name])), (start + 24 * k + 13, y_of(LEVELS[name]))], 2.6, "#93a1af")
    c.line(without, 7, "#7a8794")
    c.line(helped, 7, "#2f7fc4")
    c.line([(without[-1][0], y_of(LEVELS["product"])), (1130, y_of(LEVELS["product"]))], 2.6, "#93a1af")
    c.line([(left, top - 20), (left, base), (right, base)], 4, INK)
    c.text(152, 26, "Energy", 27)
    c.text(620, base + 44, "Course of the reaction", 27)
    c.text(186, y_of(LEVELS["substrate"]) + 32, "substrate", 25)
    c.text(650, y_of(LEVELS["product"]) + 32, "product", 25)
    c.text(256, 118, "without enzyme", 25, mix("#7a8794", "#1c2430", 0.4))
    c.text(228, y_of(LEVELS["enzyme_peak"]) - 6, "with enzyme", 25, "#1f5f9a")
    places = {"barrier": 760, "enzyme_barrier": 860, "saved": 960, "released": 1060}
    for i, part in enumerate(spec.parts):
        low, high = (y_of(LEVELS[name]) for name in ENERGY_ARROWS[part])
        x, middle = places[part], (low + high) / 2
        for a, b in ((low, high), (high, low)):
            c.arrow([(x, middle), (x, b)], 5, INK, 20)
        c.badge(x, middle, str(i + 1))
    return c.save(spec.asset_id)
