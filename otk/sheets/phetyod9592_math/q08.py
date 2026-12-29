"""ข้อ 8 — 0 < a < 1 makes powers of a decreasing: a < aᵃ = b, then a = a¹ < aᵇ = c < aᵃ = b, so a < c < b.

``check`` computes the three numbers."""
from math import pi, tan

PARAMS = {'deg': 44}
ANSWER = 'a < c < b'
VARIANTS = [{'deg': 46}]


def solve(deg=44):
    return 'a < c < b' if deg < 45 else 'a < b < c'


def check(deg=44):
    a = tan(deg * pi / 180)
    b = a ** a
    values = {'a': a, 'b': b, 'c': a ** b}
    return ' < '.join(sorted(values, key=values.get))
