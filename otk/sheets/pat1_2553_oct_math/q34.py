"""ข้อ 34 — the line is 4x − 3y + 4 = 0. From the centre ((1 + b)/2, 0): (2(1 + b) + 4)/5 = (b − 1)/2, b = 17.

``m`` is the slope. ``check`` uses bisection on b."""
import math
from fractions import Fraction

PARAMS = {'m': Fraction(4, 3)}
ANSWER = 17
VARIANTS = [{'m': Fraction(3, 4)}, {'m': Fraction(5, 12)}, {'m': Fraction(8, 15)}]


def solve(m):
    s = m / math.sqrt(1 + m * m)                          # sine of the slope angle = r/(distance from (−1, 0))
    return (1 + 3 * s) / (1 - s)


def check(m):
    def gap(b):
        c, r = (1 + b) / 2, (b - 1) / 2
        return abs(m * c + m) / math.hypot(m, 1) - r
    lo, hi = 1.0, 1e4
    for _ in range(200):
        b = (lo + hi) / 2
        lo, hi = (b, hi) if gap(b) > 0 else (lo, b)
    return lo
