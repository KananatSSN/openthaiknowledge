"""ข้อ 1.10 — 2/7 = 4/14 and 3/4 = 10.5/14, so n = 5, …, 10: six numbers.

The answer is the count. ``check`` compares fractions."""

from fractions import Fraction

PARAMS = {'lo': (2, 7), 'hi': (3, 4), 'den': 14}
ANSWER = 6
VARIANTS = [{'den': 28}, {'hi': (5, 6)}, {'lo': (1, 7), 'den': 21}]


def solve(lo=(2, 7), hi=(3, 4), den=14):
    import math
    a = Fraction(*lo) * den
    b = Fraction(*hi) * den
    first = math.floor(a) + 1
    last = math.ceil(b) - 1
    return max(0, last - first + 1)


def check(lo=(2, 7), hi=(3, 4), den=14):
    return sum(1 for n in range(1, 10 * den) if Fraction(*lo) < Fraction(n, den) < Fraction(*hi))
