"""ข้อ 8 — n(n + 1) = 272.

``check`` adds up; s is the 136."""
from math import isqrt

PARAMS = {'s': 136}
ANSWER = 16
VARIANTS = [{'s': 210}]


def solve(s=136):
    return (isqrt(8 * s + 1) - 1) // 2


def check(s=136):
    n = t = 0
    while t < s:
        n += 1
        t += n
    return n if t == s else None

