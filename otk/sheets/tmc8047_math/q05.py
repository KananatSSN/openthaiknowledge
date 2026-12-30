"""ข้อ 5 — A : common part = 5 : 2 and B = 12.5 parts, so the ratio is 2 : 12.5 = 4 : 25 and the sum 29.

``check`` uses areas in whole numbers; times is the factor 2.5."""
from fractions import Fraction
from math import gcd

PARAMS = {'times': Fraction(5, 2)}
ANSWER = 29
VARIANTS = [{'times': Fraction(3, 2)}]


def solve(times=Fraction(5, 2)):
    r = Fraction(2, 5) / times
    return r.numerator + r.denominator


def check(times=Fraction(5, 2)):
    a = 1000
    common, b = a * 2 // 5, a * times.numerator // times.denominator
    return (common + b) // gcd(common, b)

