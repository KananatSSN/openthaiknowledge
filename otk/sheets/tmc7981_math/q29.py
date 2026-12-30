"""ข้อ 29 — n = 8 gives the right side 2; ⌊√x⌋ ≤ 8 is needed, so x ≤ 80.

``check`` goes through the numbers; r is the right side."""
from math import isqrt

PARAMS = {'r': 2}
ANSWER = 80
VARIANTS = [{'r': 3}]


def solve(r=2):
    return (r + 1) ** 4 - 1


def check(r=2):
    return max(x for x in range(0, 2000) if isqrt(isqrt(x)) == r)
