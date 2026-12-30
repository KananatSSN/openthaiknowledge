"""ข้อ 3 — The sum is 1/100 − 1/200 = 1/200, and 1 + 200 = 201 = 3 · 67.

``check`` adds the fractions; last is the 200."""
from fractions import Fraction

PARAMS = {'last': 200}
ANSWER = (67,)
VARIANTS = [{'last': 300}]


def solve(last=200):
    v = Fraction(last - 100, 100 * last)
    s = v.numerator + v.denominator
    return tuple(p for p in (61, 67, 71, 73, 79) if s % p == 0) or 'ไม่มี'


def check(last=200):
    total = Fraction(0)
    for n in range(100, last):
        x = 1 / (Fraction(1, n) - Fraction(1, n + 1))
        total += 1 / x
    s = total.numerator + total.denominator
    return tuple(p for p in (61, 67, 71, 73, 79) if s // p * p == s) or 'ไม่มี'
