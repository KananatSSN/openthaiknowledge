"""Shades of wheat, colour vision, gout, family trees and the sugars of blood groups.

Drawn with the illustration kit from ``otk.sets._support.heirs_diagrams``. Every picture is
original and schematic.
"""

from __future__ import annotations

import math
from pathlib import Path

from .illustration import INK, Canvas, ellipse, mix, rounded, smooth
from .process_pictures import _letters, _panels

MAN, WOMAN = "#cfe0f3", "#f7d6df"


def _person(c: Canvas, x: float, y: float, sex: str, size: float = 25, ill: bool = False) -> None:
    colour = "#39424e" if ill else "#ffffff"
    if sex == "m":
        c.solid([(x - size, y - size), (x + size, y - size), (x + size, y + size), (x - size, y + size)], colour, depth=size * 0.3, shadow=2, width=3)
    else:
        c.solid(ellipse(x, y, size * 1.08, size * 1.08), colour, depth=size * 0.3, shadow=2, width=3)


# ---- Q11: shades of wheat ---------------------------------------------------
def make_wheat_shades(spec) -> Path:
    from otk.sets._support.heirs_diagrams import WHEAT, WHEAT_CROSSES
    c = Canvas(1200, 830)
    corners = _panels(c, "#fbf8f0")
    for part, (px, py) in zip(spec.parts, corners):
        counts, total = WHEAT[part], sum(WHEAT[part])
        c.text(px + 330, py + 40, " × ".join(WHEAT_CROSSES[part]), 30, italic=True)
        x0, y0, high = px + 84, py + 296, 196
        top = max(counts)
        c.line([(x0 - 8, y0), (px + 560, y0)], 3.6, INK)
        for red, count in enumerate(counts):
            shade = mix("#fbf3df", "#8f1d14", (red / 6) ** 0.8)
            x = x0 + 34 + 68 * red
            if count:
                h = max(5, high * count / top)
                c.solid(rounded(x - 24, y0 - h, x + 24, y0, 4), shade, depth=min(9, h / 2), shadow=1, width=2.4)
                c.text(x, y0 - h - 17, f"{count}/{total}" if total > 1 else "1", 21)
            grain = [(x + a, y0 + 40 + b) for a, b in ((0, -24), (13, -8), (13, 11), (0, 24), (-13, 11), (-13, -8))]
            c.solid(smooth(grain, True), shade, depth=9, shadow=1, width=2.2)
            c.line([(x, y0 + 24), (x, y0 + 56)], 2, mix(shade, "#1c2430", 0.45))
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q12: parents and the X chromosome --------------------------------------
def make_sight_parents(spec) -> Path:
    from otk.sets._support.heirs_diagrams import SIGHT
    c = Canvas(1200, 885)
    corners = _panels(c)

    def chromosome(x, y, letter=None, size=1.0):
        colour = {"B": "#4f8fd0", "b": "#d9564a", None: "#9aa7b3"}[letter]
        arms = ((0, -70), (0, 70)) if letter else ((0, -24), (0, 34))
        for s in (-1, 1):
            pts = smooth([(x + s * 17, y + arms[0][1] * size), (x + s * 5, y - 10 * size if letter else y), (x + s * 17, y + arms[1][1] * size)])
            c.line(pts, 22, mix(colour, "#1c2430", 0.55))
            c.tube(pts, 16, colour, depth=6)
        if letter:
            c.solid(ellipse(x + 44, y - 46, 18, 18), "#ffffff", depth=0, width=2.2, edge=colour)
            c.text(x + 44, y - 46, letter, 25, colour)
    for part, (px, py) in zip(spec.parts, corners):
        mother, father = SIGHT[part]
        for x0, x1, tone in ((px + 62, px + 306, WOMAN), (px + 322, px + 562, MAN)):
            c.solid(rounded(x0, py + 60, x1, py + 372, 22), tone, depth=0, width=2, edge="#b9c4cf")
        _person(c, px + 184, py + 112, "f", 27)
        _person(c, px + 442, py + 112, "m", 27)
        for k, letter in enumerate(mother):
            chromosome(px + 124 + 96 * k, py + 262, letter)
        chromosome(px + 386, py + 262, father)
        chromosome(px + 492, py + 262)
        c.text(px + 312, py + 112, "×", 40)
    for x, letter, words, gap in ((250, "B", "normal vision", 134), (620, "b", "colour blind", 126)):
        colour = {"B": "#4f8fd0", "b": "#d9564a"}[letter]
        c.solid(ellipse(x, 857, 18, 18), "#ffffff", depth=0, width=2.2, edge=colour)
        c.text(x, 857, letter, 25, colour)
        c.text(x + gap, 857, words, 27)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q13: gout --------------------------------------------------------------
