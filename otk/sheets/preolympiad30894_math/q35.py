"""ข้อ 35 — 2x + 1 = 3x − 3, so x = 4.

5²ˣ⁺ᵖ = 125ˣ⁻ᑫ. ``check`` tries integers."""
from fractions import Fraction

PARAMS = {'p': 1, 'q': 1}
ANSWER = 4
VARIANTS = [{'p': 3}, {'q': 2}, {'p': -5, 'q': 1}]


def solve(p=1, q=1):
    return p + 3 * q


def check(p=1, q=1):
    return next(x for x in range(-20, 21) if Fraction(5) ** (2 * x + p) == Fraction(125) ** (x - q))
