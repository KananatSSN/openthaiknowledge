"""ข้อ 25 — b₁⋯bₘ = 2^(a₁ + … + aₘ) ≥ 2¹⁰ needs Sₘ = m(2 − (m − 1)/9) ≥ 10, i.e. m(19 − m) ≥ 90, (m − 9)(m − 10) ≤ 0: the least m is 9.

The answer is the least m. ``check`` multiplies the powers of 2 term by term with exact fractions."""

import math
from fractions import Fraction

PARAMS = {'a1': 2, 'd': Fraction(-2, 9), 'target': 1024}
ANSWER = 9
VARIANTS = [{'target': 256}, {'a1': 3, 'd': Fraction(-1, 4), 'target': 4096}, {'a1': 1, 'd': Fraction(1, 2), 'target': 2 ** 20}]


def solve(a1=2, d=Fraction(-2, 9), target=1024):
    k = math.log2(target)
    # m a1 + m(m − 1)d/2 ≥ k: scan the quadratic's region
    for m in range(1, 10 ** 4):
        if m * a1 + m * (m - 1) * d / 2 >= k:
            return m
    return None


def check(a1=2, d=Fraction(-2, 9), target=1024):
    exp_sum, a = Fraction(0), Fraction(a1)
    for m in range(1, 10 ** 4):
        exp_sum += a
        a += d
        if 2 ** float(exp_sum) >= target - 1e-9:
            return m
    return None
