"""ข้อ 34 — cos 10° = sin 80°, and 1/sin² of 20°, 40°, 60°, 80° add to (9² − 1)/6 = 40/3; without 60° that is 12.

In general the angles are 180°k/n for k below n/2, without 60°, with ``n`` = 9. ``check`` adds the values."""
import math
from fractions import Fraction

PARAMS = {'n': 9}
ANSWER = 12
VARIANTS = [{'n': 15}, {'n': 21}, {'n': 27}]


def solve(n):
    return Fraction(n * n - 1, 6) - Fraction(4, 3)


def check(n):
    if n == 9:
        r = math.radians
        return 1 / math.cos(r(10)) ** 2 + 1 / math.sin(r(20)) ** 2 + 1 / math.sin(r(40)) ** 2
    return sum(1 / math.sin(math.pi * k / n) ** 2 for k in range(1, (n + 1) // 2) if 3 * k != n)
