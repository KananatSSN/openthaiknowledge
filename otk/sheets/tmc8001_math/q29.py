"""ข้อ 29 — f(f(x)) = 1/2, so f(x) is 1/4 or 3/4 and x is 1/8, 3/8, 5/8 or 7/8: the largest 400x is 350.

``check`` tests the 64ths; m is the 400."""
from fractions import Fraction

PARAMS = {'m': 400}
ANSWER = 350
VARIANTS = [{'m': 80}]


def solve(m=400):
    return m * 7 // 8


def check(m=400):
    best = 0
    for k in range(1, 64):
        v = Fraction(k, 64)
        for _ in range(3):
            v = 2 * v if 2 * v <= 1 else 2 * (1 - v)
        if v == 1:
            best = max(best, m * Fraction(k, 64))
    return int(best)
