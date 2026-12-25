"""ข้อ 8 — (x + 2)²/21 + (y − 1)²/25 = 1 has the foci (−2, 1 ± 2). (y − 1)²/4 − (x + 2)²/b² = 1 through (−3, 1 + √8) gives b² = 1:
y² − 4x² − 2y − 16x − 19 = 0, choice 3.

The 8 is ``h2``. The answer is (a², b²) of the hyperbola. ``check`` uses the distances to its own foci."""
import math
from fractions import Fraction

PARAMS = {'h2': 8}
ANSWER = (4, 1)
VARIANTS = [{'h2': 5}, {'h2': 12}, {'h2': 20}]


def solve(h2):
    return 4, 1 / (Fraction(h2, 4) - 1)


def check(h2):
    a = math.sqrt(25 - 21)                                # the vertices are the foci of the ellipse
    P = (-1.0, math.sqrt(h2))                             # from the centre (−2, 1)
    lo, hi = a, 1000.0
    for _ in range(200):
        c = (lo + hi) / 2
        gap = math.dist(P, (0, -c)) - math.dist(P, (0, c))
        lo, hi = (c, hi) if gap < 2 * a else (lo, c)
    return a * a, round(lo * lo - a * a, 7)
