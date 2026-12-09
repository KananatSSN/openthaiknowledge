"""ข้อ 16 — 1/(n(n + 1)) = 1/n − 1/(n + 1), so S = 1/2 − 1/8 = 3/8 and 16S = 6.

The answer is 16S. ``check`` adds the terms."""

from fractions import Fraction

PARAMS = {'first': 2, 'last': 7, 'k': 16}
ANSWER = 6
VARIANTS = [{'last': 9, 'k': 10}, {'first': 3, 'k': 24}, {'last': 11, 'k': 12}]


def solve(first=2, last=7, k=16):
    v = k * (Fraction(1, first) - Fraction(1, last + 1))
    return int(v) if v.denominator == 1 else float(v)


def check(first=2, last=7, k=16):
    v = k * sum(Fraction(1, n * (n + 1)) for n in range(first, last + 1))
    return int(v) if v.denominator == 1 else float(v)
