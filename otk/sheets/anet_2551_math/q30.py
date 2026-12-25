"""ข้อ 30 — (2x − 1)² < 2x² + 1 gives 0 < x < 2, and 2x − 1 > 0 leaves (½, 2): 2.5.

``c`` is the ½ of x² + ½. ``check`` finds the right end by bisection."""
import math
from fractions import Fraction

PARAMS = {'c': Fraction(1, 2)}
ANSWER = Fraction(5, 2)
VARIANTS = [{'c': 0}, {'c': Fraction(7, 2)}, {'c': Fraction(17, 2)}]


def solve(c):
    return Fraction(1, 2) + 1 + math.sqrt(Fraction(1, 2) + c)


def check(c):
    holds = lambda x: math.log2(2 * x - 1) - math.log(x * x + float(c), 4) < 0.5
    assert all(holds(0.5 + 10.0 ** -k) for k in range(2, 9))
    lo, hi = 0.51, 100.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if holds(x) else (lo, x)
    return 0.5 + lo
