"""ข้อ 14 — ||x| − |y|| ≥ 2 inside |x| + |y| ≤ 4: eight right triangles of area 1.

``check`` counts the middle points of a fine net; s is the 16."""
from math import log2

PARAMS = {'s': 16}
ANSWER = 8
VARIANTS = [{'s': 64}]
TOL = 1e-6


def solve(s=16):
    # in each quadrant two right triangles with hypotenuse k − 2 on an axis
    return 2 * (log2(s) - 2) ** 2


def check(s=16):
    n, k = 40, int(log2(s))
    points = 0.0
    for i in range(k * n):
        for j in range(k * n):
            # doubled coordinates of the middle of a cell with side 1/n
            a, b = 2 * i + 1, 2 * j + 1
            if a + b <= 2 * k * n and (a - b) ** 2 >= (4 * n) ** 2:
                points += 0.5 if a + b == 2 * k * n or abs(a - b) == 4 * n else 1
    return 4 * points / n ** 2
