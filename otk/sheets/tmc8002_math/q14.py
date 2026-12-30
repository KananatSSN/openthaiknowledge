"""ข้อ 14 — 1/2 ≤ x²/2 ≤ 2 gives 1 ≤ |x| ≤ 2; the largest sum with different signs is 2 − 1 = 1.

``check`` searches a net of values; r is the bound 1."""
from math import log2

PARAMS = {'r': 1}
ANSWER = 1
VARIANTS = [{'r': 3}]


def solve(r=1):
    return 2 ** ((r + 1) / 2) - 2 ** ((1 - r) / 2)


def check(r=1):
    A = [k / 8 for k in range(-80, 81) if k and abs(log2((k / 8) ** 2 / 2)) <= r]
    return max(p + q for p in A for q in A if p * q < 0)
