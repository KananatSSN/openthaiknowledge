"""ข้อ 2 — the 288π ball in a cylinder of radius 12 raises the water by 288/144 = 2, from 15 to 17 (below the rim at 20).

The answer is the new water height. ``check`` raises the level until the volumes match."""

from fractions import Fraction

PARAMS = {'ball': 6, 'R': 12, 'water': 15, 'H': 20}
ANSWER = 17.0
VARIANTS = [{'R': 8}, {'ball': 3}, {'water': 10, 'ball': 9, 'R': 18}]
TOL = 1e-9


def solve(ball=6, R=12, water=15, H=20):
    rise = Fraction(4, 3) * ball ** 3 / R ** 2
    return float(water + rise) if water + rise <= H else None


def check(ball=6, R=12, water=15, H=20):
    import math
    target = 4 / 3 * math.pi * ball ** 3
    lo, hi = float(water), float(H)
    if math.pi * R * R * (hi - water) < target:
        return None
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if math.pi * R * R * (m - water) < target else (lo, m)
    return lo
