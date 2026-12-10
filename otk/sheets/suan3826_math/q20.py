"""ข้อ 20 — with S = 2/3 + … + 2023/2024, the expression is (½ + S)(S + q) − (½ + S + q)S = ½ q with q = 2024/2025: 1012/2025,
so y − x = 1013.

The answer is y − x in lowest terms. ``check`` evaluates the whole expression with exact fractions."""

from fractions import Fraction

PARAMS = {'n': 2024}
ANSWER = 1013
VARIANTS = [{'n': 10}, {'n': 99}, {'n': 500}]


def solve(n=2024):
    v = Fraction(1, 2) * Fraction(n, n + 1)
    return v.denominator - v.numerator


def check(n=2024):
    S = sum(Fraction(k - 1, k) for k in range(3, n + 1))
    a, q = Fraction(1, 2), Fraction(n, n + 1)
    v = (a + S) * (S + q) - (a + S + q) * S
    return v.denominator - v.numerator
