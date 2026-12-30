"""ข้อ 4 — The distances from O to AD and BC are √(17² − 8²) = 15 and √(17² − 15²) = 8, so the area is 23(16 + 30)/2 = 529.

``check`` adds the four triangles at O by their angles; ad is the side AD."""
from math import isqrt, asin, sin, pi

PARAMS = {'ad': 16}
ANSWER = 529
TOL = 1e-6
VARIANTS = [{'ad': 30}]


def solve(ad=16):
    return (isqrt(17 ** 2 - (ad // 2) ** 2) + isqrt(17 ** 2 - 15 ** 2)) * (ad + 30) // 2


def check(ad=16):
    top, bottom = 2 * asin(ad / 34), 2 * asin(15 / 17)
    side = (2 * pi - top - bottom) / 2                      # 90° for AD = 16
    return 17 ** 2 / 2 * (sin(top) + sin(bottom) + 2 * sin(side))

