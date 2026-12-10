"""ข้อ 1.1 — 6(x − 1/3) − 3(x − 4) ≥ (2/3)(x + 5) reduces to (7/3)x ≥ −20/3, x ≥ −20/7, so the least negative integer is −2.

The answer is the least negative integer for 6(x − 1/3) − 3(x − k) ≥ (2/3)(x + c). ``check`` tests integers."""

from fractions import Fraction

PARAMS = {'k': 4, 'c': 5}
ANSWER = -2
VARIANTS = [{'k': 6}, {'c': -4}, {'k': 5, 'c': 2}]


def solve(k=4, c=5):
    import math
    # (3 - 2/3) x >= (2/3) c + 2 - 3k
    bound = (Fraction(2, 3) * c + 2 - 3 * k) / (3 - Fraction(2, 3))
    v = Fraction(max(math.ceil(bound), -10 ** 9))
    assert v < 0
    return int(v) if v.denominator == 1 else float(v)


def check(k=4, c=5):
    for x in range(-10000, 0):
        if 6 * (Fraction(x) - Fraction(1, 3)) - 3 * (x - k) >= Fraction(2, 3) * (x + c):
            return x
    return None
