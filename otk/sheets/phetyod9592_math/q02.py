"""ข้อ 2 — A = 99/100 and B = 2(1/2 − 1/101) = 99/101, so 1/A + 1/B = 201/99 = 67/33.

``check`` adds the fractions."""
from fractions import Fraction

PARAMS = {'n': 100}
ANSWER = 67 / 33
VARIANTS = [{'n': 50}]


def solve(n=100):
    return (2 * n + 1) / (n - 1)


def check(n=100):
    A = sum(Fraction(1, k * (k + 1)) for k in range(1, n))
    B = sum(Fraction(1, k * (k + 1) // 2) for k in range(2, n + 1))
    return float(1 / A + 1 / B)
