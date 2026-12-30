"""ข้อ 15 — y² = x²/((x − 1)(x + 1)), and the product telescopes to 2 · 25/26.

``check`` multiplies the fractions; n is the 25."""
from fractions import Fraction

PARAMS = {'n': 25}
ANSWER = 13
VARIANTS = [{'n': 5}]


def solve(n=25):
    return 25 / Fraction(2 * n, n + 1)


def check(n=25):
    p = Fraction(1)
    for x in range(2, n + 1):
        p *= Fraction(x ** 3 + x * x, x ** 3 + x * x - x - 1)
    return 25 / p

