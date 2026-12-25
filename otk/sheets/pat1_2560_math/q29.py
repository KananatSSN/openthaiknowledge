"""ข้อ 29 — z + 1 = y² and z = 2x; with x + y + z = 15, 3(y² − 1)/2 + y = 15 gives y = 3, so x = 4, z = 8 and y < x < z.

The answer is (x, y, z). ``check`` tries every triple in the printed equations."""
from fractions import Fraction
from math import isqrt

PARAMS = {'total': 15}
ANSWER = (4, 3, 8)
VARIANTS = [{'total': 41}, {'total': 79}, {'total': 129}]


def solve(total):
    y = Fraction(-2 + isqrt(4 + 12 * (2 * total + 3)), 6)      # 3y² + 2y − (2·total + 3) = 0
    z = y * y - 1
    return z / 2, y, z


def check(total):
    found = []
    for x in range(1, total):
        for y in range(1, total - x):
            z = total - x - y
            if (z + 1) ** x == y ** (2 * x) and Fraction(1, 10) ** z == Fraction(1, 100) ** x:
                found.append((x, y, z))
    return found[0] if len(found) == 1 else None
