"""ข้อ 1 — 3⁻⁸ · 3⁻⁵ = 3⁻¹³, so n = −13 is divisible by 13.

``check`` works with exact fractions; k is the exponent −9."""
from fractions import Fraction

PARAMS = {'k': -9}
ANSWER = 'A'
VARIANTS = [{'k': -11}]


def solve(k=-9):
    n = k + 1 - 6 + 1
    return ', '.join(c for c, d in zip('ABCD', (13, 11, 7, 5)) if n % d == 0) or 'E'


def check(k=-9):
    v, n = 3 * Fraction(3) ** k * 3 * Fraction(9) ** -3, 0
    while v < 1:
        v *= 3
        n -= 1
    assert v == 1
    return ', '.join(c for c, d in zip('ABCD', (13, 11, 7, 5)) if n % d == 0) or 'E'
