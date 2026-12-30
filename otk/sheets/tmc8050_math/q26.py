"""ข้อ 26 — √3 = 1.7320…: 1 + 17 + 173 + 1732 = 1923.

``check`` uses whole-number square roots; q is tan²x, 3 for π/3."""
from math import floor, isqrt, sqrt

PARAMS = {'q': 3}
ANSWER = 1923
VARIANTS = [{'q': 2}]


def solve(q=3):
    return sum(floor(10 ** k * sqrt(q)) for k in range(4))


def check(q=3):
    return sum(isqrt(q * 100 ** k) for k in range(4))
