"""ข้อ 30 — c² = 25 − 4 = 21: the foci are (0, ±√21), which is not listed.

``check`` tests the options with points of the ellipse."""
from math import cos, hypot, sin, sqrt

PARAMS = {'b': 2}
ANSWER = '5'
VARIANTS = [{'b': 3}]
_O = (2.5, 4, sqrt(5) / 2, sqrt(2.5))


def solve(b=2):
    c = sqrt(25 - b * b)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if abs(o - c) < 1e-9) or '5'


def check(b=2):
    P = [(b * cos(t), 5 * sin(t)) for t in (0, 0.4, 1.5, 3, 5)]
    return ', '.join(str(i) for i, c in enumerate(_O, 1) if all(abs(hypot(x, y - c) + hypot(x, y + c) - 10) < 1e-9 for x, y in P)) or '5'
