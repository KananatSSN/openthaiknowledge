"""ข้อ 12 — A 45 cm square: 5 by 3 tiles.

``check`` tries the side of the square; b is the longer side of the tile."""
from math import lcm

PARAMS = {'b': 15}
ANSWER = 15
VARIANTS = [{'b': 12}]


def solve(b=15):
    side = lcm(9, b)
    return (side // 9) * (side // b)


def check(b=15):
    side = next(s for s in range(1, 999) if s % 9 == 0 and s % b == 0)
    return side * side // (9 * b)

