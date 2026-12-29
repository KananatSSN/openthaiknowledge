"""ข้อ 20 — S₁₀/S₁₂ = (2⁵ − 1)/(2⁶ − 1) = 31/63, so the sum is 31.

``r2`` is r². ``check`` adds up the terms."""
from fractions import Fraction

PARAMS = {'total': 63, 'r2': 2, 'n': 12, 'm': 10}
ANSWER = 31
VARIANTS = [{'total': 126}, {'m': 8}, {'r2': 3, 'n': 8, 'm': 4, 'total': 80}]


def solve(total=63, r2=2, n=12, m=10):
    return Fraction(total * (r2 ** (m // 2) - 1), r2 ** (n // 2) - 1)


def check(total=63, r2=2, n=12, m=10):
    terms = [r2 ** (k / 2) for k in range(n)]
    return total * sum(terms[:m]) / sum(terms)
