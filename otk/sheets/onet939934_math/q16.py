"""ข้อ 16 — 96t − 16t² ≥ 80 is (t − 1)(t − 5) ≤ 0.

``check`` lists the times on a grid."""
from math import sqrt

PARAMS = {'h': 80}
ANSWER = 2
VARIANTS = [{'h': 128}]                         # 2 ≤ t ≤ 4
OPTIONS = ((1, 2), (1, 5), (2, 3), (2, 4), (3, 6))


def solve(h=80):
    r = sqrt(9 - h / 16)
    return OPTIONS.index((3 - r, 3 + r)) + 1


def check(h=80):
    times = [k / 8 for k in range(49) if 96 * k / 8 - 16 * (k / 8) ** 2 >= h]
    return OPTIONS.index((times[0], times[-1])) + 1
