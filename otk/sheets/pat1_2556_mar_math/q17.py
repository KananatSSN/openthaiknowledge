"""ข้อ 17 — (x − 1)²/16 − (y − 2)²/9 = 1 has vertices (−3, 2) and (5, 2). The parabola y = (x − 1)²/8 passes through them; at x = 4 it gives
9/8, not 1/4: choice 4.

The parabola meets the x-axis at (1, 0) only, so that is its vertex. −199 is ``F``. The answer lists the choices not on it.
``check`` fits the parabola to the three points."""
from fractions import Fraction

PARAMS = {'F': -199}
ANSWER = (4,)
VARIANTS = [{'F': -91}, {'F': -379}, {'F': -631}]
POINTS = ((2, Fraction(1, 8)), (-1, Fraction(1, 2)), (3, Fraction(1, 2)), (4, Fraction(1, 4)))


def solve(F):
    a2 = Fraction(9 - 64 - F, 9)                         # (x − 1)² at the vertices
    return tuple(i for i, (x, y) in enumerate(POINTS, 1) if 2 * (x - 1) ** 2 / a2 != y)


def check(F):
    g = lambda x, y: 9 * x * x - 16 * y * y - 18 * x + 64 * y + F
    # on y = 2 the curve is met at 1 ± t
    c0, c1 = g(1, 2), g(2, 2) - g(1, 2)
    t2 = Fraction(-c0, c1)
    # symmetric about x = 1: y = p(x² − 2x) + q with y(1) = 0 and y = 2 when x² − 2x = t² − 1
    p = 2 / t2
    q = p
    return tuple(i for i, (x, y) in enumerate(POINTS, 1) if p * (x * x - 2 * x) + q != y)
