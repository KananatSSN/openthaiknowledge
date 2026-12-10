"""ข้อ 5 — 2/5 = 40/100 is ร้อยละ 40 (option 4).

The answer is a/b as a percentage. ``check`` searches for the whole percent k with k·b = 100·a."""

from fractions import Fraction

PARAMS = {'a': 2, 'b': 5}
ANSWER = 40
VARIANTS = [{'a': 3}, {'b': 4}, {'a': 7, 'b': 20}]


def solve(a=2, b=5):
    v = Fraction(100 * a, b)
    return int(v) if v.denominator == 1 else float(v)


def check(a=2, b=5):
    for k in range(0, 1001):
        if k * b == 100 * a:
            return k
    return None
