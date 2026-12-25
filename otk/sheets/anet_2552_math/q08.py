"""ข้อ 8 — F = (±√3, 0) and R = (0, 3), so the ellipse is x²/12 + y²/9 = 1, which holds (−√(32/3), 1).

``L2`` is the square of the latus rectum. The answer lists the points on the ellipse. ``check`` finds the triangle by bisection and adds the
distances to the foci."""
import math
from fractions import Fraction

PARAMS = {'L2': 1}
ANSWER = (1,)
VARIANTS = [{'L2': Fraction(137, 108)}, {'L2': Fraction(1, 4)}, {'L2': Fraction(29, 108)}]
SQUARES = ((Fraction(32, 3), 1), (1, Fraction(32, 3)), (Fraction(5, 3), 1), (1, Fraction(5, 3)))


def solve(L2):
    return tuple(i for i, (x, y) in enumerate(SQUARES, 1) if Fraction(x) / 12 + Fraction(y) / 9 == L2)


def check(L2):
    L = math.sqrt(L2)
    lo, hi = 1e-6, 50.0
    for _ in range(200):
        c = (lo + hi) / 2                                 # x² = L(h − y) through (c, 0), h = √3·c
        lo, hi = (c, hi) if c * c < L * math.sqrt(3) * c else (lo, c)
    both = lambda x, y: math.hypot(x - lo, y) + math.hypot(x + lo, y)
    return tuple(i for i, (x, y) in enumerate(SQUARES, 1) if abs(both(math.sqrt(x), math.sqrt(y)) - both(0, math.sqrt(3) * lo)) < 1e-6)
