"""ข้อ 16 — A = 70 and B = 50; at high tide 40 m are under water.

``check`` tries the lengths; d is the 20."""
from fractions import Fraction

PARAMS = {'d': 20}
ANSWER = 10
VARIANTS = [{'d': 14}]


def solve(d=20):
    return Fraction(5 * d, 2) - 2 * d


def check(d=20):
    a = next(a for a in range(d + 1, 2000) if 2 * a * 5 == 2 * (a - d) * 7)
    under = a - Fraction(3 * a, 7)
    return a - d - under

