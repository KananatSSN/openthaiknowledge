"""ข้อ 19 — f = (x + 1)² − 3, below the axis on [−1, 0]: the area is 3 − ⅓ = 8/3.

−3 is ``m``, at most −1 or at least 0 so that f keeps its sign. ``check`` adds thin strips."""
from fractions import Fraction

PARAMS = {'m': -3}
ANSWER = Fraction(8, 3)
TOL = 1e-6
VARIANTS = [{'m': -1}, {'m': -5}, {'m': 2}]


def solve(m):
    return abs(Fraction(1, 3) + m)


def check(m):
    c = m + 1                                             # x² + 2x + c is least at x = −1
    n = 2000
    return sum(abs(x * x + 2 * x + c) for x in (-1 + (k + 0.5) / n for k in range(n))) / n
