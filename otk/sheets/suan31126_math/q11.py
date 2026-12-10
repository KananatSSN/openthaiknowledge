"""ข้อ 11 — 2/3 = 20/30 and 4/5 = 24/30, so n = 21, 22, 23: three numbers.

The answer is the count. ``check`` compares fractions."""

from fractions import Fraction

PARAMS = {'lo': (2, 3), 'hi': (4, 5), 'd': 30}
ANSWER = 3
VARIANTS = [{'d': 60}, {'hi': (5, 6)}, {'lo': (1, 2)}]


def solve(lo=(2, 3), hi=(4, 5), d=30):
    import math
    a, b = Fraction(*lo) * d, Fraction(*hi) * d
    return max(0, math.ceil(b) - 1 - math.floor(a))


def check(lo=(2, 3), hi=(4, 5), d=30):
    return sum(1 for n in range(1, 10 * d) if Fraction(*lo) < Fraction(n, d) < Fraction(*hi))
