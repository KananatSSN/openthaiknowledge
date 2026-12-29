"""ข้อ 10 — The profit is x(1,600 − 20x), greatest at x = 40: 40 · 800 = 32,000 baht.

``check`` tries every number of pieces."""
from fractions import Fraction

PARAMS = {'a': 1600, 'b': 20}
ANSWER = 32000
VARIANTS = [{'a': 1200}, {'b': 40}, {'a': 900, 'b': 15}]


def solve(a=1600, b=20):
    return Fraction(a * a, 4 * b)


def check(a=1600, b=20):
    return max(x * (a - b * x) for x in range(a // b + 1))
