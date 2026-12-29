"""Fly counts, test crosses, X chromosomes of fly couples, and feathers of cocks and hens.

Drawn with the illustration kit from ``otk.sets._support.pairing_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

from pathlib import Path

from otk.sets._support.pairing_diagrams import COUPLES, FEATHERS, TALLIES, TESTCROSS

from .illustration import INK, Canvas, ellipse, mix, place, rounded, smooth
from .process_pictures import _letters, _panels

BLACK, YELLOW, RED, GREY = "#3a3f4a", "#f2c230", "#d0304a", "#c3ccd6"


def _sign(c: Canvas, x: float, y: float, male: bool, r: float = 15, colour: str = INK) -> None:
    """Male or female sign."""
    c.outline(ellipse(x, y, r, r), 5, colour)
    if male:
        c.line([(x + r * 0.7, y - r * 0.7), (x + r * 1.75, y - r * 1.75)], 5, colour)
        c.line([(x + r * 0.95, y - r * 1.8), (x + r * 1.8, y - r * 1.8), (x + r * 1.8, y - r * 0.95)], 5, colour)
    else:
        c.line([(x, y + r), (x, y + r * 2.3)], 5, colour)
        c.line([(x - r * 0.65, y + r * 1.65), (x + r * 0.65, y + r * 1.65)], 5, colour)


def _fly(c: Canvas, x: float, y: float, colour: str, size: float = 1.0) -> None:
    """A small fly seen from above, head up."""
    edge = mix(colour, "#1c2430", 0.7)
    for s in (-1, 1):
        for a, b in ((-8, -20), (2, 2), (12, 24)):
            c.line([(x + s * 6 * size, y + a * size), (x + s * 21 * size, y + b * size)], 2.4, INK)
        c.solid(place(ellipse(0, 17, 7.5, 19), x + s * 7 * size, y - 4 * size, -s * 24, size), "#dce9f4", depth=3, width=1.6, edge="#6a7f94")
    c.solid(ellipse(x, y + 12 * size, 8.5 * size, 15 * size), colour, depth=5, width=1.8, edge=edge)
    c.solid(ellipse(x, y - 6 * size, 9 * size, 9 * size), colour, depth=4, width=1.8, edge=edge)
    c.solid(ellipse(x, y - 19 * size, 7.5 * size, 6 * size), "#c0392b", depth=3, width=1.6, edge="#5a140e")


# ---- Q11: second-generation flies --------------------------------------------
def make_fly_tallies(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8f8f3")
    for part, (px, py) in zip(spec.parts, corners):
        counts = TALLIES[part]
        for row, male in enumerate((True, False)):
            y = py + 112 + 172 * row
            _sign(c, px + 112, y + 2, male, 18)
            tones = [BLACK] * counts[2 * row] + [YELLOW] * counts[2 * row + 1]
            for k, tone in enumerate(tones):
                _fly(c, px + 184 + 50 * k, y + 4, tone, 0.98)
        c.line([(px + 84, py + 198), (px + 548, py + 198)], 2.4, "#ccd3da")
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q12: test crosses -------------------------------------------------------
def make_testcross_bars(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f8fafc")
    names = ("AB", "Ab", "aB", "ab")
    for part, (px, py) in zip(spec.parts, corners):
        base = py + 326
        for k in range(1, 6):
            c.line([(px + 122, base - 46 * k), (px + 548, base - 46 * k)], 1.8, "#dde3ea")
        for k in (0, 50, 100):
            c.text(px + 92, base - 2.3 * k, str(k), 21)
        for k, (name, count) in enumerate(zip(names, TESTCROSS[part])):
            x = px + 180 + 104 * k
            if count:
                c.solid([(x - 34, base), (x - 34, base - 23 * count), (x + 34, base - 23 * count), (x + 34, base)], ("#3f6fc0", "#e0803a", "#e0803a", "#3f6fc0")[k], depth=11, width=2.4)
            c.text(x, base + 32, name, 27)
        c.line([(px + 122, base), (px + 552, base)], 4, INK)
        c.line([(px + 122, base), (px + 122, py + 76)], 4, INK)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q13: couples of flies and their X chromosomes ----------------------------
def _x_rod(c: Canvas, x: float, y: float, carries: bool, hook: bool = False) -> None:
    pts = [(x, y - 62), (x, y + 62)] if not hook else smooth([(x, y - 40), (x, y + 28), (x + 10, y + 50), (x + 30, y + 46)])
    tone = "#8fa3ba" if not hook else "#b8c2cc"
    c.line(pts, 28, mix(tone, "#1c2430", 0.55))
    c.tube(pts, 22, tone, depth=8)
    if not hook:
        c.solid(rounded(x - 12, y - 44, x + 12, y - 16, 4), RED if carries else "#ffffff", depth=5, width=2.2, edge="#5a0f1c" if carries else "#5a6a7a")


def make_short_leg_couples(spec) -> Path:
    c = Canvas(1200, 885)
    corners = _panels(c, "#fbf8f2")
    for part, (px, py) in zip(spec.parts, corners):
        mother, father = COUPLES[part]
        for k, tone in ((0, "#fbe3ea"), (1, "#dfeaf6")):
            x = px + 192 + 238 * k
            c.solid(ellipse(x, py + 178, 98, 122), tone, depth=18, shadow=4, width=3, edge="#8a6a7a" if k == 0 else "#5a7a9a")
        _x_rod(c, px + 164, py + 178, mother[0])
        _x_rod(c, px + 220, py + 178, mother[1])
        _x_rod(c, px + 402, py + 178, father)
        _x_rod(c, px + 452, py + 178, False, hook=True)
        _sign(c, px + 192, py + 330, False, 16)
        _sign(c, px + 424, py + 344, True, 16)
        for s in (-1, 1):
            c.line([(px + 311 - 13, py + 178 - 13 * s), (px + 311 + 13, py + 178 + 13 * s)], 6, INK)
    c.solid(rounded(332, 843, 360, 871, 4), RED, depth=5, width=2.2, edge="#5a0f1c")
    c.text(486, 857, "short, dominant", 25)
    c.solid(rounded(650, 843, 678, 871, 4), "#ffffff", depth=5, width=2.2, edge="#5a6a7a")
    c.text(790, 857, "long, normal", 25)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q14: feathers of cocks and hens ------------------------------------------
def _bird(c: Canvas, x: float, y: float, male: bool, long: bool) -> None:
    """A chicken facing left; long feathers flow from neck and tail."""
    body, edge = ("#c8643a", "#5a2410") if male else ("#d9a56a", "#6a4014")
    plume = "#2f6a5a" if male else "#9a6a34"
    for dx in (-6, 12):
        c.line([(x + dx, y + 28), (x + dx, y + 52), (x + dx - 10, y + 54)], 4.5, "#c98a1a")
    if long:                                               # sickle feathers
        for k in range(4):
            pts = smooth([(x + 32, y - 4), (x + 54 + 4 * k, y - 38 + 14 * k), (x + 70, y - 12 + 16 * k), (x + 66 - 3 * k, y + 22 + 9 * k)])
            c.line(pts, 11, mix(plume, "#1c2430", 0.55))
            c.line(pts, 7, plume)
    else:
        c.solid(smooth([(x + 26, y - 6), (x + 50, y - 36), (x + 62, y - 26), (x + 60, y - 6), (x + 36, y + 14)], True), plume, depth=8, width=2.2, edge=mix(plume, "#1c2430", 0.6))
    c.solid(smooth([(x - 40, y - 42), (x - 24, y - 46), (x - 10, y - 14), (x + 22, y - 10), (x + 42, y - 4), (x + 32, y + 24), (x + 2, y + 34), (x - 28, y + 20), (x - 38, y - 8)], True), body, depth=18, shadow=3, width=2.6, edge=edge)
    c.solid(smooth([(x - 2, y - 2), (x + 26, y + 2), (x + 20, y + 16), (x + 2, y + 16)], True), mix(body, "#ffffff", 0.22), depth=6, width=1.8, edge=edge)
    if long:                                               # pointed neck feathers
        for k in range(4):
            c.line(smooth([(x - 32 + 5 * k, y - 32), (x - 32 + 8 * k, y - 10), (x - 32 + 11 * k, y + 13)]), 4.5, "#f2c86a")
    c.solid(ellipse(x - 34, y - 48, 14, 13), body, depth=7, width=2.4, edge=edge)
    c.solid([(x - 46, y - 52), (x - 64, y - 44), (x - 46, y - 40)], "#f0b43a", depth=4, width=1.8, edge="#7a5010")
    comb = 9 if male else 5
    for k in range(3):
        c.solid(ellipse(x - 42 + 9 * k, y - 62, 5.5, comb), "#d0304a", depth=3, width=1.6, edge="#5a0f1c")
    c.solid(ellipse(x - 47, y - 32, 4.5, comb * 0.8), "#d0304a", depth=2, width=1.4, edge="#5a0f1c")
    c.solid(ellipse(x - 38, y - 50, 3, 3), "#1c2430", depth=0, width=0.5)


def make_chicken_feathers(spec) -> Path:
    c = Canvas(1200, 830)
    corners = _panels(c, "#f5f9f0")
    for part, (px, py) in zip(spec.parts, corners):
        for k, name in enumerate(("HH", "Hh", "hh")):
            c.text(px + 200 + 140 * k, py + 40, name, 27)
        for row, male in enumerate((True, False)):
            y = py + 134 + 158 * row
            _sign(c, px + 92, y - 2, male, 16)
            for k, long in enumerate(FEATHERS[part][row]):
                _bird(c, px + 198 + 140 * k, y, male, long)
    _letters(c, corners)
    return c.save(spec.asset_id)
