"""ข้อ 9 — (y + 2)²/5 − x²/4 = 1 has foci (0, 1) and (0, −5). The parabola (y + 2)² = 4p(x + 3) through them has 9 = 12p, p = ¾, and
the directrix x = −15/4: 4x + 15 = 0.

The vertex is (h, −2) and the constant 4 is ``F``. The answer is the x of the directrix. ``check`` finds the foci and p by
bisection on distances."""
import math
from fractions import Fraction

PARAMS = {'h': -3, 'F': 4}
ANSWER = Fraction(-15, 4)
TOL = 1e-6
VARIANTS = [{'h': -1}, {'F': 24}, {'h': 2}]


def solve(h, F):
    c2 = Fraction(9 * (16 + F), 20)
    return h + c2 / (4 * h)


def check(h, F):
    up = lambda x: math.sqrt((5 * x * x + 16 + F) / 4)   # y + 2 on the upper branch
    point = (3.0, up(3.0))
    lo, hi = up(0), 1000.0
    for _ in range(100):
        c = (lo + hi) / 2
        short = math.dist(point, (0, -c)) - math.dist(point, (0, c)) < 2 * up(0)
        lo, hi = (c, hi) if short else (lo, c)
    side = 1 if h < 0 else -1                            # the parabola opens towards the y-axis
    a, b = 1e-9, 1000.0
    for _ in range(100):
        p = (a + b) / 2
        closer = math.dist((0, lo), (h + side * p, 0)) > abs(h) + p
        a, b = (p, b) if closer else (a, p)
    return h - side * a
