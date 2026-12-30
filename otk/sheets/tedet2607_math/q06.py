"""ข้อ 6 — (8 · 4000)/(8 · 400) = 10.

``check`` computes the squares; d is the 4 above and below the round numbers."""
from fractions import Fraction

PARAMS = {'d': 4, 'n': 2000}
ANSWER = 10
VARIANTS = [{'d': 4, 'n': 3000}]


def solve(d=4, n=2000):
    return Fraction(n, 200)


def check(d=4, n=2000):
    return Fraction((n + d) ** 2 - (n - d) ** 2, (200 + d) ** 2 - (200 - d) ** 2)

