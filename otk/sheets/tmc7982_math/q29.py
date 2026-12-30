"""ข้อ 29 — The right side is 2, so ⌊√x⌋ < 9 and x < 81: x = 80.

``check`` tests all x; n is the answer of item 28."""
from math import isqrt

PARAMS = {'n': 8}
ANSWER = 80
VARIANTS = [{'n': 0}]


def solve(n=8):
    return (n * n // 32 + 1) ** 4 - 1


def check(n=8):
    return max(x for x in range(5000) if 32 * isqrt(isqrt(x)) == n * n)
