"""ข้อ 19 — n(n + 1)/2 = 300.

``check`` adds the numbers on the screen; t is the 300."""
from math import isqrt

PARAMS = {'t': 300}
ANSWER = 24
VARIANTS = [{'t': 210}]


def solve(t=300):
    return (isqrt(8 * t + 1) - 1) // 2


def check(t=300):
    total = n = 0
    while total < t:
        n += 1
        total += n
    return n if total == t else None

