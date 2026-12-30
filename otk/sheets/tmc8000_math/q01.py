"""ข้อ 1 — 3√3 · 7√3 = 63, a multiple of 7 (not of 5 or 11).

``check`` computes with 50 digits; last is the 48."""
from fractions import Fraction
from math import isqrt

PARAMS = {'last': 48}
ANSWER = 'B'
VARIANTS = [{'last': 12}]


def solve(last=48):
    v = 3 * (3 + isqrt(last // 3)) * 3
    return ', '.join(k for k, d in zip('ABC', (5, 7, 11)) if v % d == 0) or 'E'


def check(last=48):
    s = 10 ** 50
    r = [Fraction(isqrt(n * s * s), s) for n in (3, 12, 27, last)]
    value = (r[0] + r[1]) * (r[2] + r[3])
    n = round(value)
    if abs(value - n) > Fraction(1, 10 ** 40):
        return 'D'
    return ', '.join(k for k, d in zip('ABC', (5, 7, 11)) if n % d == 0) or 'E'
