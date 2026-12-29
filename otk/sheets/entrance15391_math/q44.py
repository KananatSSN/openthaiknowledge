"""ข้อ 44 — A(7, 5); (y − 2)²/9 − (x − 1)²/4 = 1 has vertices (1, 5) and (1, −1): ½·6·6 = 18.

``check`` finds the vertices on x = 1 and uses the determinant formula."""
from math import sqrt

PARAMS = {'s': 12}                              # x + y = s
ANSWER = 18
VARIANTS = [{'s': 21}]


def solve(s=12):
    x = (15 + 4 * s) / 9
    return 6 * abs(x - 1) / 2


def check(s=12):
    x = next(k / 9 for k in range(-900, 901) if 5 * k - 4 * (9 * s - k) == 135)
    y = s - x
    r = sqrt(256 - 16 * (-9 + 18 - 29))         # 4y² − 16y + (−9 + 18 − 29) = 0 on x = 1
    b, c = (16 + r) / 8, (16 - r) / 8
    return abs((1 - x) * (c - y) - (1 - x) * (b - y)) / 2
