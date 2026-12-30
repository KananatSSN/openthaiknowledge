"""ข้อ 18 — 28/45 to 37/45.

``check`` works with the common denominator 90; d is the denominator."""
from fractions import Fraction

PARAMS = {'d': 45}
ANSWER = 10
VARIANTS = [{'d': 40}]


def solve(d=45):
    return sum(Fraction(3, 5) < Fraction(k, d) < Fraction(5, 6) for k in range(1, d))


def check(d=45):
    return len([k for k in range(1, d) if 5 * k > 3 * d and 6 * k < 5 * d])

