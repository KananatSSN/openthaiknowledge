"""ข้อ 10 — 4A/3 is whole for 3, 6 and 9, and 156 is divisible by 6.

``check`` tries the digits; m is the divisor 6."""
from fractions import Fraction

PARAMS = {'m': 6}
ANSWER = 12
VARIANTS = [{'m': 9}]


def solve(m=6):
    return sum(a for a in (3, 6, 9) if (150 + a) % m)


def check(m=6):
    total = 0
    for a in range(1, 10):
        v = Fraction(16, 3) / Fraction(4, a)
        if v.denominator == 1 and int('15' + str(a)) % m:
            total += a
    return total

