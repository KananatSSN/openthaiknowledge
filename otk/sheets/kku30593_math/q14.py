"""ข้อ 14 — the 972π cm³ ball in a cylinder of radius 18 (water 22 of 30 cm) raises the water 972/324 = 3 cm.

The answer is the rise. ``check`` raises the level until the volumes match."""

from fractions import Fraction

PARAMS = {'ball': 9, 'R': 18, 'water': 22, 'H': 30}
ANSWER = 3.0
VARIANTS = [{'R': 12}, {'ball': 6}, {'ball': 12, 'R': 24}]
TOL = 1e-9


def solve(ball=9, R=18, water=22, H=30):
    rise = Fraction(4, 3) * ball ** 3 / R ** 2
    return float(rise) if water + rise <= H else None


def check(ball=9, R=18, water=22, H=30):
    import math
    lo, hi = 0.0, float(H - water)
    target = 4 / 3 * math.pi * ball ** 3
    if math.pi * R * R * hi < target:
        return None
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if math.pi * R * R * m < target else (lo, m)
    return lo
