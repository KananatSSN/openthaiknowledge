"""ข้อ 28 — n(n + 1)² upright and 2n²(n + 1) level rods: 2,520 against 8.

``check`` counts the rods one by one; n is the number 9."""
from fractions import Fraction

PARAMS = {'n': 9}
ANSWER = 315
VARIANTS = [{'n': 7}]


def solve(n=9):
    return Fraction(n * (n + 1) ** 2 + 2 * n * n * (n + 1), 8)


def check(n=9):
    def rods(m):
        joints = [(x, y, z) for x in range(m + 1) for y in range(m + 1) for z in range(m + 1)]
        n = 0
        for x, y, z in joints:
            n += z < m                             # upright
            n += (x < m and z > 0) + (y < m and z > 0)   # no level rods on the ground
        return n
    return Fraction(rods(n), rods(1))

