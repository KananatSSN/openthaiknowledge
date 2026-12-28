"""Offspring to count: fruits, flowers of one and two genes, and curly-winged flies.

Drawn with the illustration kit from ``otk.sets._support.cross_diagrams``. Every picture is original.
"""

from __future__ import annotations

from pathlib import Path

from .illustration import Canvas, ellipse, mix, place, smooth
from .mendel_pictures import PURPLE, WHITE, _flower as _pea_flower
from .process_pictures import _letters, _panels


# ---- Q27: fruits of a test cross --------------------------------------------

def _tomato(c: Canvas, x: float, y: float, shape: str, colour: str) -> None:
    skin = "#d63a2f" if colour == "red" else "#f2c22e"
    rx, ry = (48, 45) if shape == "round" else (31, 66)
    c.solid(ellipse(x, y, rx, ry), skin, depth=30, shadow=5, width=2.4, edge=mix(skin, "#3a1a08", 0.5))
    top = y - ry + 7
    for a in (-78, -40, 0, 40, 78):
        c.solid(place([(-5, 0), (0, 25), (5, 0)], x, top, a), "#4f8f3a", depth=4, width=1.4, edge="#2f5f22")
    c.line([(x, top + 2), (x + 4, top - 17)], 7, "#4f8f3a")


def make_fruit_test_cross(spec) -> Path:
    from otk.sets._support.cross_diagrams import FRUITS
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        fruits = [kind for kind, n in FRUITS[part].items() for _ in range(n)]
        for k, (shape, colour) in enumerate(fruits):
            _tomato(c, px + 130 + 116 * (k % 4), py + 112 + 172 * (k // 4), shape, colour)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q28: sixteen flowers from AaBb x AaBb ----------------------------------

def make_two_gene_flowers(spec) -> Path:
    from otk.sets._support.cross_diagrams import GRIDS
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        purple, pink, white = GRIDS[part]
        for k, colour in enumerate([PURPLE] * purple + ["#f08fb0"] * pink + [WHITE] * white):
            _pea_flower(c, px + 148 + 108 * (k % 4), py + 62 + 91 * (k // 4), 0.62, colour)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q29: four flowers from one gene ----------------------------------------

def make_flower_ratios(spec) -> Path:
    from otk.sets._support.cross_diagrams import RATIOS

    from .inheritance_pictures import _bloom
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        red, pink, white = RATIOS[part]
        for k, colour in enumerate(["red"] * red + ["pink"] * pink + ["white"] * white):
            _bloom(c, px + 210 + 200 * (k % 2), py + 104 + 184 * (k // 2), 0.98, colour)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q30: curly and straight wings ------------------------------------------

def _fly(c: Canvas, x: float, y: float, curly: bool, size: float = 1.0) -> None:
    """A fruit fly from above, head up."""
    def at(points):
        return place(points, x, y, 0, size)
    for side in (-1, 1):
        for path in ([(8, -14), (24, -24), (30, -38)], [(9, -8), (28, -6), (38, 2)], [(8, 0), (24, 14), (30, 30)]):
            c.line(at([(side * a, b) for a, b in path]), 2.4 * size, "#5b4326")
    c.solid(at(ellipse(0, 20, 13, 24)), "#d9a458", depth=12, width=1.8)
    for dy in (12, 22, 31):
        c.line(at([(-11, dy), (11, dy)]), 3.4 * size, "#6b4a22")
    if curly:
        wings = [(5, -8), (24, 0), (40, 20), (60, 24), (62, 6), (50, 4), (54, 34), (36, 46), (18, 28)]
    else:
        wings = [(4, -10), (17, 2), (22, 30), (17, 56), (7, 60), (2, 34)]
    for side in (-1, 1):
        shape = at(smooth([(side * a, b) for a, b in wings], True))
        c.shape(shape, "#dfeaf2", depth=5, alpha=0.82)
        c.outline(shape + shape[:1], 2.2, "#6c7f8e")
        vein = [(6, -4), (22, 14), (38, 32)] if curly else [(5, -4), (12, 24), (12, 52)]
        c.line(at(smooth([(side * a, b) for a, b in vein])), 1.6, "#8fa2b0")
    c.solid(at(ellipse(0, -10, 13, 16)), "#c98f45", depth=11, width=1.8)
    c.solid(at(ellipse(0, -31, 11, 9)), "#c98f45", depth=7, width=1.8)
    for side in (-1, 1):
        c.solid(at(ellipse(side * 10, -32, 6.5, 8)), "#c62f2f", depth=6, width=1.4)


def make_curly_flies(spec) -> Path:
    from otk.sets._support.cross_diagrams import FLIES
    c = Canvas(1200, 830)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        curly, _ = FLIES[part]
        for k in range(12):
            _fly(c, px + 134 + 118 * (k % 4), py + 66 + 122 * (k // 4), k < curly, 0.84)
    _letters(c, corners)
    return c.save(spec.asset_id)
