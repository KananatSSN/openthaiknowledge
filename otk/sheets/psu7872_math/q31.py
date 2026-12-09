"""ข้อ 31 — a quarter of the cylinder has a quarter of the curved side (253), two r × h cut faces (322) and two quarter discs (77): 652
cm² with π = 22/7.

The answer is the surface area. ``check`` adds the faces of the whole cylinder's quarter by another grouping."""

from fractions import Fraction

PARAMS = {'r': 7, 'h': 23}
ANSWER = 652
VARIANTS = [{'h': 10}, {'r': 14}, {'r': 21, 'h': 5}]


def solve(r=7, h=23):
    pi = Fraction(22, 7)
    v = (pi * r / 2 + 2 * r) * h + pi * r * r / 2
    return int(v) if v.denominator == 1 else float(v)


def check(r=7, h=23):
    pi = Fraction(22, 7)
    whole_side, whole_end = 2 * pi * r * h, pi * r * r
    v = whole_side / 4 + 2 * whole_end / 4 + 2 * (r * h)
    return int(v) if v.denominator == 1 else float(v)
