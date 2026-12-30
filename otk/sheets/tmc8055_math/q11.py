"""ข้อ 11 — The height is 4 and its foot is 3 from D, so AC² is (6 + 3)² + 4² = 97 or (6 − 3)² + 4² = 25; only 97 is an option.

``check`` finds A on a grid; area is the area of the triangle."""
from math import isqrt

PARAMS = {'area': 24}
ANSWER = (25, 97)
VARIANTS = [{'area': 18}]


def solve(area=24):
    height = 2 * area // 12
    foot = isqrt(25 - height * height)
    return tuple(sorted({(6 - foot) ** 2 + height ** 2, (6 + foot) ** 2 + height ** 2}))


def check(area=24):
    # B(−6, 0), D(0, 0), C(6, 0) and A(x, y) with x² + y² = 25
    out = set()
    for x in range(-5, 6):
        for y in range(1, 6):
            if x * x + y * y == 25 and 6 * y == area:
                out.add((x - 6) ** 2 + y * y)
    return tuple(sorted(out))

