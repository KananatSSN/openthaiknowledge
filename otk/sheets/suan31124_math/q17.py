"""ข้อ 17 — k − 1/k = (k − 1)(k + 1)/k, so the product for k = 2 to 9 is 201,600.

The answer is the product. ``check`` multiplies the printed factors exactly."""

from fractions import Fraction

PARAMS = {'lo': 2, 'hi': 9}
ANSWER = 201600
VARIANTS = [{'hi': 7}, {'lo': 3}, {'hi': 11}]


def solve(lo=2, hi=9):
    import math
    num = math.prod(k - 1 for k in range(lo, hi + 1)) * math.prod(k + 1 for k in range(lo, hi + 1))
    v = Fraction(num, math.prod(range(lo, hi + 1)))
    return int(v) if v.denominator == 1 else float(v)


def check(lo=2, hi=9):
    v = Fraction(1)
    for k in range(lo, hi + 1):
        v *= k - Fraction(1, k)
    return int(v) if v.denominator == 1 else float(v)
