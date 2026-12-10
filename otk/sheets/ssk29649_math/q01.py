"""ข้อ 1.1 — 1/(k(k + 1)) = 1/k − 1/(k + 1) for k = 1 to 10 telescopes to 1 − 1/11 = 10/11.

The answer is the sum. ``last`` is the last denominator. ``check`` adds the terms."""

from fractions import Fraction

PARAMS = {'last': 110}
ANSWER = 10 / 11
VARIANTS = [{'last': 90}, {'last': 132}, {'last': 20}]
TOL = 1e-12


def solve(last=110):
    import math
    k = (math.isqrt(4 * last + 1) - 1) // 2
    assert k * (k + 1) == last
    return float(1 - Fraction(1, k + 1))


def check(last=110):
    s, k = Fraction(0), 1
    while k * (k + 1) <= last:
        s += Fraction(1, k * (k + 1))
        k += 1
    return float(s)
