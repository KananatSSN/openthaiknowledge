"""ข้อ 22 — 6 and 9 floors.

``check`` builds the pyramids floor by floor; d is Diana's 45 cups."""
from math import isqrt

PARAMS = {'d': 45}
ANSWER = 3
VARIANTS = [{'d': 55}]


def solve(d=45):
    return (isqrt(8 * d + 1) - isqrt(8 * 21 + 1)) // 2


def check(d=45):
    def floors(cups):
        n = 0
        while cups > 0:
            n += 1
            cups -= n
        return n if cups == 0 else None
    return floors(d) - floors(21)

