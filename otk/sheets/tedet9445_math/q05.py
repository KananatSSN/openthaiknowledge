"""ข้อ 5 — The area is 8 · 2 = 16, so the side is 4.

``check`` finds the side by trying; n is the number of small squares."""
from math import isqrt, sqrt

PARAMS = {'n': 8}
ANSWER = 16
VARIANTS = [{'n': 18}]


def solve(n=8):
    return 4 * isqrt(2 * n)


def check(n=8):
    area = sum(sqrt(2) ** 2 for _ in range(n))
    return next(4 * s for s in range(1, 100) if abs(s * s - area) < 1e-9)

