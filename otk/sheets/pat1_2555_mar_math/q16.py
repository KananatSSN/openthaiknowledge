"""ข้อ 16 — f′(x) = x² + x − 4, f′(1) = −2, so the normal has the slope ½: y = ½x + 5/2.

f′(2) is ``slope`` and the point (1, ``y1``). The answer is (slope, intercept). ``check`` adds up f″ from 1 to 2."""
from fractions import Fraction

PARAMS = {'slope': 2, 'y1': 3}
ANSWER = (Fraction(1, 2), Fraction(5, 2))
VARIANTS = [{'slope': 5}, {'y1': 0}, {'slope': 1, 'y1': -2}]


def solve(slope, y1):
    m = slope - 6 + 2                                     # f′(x) = x² + x + (slope − 6)
    return Fraction(-1, m), y1 + Fraction(1, m)


def check(slope, y1):
    n = 1000
    rise = sum(Fraction(2 * (2 * n + 2 * k + 1), 2 * n) + 1 for k in range(n)) / n      # midpoints from 1 to 2
    at_one = slope - rise
    normal = -1 / at_one
    return normal, y1 - normal
