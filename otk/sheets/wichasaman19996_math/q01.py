"""ข้อ 1 — 1/(2 + √3) = 2 − √3 and (1/2 + √3)² = 13/4 + √3, so the √3 parts cancel and the sum is 21/4.

The answer is 1/(p + √n) + (q + √n)². ``solve`` rationalises; ``check`` evaluates in floating point."""

import math
from fractions import Fraction

PARAMS = {'p': 2, 'q': Fraction(1, 2), 'n': 3}
ANSWER = Fraction(21, 4)
VARIANTS = [{'p': 3}, {'q': 2}, {'p': 4, 'n': 5}]


def solve(p=2, q=Fraction(1, 2), n=3):
    d = p * p - n                                   # 1/(p + √n) = (p − √n)/d
    rational = Fraction(p, d) + q * q + n
    surd = Fraction(-1, d) + 2 * q                  # coefficient of √n
    return rational if surd == 0 else float(rational) + float(surd) * math.sqrt(n)


def check(p=2, q=Fraction(1, 2), n=3):
    r = math.sqrt(n)
    return 1 / (p + r) + (float(q) + r) ** 2
