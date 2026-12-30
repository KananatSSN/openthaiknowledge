"""ข้อ 21 — V₁ = 8a²π/3 and V₂ = 27aπ.

``check`` computes the volumes by adding thin discs; b is the 3 of the second line."""
from fractions import Fraction

PARAMS = {'b': 3}
ANSWER = 89
VARIANTS = [{'b': 6}]


def solve(b=3):
    f = Fraction(8, 3) / (9 * b)
    return f.numerator + f.denominator


def check(b=3):
    a, n = 1.0, 4000
    v1 = sum((a * 2 * (k + 0.5) / n) ** 2 for k in range(n)) * 2 / n
    high = b * a * 3
    v2 = sum((high * (k + 0.5) / n / (b * a)) ** 2 for k in range(n)) * high / n
    f = Fraction(v1 / v2).limit_denominator(500)
    return f.numerator + f.denominator

