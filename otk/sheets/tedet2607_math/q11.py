"""ข้อ 11 — 9k² + 25k² = 1224 gives k = 6 and 8k = 48.

``check`` tries the sides; s is the sum of the areas."""
from math import isqrt

PARAMS = {'s': 1224}
ANSWER = 48
VARIANTS = [{'s': 850}]


def solve(s=1224):
    return 8 * isqrt(s // 34)


def check(s=1224):
    return next(a + b for a in range(1, 100) for b in range(1, 100) if 5 * a == 3 * b and a * a + b * b == s)

