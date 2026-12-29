"""Block cells, tissue mass against sucrose, stages of division, crossing over and gametes.

Drawn with the illustration kit from ``otk.sets._support.division_diagrams``. Every picture
is original; the masses are illustrative.
"""

from __future__ import annotations

from pathlib import Path

from .cell_pictures import MATERNAL, PATERNAL, _cell, _chromosome, _pulled, _spindle
from .illustration import INK, Canvas, ellipse, mix, smooth
from .process_pictures import _letters, _panels


# ---- Q13: one volume, four shapes -------------------------------------------

def _boxes(c: Canvas, x: float, y: float, size, unit: float) -> None:
    """A block of unit cubes seen from the front, above and to the right; (x, y) is its front lower left."""
    w, d, h = size
    ox, oy = unit * 0.44, -unit * 0.34

    def at(px, py, pz):
        return x + px * unit + py * ox, y - pz * unit + py * oy
    for face, colour in (([at(0, 0, h), at(w, 0, h), at(w, d, h), at(0, d, h)], "#f7cf9f"),
                         ([at(w, 0, 0), at(w, d, 0), at(w, d, h), at(w, 0, h)], "#c97f45"),
                         ([at(0, 0, 0), at(w, 0, 0), at(w, 0, h), at(0, 0, h)], "#eba869")):
        c.shape(face, colour, depth=0)
    lines = [[at(k, 0, 0), at(k, 0, h), at(k, d, h)] for k in range(w + 1)]
    lines += [[at(0, 0, k), at(w, 0, k), at(w, d, k)] for k in range(h + 1)]
    lines += [[at(0, k, h), at(w, k, h), at(w, k, 0)] for k in range(d + 1)]
    for line in lines:
        c.line(line, 2.6, "#7c4518")


