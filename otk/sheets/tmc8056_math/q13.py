"""ข้อ 13 — 2011 + √(2012 · 2010) = (√2012 + √2010)²/2, so the value is √2/(√2012 + √2010) = √1006 − √1005.

``check`` compares the options with exact decimals; n is the 2011."""
from fractions import Fraction
from math import isqrt

PARAMS = {'n': 2011}
ANSWER = '√1006 − √1005'
VARIANTS = [{'n': 2009}]


def solve(n=2011):
    return f'√{(n + 1) // 2} − √{(n - 1) // 2}'


def check(n=2011):
    s = 10 ** 60

    def root(v):
        v = Fraction(v)
        return Fraction(isqrt(v.numerator * v.denominator * s * s), v.denominator * s)
    value = 1 / root(n + root(n * n - 1))
    pairs = ((1006, 1005), (1005, 1004), (1007, 1005), (2012, 2010), (2012, 2009))
    return ', '.join(f'√{a} − √{b}' for a, b in pairs if abs(root(a) - root(b) - value) < Fraction(1, 10 ** 40))
