"""ข้อ 28 — the four faces share 360 − 100 = 260, so the slant height is 13 and the height 12; the circumsphere has
(12 − R)² + 50 = R², R = 97/12, and √a = 2R = 97/6.

The answer is √a. ``check`` bisects R."""

from fractions import Fraction

PARAMS = {'side': 10, 'area': 360}
ANSWER = 97 / 6
VARIANTS = [{'area': 260}, {'side': 6, 'area': 96}, {'area': 400}]
TOL = 1e-9


def solve(side=10, area=360):
    import math
    face = Fraction(area - side * side, 4)
    slant = 2 * face / side
    h = math.sqrt(slant * slant - Fraction(side, 2) ** 2)
    R = (h * h + side * side / 2) / (2 * h)
    return 2 * R


def check(side=10, area=360):
    import math
    slant = (area - side * side) / (2 * side)
    h = math.sqrt(slant * slant - side * side / 4)
    top, corner = (0.0, 0.0, h), (side / 2, side / 2, 0.0)
    lo, hi = -100.0, h
    for _ in range(300):
        z = (lo + hi) / 2                              # centre height
        lo, hi = (lo, z) if math.dist((0, 0, z), corner) > math.dist((0, 0, z), top) else (z, hi)
    return 2 * math.dist((0, 0, lo), top)
