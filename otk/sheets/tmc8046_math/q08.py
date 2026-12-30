"""ข้อ 8 — 21, 33, 7, 260 and 20/13: only 7 is prime.

``check`` counts the divisors; b is the 13."""
from fractions import Fraction

PARAMS = {'b': 13}
ANSWER = (3,)
VARIANTS = [{'b': 11}]


def solve(b=13):
    values = (21, 20 + b, 20 - b, 20 * b, Fraction(20, b))
    return tuple(k for k, v in enumerate(values, 1) if v == int(v) and v > 1 and all(v % d for d in range(2, int(v))))


def check(b=13):
    values = {1: 20 + 1 ** 3, 2: 20 + b, 3: 20 - b, 4: 20 * b}      # 20 ÷ b is a whole number only for a divisor b of 20
    return tuple(k for k, v in values.items() if sum(v % d == 0 for d in range(1, v + 1)) == 2)

