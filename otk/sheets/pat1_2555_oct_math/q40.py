"""ข้อ 40 — L: y = 2x + 1 meets x + 2y = 6 at (4/5, 13/5). The region is the triangle under x + 2y = 6 (area 9) less the triangle (0, 1), (0, 3),
(4/5, 13/5) of area 0.8: 8.2.

The other line is x + 2y = ``c``. ``check`` adds thin columns."""
from fractions import Fraction

PARAMS = {'c': 6}
ANSWER = Fraction(41, 5)
TOL = 1e-4
VARIANTS = [{'c': 4}, {'c': 7}, {'c': 12}]


def solve(c):
    x = Fraction(c - 2, 5)
    return Fraction(c * c, 4) - Fraction(1, 2) * (Fraction(c, 2) - 1) * x


def check(c):
    n = 20000
    w = c / n
    return sum(min(2 * x + 1, (c - x) / 2) for x in ((k + 0.5) * w for k in range(n))) * w
