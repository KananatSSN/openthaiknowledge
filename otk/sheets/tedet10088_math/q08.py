"""ข้อ 8 — 144π : 36π.

``check`` adds thin slices; h is the 12."""
from fractions import Fraction

PARAMS = {'h': 12}
ANSWER = 4
VARIANTS = [{'h': 15}]


def solve(h=12):
    return Fraction(36 * h, 4 * 27)


def check(h=12):
    n = 2000
    cone = sum((6 * (k + 0.5) / n) ** 2 * h / n for k in range(n))
    ball = sum(9 - (-3 + 6 * (k + 0.5) / n) ** 2 for k in range(n)) * 6 / n
    return round(cone / ball, 4)

