"""ข้อ 4 — the duck in a 14 × 14 square: beak a right triangle with legs 2 (area 2), body a 4 × 5 rectangle (20), head a semicircle of
radius 2 (2π), lower body a semicircle of radius 5 (25π/2); eye a circle of radius 1/2 (π/4), wing a quarter circle of radius 2 (π).
The outline has area 22 + (58/4)π.

The picture shades nothing, so every reading is recorded: ab for (whole outline, without the eye, without the wing, without both) =
(1276, 1254, 1188, 1166). ``solve`` adds the exact areas; ``check`` integrates each piece by Simpson's rule and separates a from the π part.
"""

import math

from otk.sheets.ssru72762_math.q09 import _simpson

PARAMS = {"beak": 2, "body": (4, 5), "head": 2, "lower": 5, "eye": 0.5, "wing": 2}
ANSWER = (1276, 1254, 1188, 1166)
VARIANTS = [{"beak": 4}, {"body": (6, 3), "lower": 3}, {"eye": 1.0, "wing": 3}]
NOTE = ("Nothing is shaded in the recollected picture, so which parts count is not stated; the transcriber lists the four readings "
        "recorded here. The other dimensions are read from the picture.")


def _ab(a, b):
    return round(a * b)


def solve(beak=2, body=(4, 5), head=2, lower=5, eye=0.5, wing=2):
    a = beak * beak / 2 + body[0] * body[1]
    b = 4 * (head * head / 2 + lower * lower / 2)
    e, w = 4 * eye * eye, wing * wing
    return (_ab(a, b), _ab(a, b - e), _ab(a, b - w), _ab(a, b - e - w))


def check(beak=2, body=(4, 5), head=2, lower=5, eye=0.5, wing=2):
    def disc(r, frac):
        return frac * 2 * _simpson(lambda x: math.sqrt(max(r * r - x * x, 0.0)), -r, r, 4000)

    a = _simpson(lambda x: beak - x, 0.0, beak, 10) + _simpson(lambda x: body[1], 0.0, body[0], 10)
    q = math.pi / 4
    b = (disc(head, 0.5) + disc(lower, 0.5)) / q
    e, w = disc(eye, 1.0) / q, disc(wing, 0.25) / q
    return (_ab(a, b), _ab(a, b - e), _ab(a, b - w), _ab(a, b - e - w))
