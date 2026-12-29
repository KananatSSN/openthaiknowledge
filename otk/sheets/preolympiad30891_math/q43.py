"""ข้อ 43 — (5/12)·(4/25) = 1/15 and a³⁻²b⁻⁴⁺⁵ = ab, so the value is ab/15.

(5aᵐb⁻⁴/12) ÷ (25a²b⁻⁵/4); the answer is (coefficient, power of a, power of b).
``check`` recovers it from values at powers of 2."""
from fractions import Fraction

PARAMS = {'m': 3, 'p': 5, 'q': 25}
ANSWER = (Fraction(1, 15), 1, 1)
VARIANTS = [{'m': 5}, {'p': 3}, {'m': 4, 'p': 10, 'q': 5}]


def solve(m=3, p=5, q=25):
    return (Fraction(p * 4, 12 * q), m - 2, -4 + 5)


def check(m=3, p=5, q=25):
    def f(a, b):
        return (p * Fraction(a) ** m * Fraction(b) ** -4 / 12) / (q * Fraction(a) ** 2 * Fraction(b) ** -5 / 4)

    def power(ratio):
        return next(k for k in range(-9, 10) if Fraction(2) ** k == ratio)

    return (f(1, 1), power(f(2, 1) / f(1, 1)), power(f(1, 2) / f(1, 1)))
