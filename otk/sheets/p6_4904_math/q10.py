"""ข้อ 10 — 12 pieces for 40 baht is 3 pieces for 10 baht (option 2).

The answer is the pieces for m baht. ``check`` tries piece counts."""

from fractions import Fraction

PARAMS = {'n': 12, 'c': 40, 'm': 10}
ANSWER = 3
VARIANTS = [{'m': 30}, {'n': 15, 'c': 60}, {'n': 8, 'c': 20, 'm': 15}]


def solve(n=12, c=40, m=10):
    v = Fraction(n * m, c)
    return int(v) if v.denominator == 1 else float(v)


def check(n=12, c=40, m=10):
    for k in range(0, 10000):
        if k * c == n * m:
            return k
    return n * m / c
