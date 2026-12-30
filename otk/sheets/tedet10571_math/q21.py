"""ข้อ 21 — y = 4x² − 6x + 20 is largest for x = 4.

``check`` computes for many a and x; m is the largest x."""
from math import ceil, floor, sqrt

PARAMS = {'m': 4}
ANSWER = 60
VARIANTS = [{'m': 2}]


def solve(m=4):
    return max(4 * m * m - 6 * m + 20, 30)


def check(m=4):
    out = set()
    for i in range(1, 100):
        a = 4 + i / 100
        u, v, w = floor(sqrt(a * ceil(a))), ceil((10 * a * floor(a)) ** (1 / 3)), floor(a) * ceil(a)
        out.add(max(u * x * x - v * x + w for x in (k / 20 for k in range(-20, 20 * m + 1))))
    return out.pop() if len(out) == 1 else None

