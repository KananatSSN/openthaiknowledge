"""ข้อ 25 — x > −1.27, so x = −1, …, 66: 68 of the 92 numbers, 17/23, and 17 + 23 = 40.

``check`` counts; b is the 2566."""
from fractions import Fraction
from math import gcd

PARAMS = {'b': 2566}
ANSWER = 40
VARIANTS = [{'b': -2023}]


def solve(b=2566):
    good, total = 66 + (b - 1) // 2023 + 1, 92
    return (good + total) // gcd(good, total)


def check(b=2566):
    v = Fraction(sum(2023 * x + b > 0 for x in range(-25, 67)), len(range(-25, 67)))
    return v.numerator + v.denominator
