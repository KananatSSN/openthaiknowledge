"""ข้อ 6 — D = [−√2, √2] and R = [−1, 1], so D − R = [−√2, −1) ∪ (1, √2]. (1.4, 1.5) goes past √2 ≈ 1.414.

``c`` is the 2 on the right. The answer lists the intervals not inside D − R. ``check`` looks for partners of sample points."""
import math
from fractions import Fraction

PARAMS = {'c': 2}
ANSWER = (4,)
VARIANTS = [{'c': 3}, {'c': 1}, {'c': Fraction(9, 5)}]
INTERVALS = tuple((Fraction(a, 10), Fraction(b, 10)) for a, b in ((-14, -13), (-13, -12), (12, 14), (14, 15)))


def solve(c):
    out = []
    for i, ends in enumerate(INTERVALS, 1):
        inner, outer = sorted(map(abs, ends))
        if not (2 * inner ** 2 >= c and outer ** 2 <= c):
            out.append(i)
    return tuple(out)


def check(c):
    def inside(v):
        as_x = c - v * v >= 0 and math.sqrt((c - v * v) / 2) <= 2
        as_y = c - 2 * v * v >= 0 and math.sqrt(c - 2 * v * v) <= 2
        return as_x and not as_y
    return tuple(i for i, (a, b) in enumerate(INTERVALS, 1) if not all(inside(a + (b - a) * Fraction(k, 100)) for k in range(1, 100)))
