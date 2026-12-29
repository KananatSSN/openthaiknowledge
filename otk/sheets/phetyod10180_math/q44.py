"""ข้อ 44 — a₃ = 9 and a₁ + a₅ = 82 give r = 3: 1, 3, 9, 27, 81 and (27 + 3)/3 = 10.

``check`` bisects for the ratio above 1."""
from math import sqrt

PARAMS = {'s': 91}
ANSWER = 10
VARIANTS = [{'s': 47.25}]


def solve(s=91):
    # (a₂ + a₄)² = a₃(a₁ + 2a₃ + a₅)
    return sqrt(9 * (s + 9)) / 3


def check(s=91):
    lo, hi = 1.0, 100.0
    for _ in range(100):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if 9 / r ** 2 + 9 + 9 * r * r < s else (lo, r)
    return (9 / lo + 9 * lo) / 3
