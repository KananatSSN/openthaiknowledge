"""ข้อ 1 — A = (−1, 3/2) and B = (−4/3, 4/3), so A ∩ B = (−1, 4/3), inside (−1, 5/3).

``c`` is the 16. The answer lists the intervals that hold A ∩ B. ``check`` tests 24ths."""
import math
from fractions import Fraction

PARAMS = {'c': 16}
ANSWER = (2,)
VARIANTS = [{'c': 4}, {'c': 9}, {'c': 1}]
F = Fraction
INTERVALS = ((F(-2, 3), F(7, 3)), (F(-1), F(5, 3)), (F(-4, 3), F(5, 4)), (F(-5, 3), F(1)))


def solve(c):
    r = F(math.isqrt(c), 3)
    lo, hi = max(F(-1), -r), min(F(3, 2), r)
    return tuple(i for i, (a, b) in enumerate(INTERVALS, 1) if a <= lo and hi <= b)


def check(c):
    X = [x for x in (F(k, 24) for k in range(-100, 101)) if (2 * x + 1) * (x - 1) < 2 and c - 9 * x * x > 0]
    return tuple(i for i, (a, b) in enumerate(INTERVALS, 1) if all(a < x < b for x in X))
