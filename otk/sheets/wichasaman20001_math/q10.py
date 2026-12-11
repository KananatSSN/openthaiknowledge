"""ข้อ 10 — the degrees match (13 + 2 = 15), so the limit is the ratio of leading coefficients: 2¹³ · 1/(−2)¹⁵ = −1/4.

The answer is lim (p + 2n)^e1 (q + n)^e2 / (s − 2n)^(e1 + e2). ``check`` evaluates at a large n with logs."""

import math
from fractions import Fraction

PARAMS = {'p': 3, 'e1': 13, 'q': 5, 'e2': 2, 's': 1}
ANSWER = Fraction(-1, 4)
TOL = 1e-6
VARIANTS = [{'e2': 3}, {'e1': 4, 'e2': 4}, {'p': -7, 'q': 0, 's': 9, 'e1': 1, 'e2': 1}]


def solve(p=3, e1=13, q=5, e2=2, s=1):
    return Fraction(2 ** e1, (-2) ** (e1 + e2))


def check(p=3, e1=13, q=5, e2=2, s=1):
    n = 1e9
    num = e1 * math.log(p + 2 * n) + e2 * math.log(q + n)
    den = (e1 + e2) * math.log(abs(s - 2 * n))
    sign = (-1) ** (e1 + e2)
    return sign * math.exp(num - den)
