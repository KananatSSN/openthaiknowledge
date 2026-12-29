"""ข้อ 44 — 140 − 112 + 7 = 35, and each bracket is 2/3, so the second sum is 2.

``check`` adds the terms."""
from math import cos, pi

PARAMS = {'n': 7}
ANSWER = 33
VARIANTS = [{'n': 8}]


def solve(n=7):
    return n * (n + 1) * (2 * n + 1) / 6 - 2 * n * (n + 1) + n - 2


def check(n=7):
    s = sum((((-1) ** k + cos(k * pi)) / (3 * (-1) ** (k + 2))) ** k for k in range(1, 200))
    return sum(k * k - 4 * k + 1 for k in range(1, n + 1)) - s
