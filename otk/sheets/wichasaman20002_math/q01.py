"""ข้อ 1 — 1/(1 − √5) = −(1 + √5)/4 and 1/(3 − √5) = (3 + √5)/4, so the sum is 2/4 = 1/2.

The answer is 1/(p − √n) + 1/(q − √n). ``solve`` rationalises exactly (Fractions times √n); ``check``
evaluates in floating point."""

import math
from fractions import Fraction

PARAMS = {'p': 1, 'q': 3, 'n': 5}
ANSWER = Fraction(1, 2)
VARIANTS = [{'p': 2, 'q': 4, 'n': 3}, {'p': -1, 'q': 5, 'n': 7}, {'p': 0, 'q': 6, 'n': 2}]


def solve(p=1, q=3, n=5):
    # 1/(t − √n) = (t + √n)/(t² − n): rational part and √n part separately
    rat = Fraction(p, p * p - n) + Fraction(q, q * q - n)
    irr = Fraction(1, p * p - n) + Fraction(1, q * q - n)
    return rat if irr == 0 else float(rat) + float(irr) * math.sqrt(n)


def check(p=1, q=3, n=5):
    return 1 / (p - math.sqrt(n)) + 1 / (q - math.sqrt(n))
