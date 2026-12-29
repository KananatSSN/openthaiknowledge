"""ข้อ 18 — x⁹(1 − x)⁻³ needs the coefficient of x¹¹: C(13, 2) = 78.

``check`` counts the exponent triples."""
from math import comb

PARAMS = {'n': 20}
ANSWER = 78
VARIANTS = [{'n': 19}]


def solve(n=20):
    return comb(n - 9 + 2, 2)


def check(n=20):
    return sum(n - i - j >= 3 for i in range(3, n) for j in range(3, n))
