"""ข้อ 3 — 7 · 5 + 2 and 4 · 5 + 3.

``check`` tries both values; a and b are the numbers of pupils."""
from fractions import Fraction

PARAMS = {'a': 37, 'b': 23}
ANSWER = 5
VARIANTS = [{'a': 46, 'b': 30}]


def solve(a=37, b=23):
    return Fraction(3 * a - 2 * b, 3 * 7 - 2 * 4)


def check(a=37, b=23):
    good = [x for x in range(1, 50) for y in range(1, x) if 7 * x + 2 * y == a and 4 * x + 3 * y == b]
    return good[0] if len(good) == 1 else None

