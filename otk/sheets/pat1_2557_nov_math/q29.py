"""ข้อ 29 — with s = sin² x, s²/5 + (1 − s)²/7 = 1/12 is (12s − 5)² = 0, s = 5/12. sin² 2x = 35/36 and cos² 2x = 1/36, so the
value is 7/36 + 1/252 = 25/126.

5 and 7 are p and q, and the right side is 1/(p + q), the least value of the left. ``check`` finds that lowest point by
search."""
import math
from fractions import Fraction

PARAMS = {'p': 5, 'q': 7}
ANSWER = Fraction(25, 126)
TOL = 1e-6
VARIANTS = [{'p': 1, 'q': 3}, {'p': 2, 'q': 3}, {'p': 6, 'q': 2}]


def solve(p, q):
    s = Fraction(p, p + q)
    double = 4 * s * (1 - s)
    return double / p + (1 - double) / q


def check(p, q):
    left = lambda x: math.sin(x) ** 4 / p + math.cos(x) ** 4 / q
    lo, hi = 0.0, math.pi / 2
    for _ in range(100):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if left(a) < left(b) else (a, hi)
    x = (lo + hi) / 2
    assert abs(left(x) - 1 / (p + q)) < 1e-12
    return math.sin(2 * x) ** 2 / p + math.cos(2 * x) ** 2 / q
