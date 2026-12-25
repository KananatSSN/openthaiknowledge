"""ข้อ 30 — (1 + tan k°)(1 + tan(45° − k°)) = 2, and 1°, …, 44° make 22 such pairs.

The angles go up in steps of ``d`` = 1 degree below 45°. ``check`` adds the logarithms."""
import math

PARAMS = {'d': 1}
ANSWER = 22
VARIANTS = [{'d': 3}, {'d': 5}, {'d': 9}]


def solve(d):
    return (45 // d - 1) / 2


def check(d):
    return math.fsum(math.log2(1 + math.tan(math.radians(k))) for k in range(d, 45, d))
