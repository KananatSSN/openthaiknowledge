"""ข้อ 2.1 — BC = 25 and the inradius is (7 + 24 − 25)/2 = 3, so the shaded area is 84 − 9π = x + (y/4)π with x = 84, y = −36: 48.

The answer is x + y. ``check`` finds the inradius from area and semiperimeter."""

PARAMS = {'ac': 7, 'ab': 24}
ANSWER = 48
VARIANTS = [{'ac': 5, 'ab': 12}, {'ac': 8, 'ab': 15}, {'ac': 20, 'ab': 21}]


def solve(ac=7, ab=24):
    import math
    bc = math.isqrt(ac * ac + ab * ab)
    r = (ac + ab - bc) // 2
    return ac * ab // 2 - 4 * r * r


def check(ac=7, ab=24):
    import math
    bc = math.hypot(ac, ab)
    area = ac * ab / 2
    r = area / ((ac + ab + bc) / 2)
    return int(round(area - 4 * r * r))
