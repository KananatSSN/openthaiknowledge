"""ข้อ 4 — n/m = (1/9)/(19/18) = 2/19.

``check`` computes with decimals; d is the digit 5 of 1.0555…."""
from fractions import Fraction
from math import sqrt

PARAMS = {'d': 5}
ANSWER = 17
VARIANTS = [{'d': 2}]


def solve(d=5):
    x = Fraction(1, 9) / (1 + Fraction(d, 90))
    return x.denominator - x.numerator


def check(d=5):
    v = float('1.0' + str(d) * 18)
    n, m = next((n, m) for m in range(1, 200) for n in range(1, m) if abs(sqrt(n / m * v) - float('0.' + '3' * 18)) < 1e-12)
    return m - n

