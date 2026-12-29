"""ข้อ 18 — 8k/((2k − 1)²(2k + 1)²) = 1/(2k − 1)² − 1/(2k + 1)², so A = 1 − 1/41² and 1681A = 1680.

``check`` adds the fractions."""
from fractions import Fraction

PARAMS = {'n': 20}
ANSWER = 1680
VARIANTS = [{'n': 10}]


def solve(n=20):
    return (2 * n + 1) ** 2 - 1


def check(n=20):
    A = sum(Fraction(8 * k, (2 * k - 1) ** 2 * (2 * k + 1) ** 2) for k in range(1, n + 1))
    return (2 * n + 1) ** 2 * A
