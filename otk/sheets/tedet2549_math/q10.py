"""ข้อ 10 — The small edge is 4 cm, the large 8 cm.

``check`` tries the edges; s is the surface 96."""
from math import isqrt

PARAMS = {'s': 96}
ANSWER = 512
VARIANTS = [{'s': 54}]


def solve(s=96):
    return 8 * isqrt(s // 6) ** 3


def check(s=96):
    e = next(e for e in range(1, 100) if 6 * e * e == s)
    return (e + e) ** 3

