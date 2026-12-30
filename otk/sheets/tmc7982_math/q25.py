"""ข้อ 25 — Each block of equal terms leaves k for odd k and 1/k for even k: (1 · 3 · 5 · 7 · 9)/(2 · 4 · 6 · 8 · 10) = 63/256.

``check`` multiplies the fractions; last is the last index."""
from fractions import Fraction
from math import isqrt

PARAMS = {'last': 104}
ANSWER = 319
VARIANTS = [{'last': 80}]


def solve(last=104):
    p = Fraction(1)
    for k in range(1, isqrt(last) + 1):
        block = range(k * k, min((k + 1) ** 2 - 1, last) + 1)
        p *= Fraction(k) ** (sum(n % 2 for n in block) - sum(n % 2 == 0 for n in block))
    return p.numerator + p.denominator


def check(last=104):
    top = bottom = 1
    for n in range(1, last + 1):
        if n % 2:
            top *= isqrt(n)
        else:
            bottom *= isqrt(n)
    p = Fraction(top, bottom)
    return p.numerator + p.denominator