def make_gout_crosses(spec) -> Path:
    from otk.sets._support.heirs_diagrams import GOUT
    c = Canvas(1200, 830)
    corners = _panels(c, "#f7f8fb")
    for part, (px, py) in zip(spec.parts, corners):
        mother, father = GOUT[part]
        for x, sex, genes in ((px + 220, "m", father), (px + 420, "f", mother)):
            c.solid(rounded(x - 56, py + 22, x + 56, py + 74, 16) if sex == "m" else ellipse(x, py + 48, 58, 30), MAN if sex == "m" else WOMAN, depth=9, shadow=2, width=2.8)
            c.text(x, py + 48, genes, 30, italic=True)
        c.text(px + 320, py + 48, "×", 36)
        for col, (sex, tone) in enumerate((("m", MAN), ("f", WOMAN))):
            left, top = px + 100 + 252 * col, py + 168
            _person(c, left + 78, top - 42, sex, 19)
            for i, a in enumerate(father):
                c.text(left - 22, top + 46 + 90 * i, a, 28, "#4a5a69", italic=True)
                for j, b in enumerate(mother):
                    if i == 0:
                        c.text(left + 34 + 106 * j, top - 18, b, 26, "#4a5a69", italic=True)
                    x, y = left + 90 * j, top + 90 * i
                    c.solid([(x, y), (x + 88, y), (x + 88, y + 88), (x, y + 88)], tone, depth=6, width=2.4)
                    c.text(x + 44, y + 44, "".join(sorted(a + b)), 31, italic=True)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q14: family trees ------------------------------------------------------
def make_family_trees_four(spec) -> Path:
    from otk.sets._support.heirs_diagrams import FAMILIES
    c = Canvas(1200, 885)
    corners = _panels(c)
    for part, (px, py) in zip(spec.parts, corners):
        people, couples = FAMILIES[part]

        def at(k, px=px, py=py, people=people):
            return px + people[k][2], py + 74 + 122 * people[k][3]
        for father, mother, kids in couples:
            (ax, ay), (bx, _) = at(father), at(mother)
            c.line([(ax, ay), (bx, ay)], 4, INK)
            mid, bar = (ax + bx) / 2, ay + 58
            c.line([(mid, ay), (mid, bar)], 4, INK)
            xs = [at(k)[0] for k in kids] + [mid]
            c.line([(min(xs), bar), (max(xs), bar)], 4, INK)
            for k in kids:
                c.line([(at(k)[0], bar), at(k)], 4, INK)
        for k, (sex, ill, *_rest) in people.items():
            _person(c, *at(k), sex, 21, bool(ill))
    for x, sex, ill, words, gap in ((250, "m", False, "man", 60), (420, "f", False, "woman", 78), (650, "m", True, "has the trait", 150)):
        _person(c, x, 857, sex, 15, ill)
        if ill:
            _person(c, x + 42, 857, "f", 15, ill)
        c.text(x + gap + (12 if ill else 0), 857, words, 26)
    _letters(c, corners)
    return c.save(spec.asset_id)


# ---- Q19: sugars on red cells -----------------------------------------------
def make_antigen_sugars(spec) -> Path:
    from otk.sets._support.heirs_diagrams import ANTIGENS
    c = Canvas(1200, 885)
    corners = _panels(c, "#fdf5f3")
    yellow, blue, red, green = "#f5c93a", "#4f8fd0", "#8a5fc0", "#5fae6a"

    def bead(x, y, kind, r=13):
        if kind == "square":
            c.solid([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], yellow, depth=5, shadow=1, width=2.2)
        elif kind == "circle":
            c.solid(ellipse(x, y, r * 1.1, r * 1.1), red, depth=6, shadow=1, width=2.2)
        elif kind == "triangle":
            c.solid([(x, y - r * 1.2), (x + r * 1.15, y + r * 0.8), (x - r * 1.15, y + r * 0.8)], green, depth=4, shadow=1, width=2.2)
        else:
            c.solid(ellipse(x, y, r * 0.8, r * 0.8), blue, depth=4, width=2)
    for part, (px, py) in zip(spec.parts, corners):
        cx, cy = px + 312, py + 200
        gta, gtb = ANTIGENS[part]
        ends = [e for e, on in (("square", gta), ("circle", gtb)) if on] or [None]
        for k in range(12):
            a = 2 * math.pi * k / 12 + 0.26
            ux, uy = math.cos(a), math.sin(a)

            def at(q, side=0, ux=ux, uy=uy):
                return cx + ux * (106 + q) * 1.16 - uy * side, cy + uy * (78 + q) + ux * side
            c.line([at(-14), at(60)], 5, INK)
            c.line([at(36), at(48, 26)], 4, INK)
            for q in (12, 36):
                bead(*at(q), "small")
            bead(*at(48, 27), "triangle", 10)
            end = ends[k % len(ends)]
            if end:
                bead(*at(64), end)
        c.solid(ellipse(cx, cy, 118, 80), "#d9483f", depth=32, shadow=4, width=3.4, edge="#7a1f1c")
        c.solid(ellipse(cx, cy, 56, 33), "#c23a32", depth=0, width=1.6, edge="#a52f28")
    bead(150, 857, "square")
    c.text(270, 857, "added by GTA", 26)
    bead(480, 857, "circle")
    c.text(600, 857, "added by GTB", 26)
    bead(810, 857, "small")
    bead(842, 857, "triangle", 11)
    c.text(956, 857, "shared chain", 26)
    _letters(c, corners)
    return c.save(spec.asset_id)
