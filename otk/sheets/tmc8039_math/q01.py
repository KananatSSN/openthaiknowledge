"""ข้อ 1 — y = −x, and an odd power keeps the sign: the quotient is −1.

``check`` multiplies step by step; n is the exponent."""
from fractions import Fraction

PARAMS = {'n': 2555}
ANSWER = -1
VARIANTS = [{'n': 2554}]


def solve(n=2555):
    return -1 if n % 2 else 1


def check(n=2555):
    value = Fraction(1)
    for _ in range(n):
        value *= Fraction(3, -3)
    return value

