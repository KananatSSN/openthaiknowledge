"""ข้อ 12 — 30 < a² < 31, so 5 < a < 6.

``check`` tests many b; s is the 31."""
from math import isqrt, sqrt

PARAMS = {'s': 31}
ANSWER = 5
VARIANTS = [{'s': 45}]


def solve(s=31):
    return isqrt(s - 1)


def check(s=31):
    out = set()
    for k in range(1, 100):
        a = sqrt(s - (k / 100) ** 2)
        out |= {n for n in range(100) if a - 1 < n < a}
    return out.pop() if len(out) == 1 else None

