"""ข้อ 13 — 5/7 < n/21 < 34/35 means 15 < n < 20.4: n = 16, …, 20, five values.

The answer is the count. ``check`` compares fractions."""

from fractions import Fraction

PARAMS = {'lo': (5, 7), 'hi': (34, 35), 'd': 21}
ANSWER = 5
VARIANTS = [{'d': 35}, {'hi': (1, 1)}, {'lo': (1, 3), 'd': 12}]


def solve(lo=(5, 7), hi=(34, 35), d=21):
    import math
    a = Fraction(*lo) * d
    b = Fraction(*hi) * d
    first = math.floor(a) + 1
    last = math.ceil(b) - 1
    return max(0, last - first + 1)


def check(lo=(5, 7), hi=(34, 35), d=21):
    return sum(1 for n in range(1, 10 * d) if Fraction(*lo) < Fraction(n, d) < Fraction(*hi))
