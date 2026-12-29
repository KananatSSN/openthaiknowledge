"""ข้อ 40 — 4⁸·3⁶/24⁵ = 2¹⁶·3⁶/(2¹⁵·3⁵) = 6.

((4ᵃ)² × (3⁻³)⁻²)/24ᵇ. ``solve`` adds exponents of 2 and 3; ``check`` multiplies out."""
from fractions import Fraction

PARAMS = {'a': 4, 'b': 5}
ANSWER = 6
VARIANTS = [{'a': 5}, {'b': 4}, {'a': 3, 'b': 6}]


def solve(a=4, b=5):
    return Fraction(2) ** (4 * a - 3 * b) * Fraction(3) ** (6 - b)


def check(a=4, b=5):
    return Fraction((4 ** a) ** 2) * (Fraction(1, 27) ** -2) / 24 ** b
