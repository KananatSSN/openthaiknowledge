"""ข้อ 3 — The least natural number is 1.

``check`` tries A; n is the 140."""
from fractions import Fraction

PARAMS = {'n': 140}
ANSWER = 600
VARIANTS = [{'n': 70}]


def solve(n=140):
    return Fraction(30, 7) * n


def check(n=140):
    total = 30 * (n // 7)
    least = min((total // a, a) for a in range(1, total + 1) if total % a == 0)
    return least[1]

