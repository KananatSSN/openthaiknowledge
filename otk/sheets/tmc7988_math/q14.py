"""ข้อ 14 — The sum is 1/10 − 1/(n + 10) < 1/17, so n + 10 < 170/7 = 24.28… and n = 14.

``check`` adds the fractions one by one; m is the 17."""
from fractions import Fraction

PARAMS = {'m': 17}
ANSWER = 14
VARIANTS = [{'m': 20}]


def solve(m=17):
    # n + 10 < 10m/(m − 10)
    return (10 * m - 1) // (m - 10) - 10


def check(m=17):
    n, total = 0, Fraction(0)
    while total + Fraction(1, n + 10) - Fraction(1, n + 11) < Fraction(1, m):
        total += Fraction(1, n + 10) - Fraction(1, n + 11)
        n += 1
    return n