def make_block_cells(spec) -> Path:
    from otk.sets._support.division_diagrams import BLOCKS
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (x, y) in zip(spec.parts, corners):
        (w, d, h), pieces = BLOCKS[part]
        if pieces > 1:
            for k in range(pieces):
                _boxes(c, x + 116 + 108 * (k % 4), y + 178 + 132 * (k // 4), (w, d, h), 58)
            continue
        unit = 58
        wide, high = unit * (w + 0.44 * d), unit * (h + 0.34 * d)
        _boxes(c, x + 312 - wide / 2, y + 206 + high / 2, (w, d, h), unit)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q14: change in mass against sucrose ------------------------------------

def make_tissue_mass(spec) -> Path:
    c = Canvas(1200, 760)
    x0, x1, y0, step = 170, 1070, 300, 9.6            # y0 is the line of no change
    c.shape([(x0, y0 - 24 * step), (x1, y0 - 24 * step), (x1, y0), (x0, y0)], "#edf6ee", depth=0)
    c.shape([(x0, y0), (x1, y0), (x1, y0 + 34 * step), (x0, y0 + 34 * step)], "#fbf0ec", depth=0)
    for value in (20, 10, 0, -10, -20, -30):
        y = y0 - value * step
        c.line([(x0, y), (x1, y)], 4 if value == 0 else 1.8, INK if value == 0 else "#cdd6de")
        c.text(x0 - 44, y, f"{'+' if value > 0 else '−' if value < 0 else ''}{abs(value)}", 25)
    xs = [x0 + (x1 - x0) * k / 10 for k in range(11)]
    for k, x in enumerate(xs):
        c.line([(x, y0 - 24 * step), (x, y0 + 34 * step)], 1.6, "#d9e0e7")
        c.text(x, y0 + 34 * step + 28, str(2 * k), 25)
    c.line([(x0, y0 - 24 * step), (x0, y0 + 34 * step), (x1, y0 + 34 * step)], 4, INK)
    for name, values, colour in (("A", spec.a, "#2f7d4f"), ("B", spec.b, "#c0483a")):
        points = [(x, y0 - v * step) for x, v in zip(xs, values)]
        c.line(points, 6, colour)
        for px, py in points:
            c.solid(ellipse(px, py, 9.5, 9.5), "#ffffff", depth=0, edge=colour, width=4)
        c.solid(ellipse(x1 + 46, points[-1][1], 25, 25), colour, depth=12, width=2)
        c.text(x1 + 46, points[-1][1], name, 30, "#ffffff")
    c.text(620, 712, "sucrose (%)", 27)
    c.text(96, 36, "Δm (%)", 27)
    return c.save(spec.asset_id)


# ---- Q18: counting chromosomes ----------------------------------------------

def make_division_counts(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        x, y = px + 306, py + 196
        _cell(c, x, y, 206, 170)
        _spindle(c, x, y, 144, 150)
        columns = [(x - 116, 60, MATERNAL), (x - 38, 60, PATERNAL), (x + 36, 38, MATERNAL), (x + 100, 38, PATERNAL)]
        if part == "metaphase":
            for cx, size, colour in columns:
                _chromosome(c, cx, y, size, colour, 90)
        elif part == "anaphase":
            for cx, size, colour in columns:
                for pole in (-1, 1):
                    _pulled(c, cx, y + pole * 78, size * 0.6, colour, pole)
        elif part == "anaphase1":
            for cx, size, first, second in ((x - 56, 76, MATERNAL, PATERNAL), (x + 56, 50, PATERNAL, MATERNAL)):
                _chromosome(c, cx, y - 74, size, first, 90)
                _chromosome(c, cx, y + 74, size, second, 90)
        else:
            for cx, size, colour in ((x - 50, 66, MATERNAL), (x + 50, 42, PATERNAL)):
                for pole in (-1, 1):
                    _pulled(c, cx, y + pole * 78, size * 0.6, colour, pole)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q19: which arms change places ------------------------------------------

def _strands(c: Canvas, x: float, y: float, colour: str, half: float, letter: str, swaps=(None, None)) -> None:
    """One chromosome: two sister chromatids about (x, y), each arm tip free to carry another colour."""
    dark = mix(colour, "#101820", 0.35)
    for side, swap in zip((-1, 1), swaps):
        cx = x + 17 * side
        path = smooth([(cx + 4 * side, y - half), (cx, y - half * 0.5), (x + 9 * side, y), (cx, y + half * 0.5), (cx + 4 * side, y + half)], steps=16)
        c.tube(path, 21, colour, depth=14, shadow=2)
        if swap:
            c.tube(path[int(len(path) * 0.76):], 21, swap, depth=14)
    c.solid(ellipse(x, y, 17, 13), dark, depth=8, width=1.6)
    c.text(x, y - half - 26, letter, 25, dark)


def make_crossing_over(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c)
    other = "#3f9d6b"
    for part, (px, py) in zip(spec.parts, corners):
        x, y = px + 312, py + 208
        if part == "non_sisters":
            _strands(c, x - 62, y, MATERNAL, 128, "1", (None, PATERNAL))
            _strands(c, x + 62, y, PATERNAL, 128, "1", (MATERNAL, None))
            _swap(c, x - 40, x + 40, y + 98)
        elif part == "sisters":
            _strands(c, x - 62, y, MATERNAL, 128, "1")
            _strands(c, x + 62, y, PATERNAL, 128, "1")
            _swap(c, x - 82, x - 42, y + 98)
        elif part == "other_pair":
            _strands(c, x - 62, y, MATERNAL, 128, "1", (None, other))
            _strands(c, x + 62, y + 34, other, 94, "2", (MATERNAL, None))
            _swap(c, x - 40, x + 40, y + 98)
        else:
            _strands(c, x - 62, y, MATERNAL, 128, "1")
            _strands(c, x + 62, y, PATERNAL, 128, "1")
    _letters(c, corners)
    return c.save(spec.asset_id)


def _swap(c: Canvas, x0: float, x1: float, y: float) -> None:
    """A curved arrow under the two arms that change places."""
    mid, low = (x0 + x1) / 2, y + 74
    reach = max((x1 - x0) / 2 + 26, 44)
    for side in (-1, 1):
        c.arrow(smooth([(mid, low + 4), (mid + side * reach * 0.62, low), (mid + side * reach, low - 22)]), 5.5, "#4b5866", 21)


# ---- Q20: eggs and sperm with too many or too few ---------------------------

def _sex_chromosome(c: Canvas, x: float, y: float, kind: str, size: float = 1.0) -> None:
    colour = "#d8485f" if kind == "X" else "#3f78c4"
    half = (34 if kind == "X" else 19) * size
    c.tube(smooth([(x - 5, y - half), (x + 2, y - half * 0.3), (x + 1, y + half * 0.3), (x - 4, y + half)]), 13 * size, colour, depth=8)
    c.shape(ellipse(x + 2, y - half * 0.25, 6 * size, 6 * size), mix(colour, "#101820", 0.45), depth=4)
    c.text(x + 25 * size, y, kind, 25 * size, mix(colour, "#101820", 0.25))


def make_sex_gametes(spec) -> Path:
    from otk.sets._support.division_diagrams import GAMETES
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        egg, sperm = GAMETES[part]
        x, y = px + 206, py + 206
        c.solid(ellipse(x, y, 134, 134), "#e8d7ec", depth=18, shadow=6, width=2.2, edge="#a98bb3")
        c.solid(ellipse(x, y, 116, 116), "#fbd9b4", depth=20, width=2.6, edge="#b97845", shade=0.2)
        c.solid(ellipse(x, y, 70, 64), "#fdf3e6", depth=14, width=2.2, edge="#b97845", shade=0.12)
        for k, kind in enumerate(egg):
            _sex_chromosome(c, x - 10 + 60 * (k - (len(egg) - 1) / 2), y, kind)
        hx, hy = px + 438, y
        c.tube(smooth([(hx + 52, hy), (hx + 74, hy - 14), (hx + 90, hy + 10), (hx + 106, hy - 10), (hx + 116, hy + 2)]), 6, "#6f93bd", depth=4)
        c.solid(smooth([(hx - 84, hy), (hx - 48, hy - 50), (hx + 20, hy - 46), (hx + 58, hy), (hx + 20, hy + 46), (hx - 48, hy + 50)], True),
                "#a9c4e4", depth=30, shadow=5, width=2.6)
        c.solid(ellipse(hx - 14, hy, 58, 38), "#eef5fc", depth=12, width=2, edge="#6f93bd", shade=0.12)
        for k, kind in enumerate(sperm):
            _sex_chromosome(c, hx - 24 + 50 * (k - (len(sperm) - 1) / 2), hy, kind, 0.8)
    _letters(c, corners)
    return c.save(spec.asset_id)
