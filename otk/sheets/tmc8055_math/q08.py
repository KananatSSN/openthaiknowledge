"""ข้อ 8 — The fraction is (13 − 10x)/(21 − 16x); written as (10x − 13)/(16x − 21) the sum is −8, and with the signs of the options it is 8.

``check`` fits the fraction to values of x; depth is the number of 3s."""
from fractions import Fraction

PARAMS = {'depth': 3}
ANSWER = 8
VARIANTS = [{'depth': 2}]


def solve(depth=3):
    num, den = (0, 1), (-2, 3)                              # 1/(3 − 2x) as (0x + 1)/(−2x + 3)
    num = (0, 1)
    for _ in range(depth - 1):
        num, den = den, (3 * den[0] - num[0], 3 * den[1] - num[1])
    top = (den[0] - num[0], den[1] - num[1])
    return sum(top) + sum(den)


def check(depth=3):
    def value(x):
        v = 3 - 2 * Fraction(x)
        for _ in range(depth - 1):
            v = 3 - 1 / v
        return 1 - 1 / v
    r = range(-25, 26)
    for d in range(1, 26):
        for b in r:
            if value(0) * d != b:
                continue
            for c in r:
                a = value(5) * (5 * c + d) - b
                if a.denominator == 1 and a % 5 == 0:
                    a = a // 5
                    if all(5 * 0 + (a * x + b) == value(x) * (c * x + d) for x in (7, 9, 11, 13)):
                        return a + b + c + d

