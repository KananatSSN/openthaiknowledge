"""ข้อ 29 — 2⁸·5/(2⁶·5) = 4.

(2ᵐ⁺² + 2ᵐ)/(2ᵐ + 2ᵐ⁻²) with bases ``base``. ``check`` works out the powers."""
from fractions import Fraction

PARAMS = {'base': 2, 'm': 8}
ANSWER = 4
VARIANTS = [{'base': 3}, {'m': 5}, {'base': 5, 'm': 4}]


def solve(base=2, m=8):
    return base * base


def check(base=2, m=8):
    return Fraction(base ** (m + 2) + base ** m, base ** m + base ** (m - 2))
