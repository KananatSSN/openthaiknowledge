"""ข้อ 10 — the base is 35 × 50 = 1750 cm²; 42000 − 5250 = 36750 cm³ stands 21 cm deep.

The answer is the depth. ``check`` drains the tank one centimetre layer at a time."""

from fractions import Fraction

PARAMS = {'w': 35, 'ln': 50, 'full': 42000, 'used': 5250}
ANSWER = 21
VARIANTS = [{'used': 7000}, {'w': 30, 'full': 36000, 'used': 6000}, {'used': 1750}]


def solve(w=35, ln=50, full=42000, used=5250):
    v = Fraction(full - used, w * ln)
    return int(v) if v.denominator == 1 else float(v)


def check(w=35, ln=50, full=42000, used=5250):
    h = full // (w * ln)
    water = full - used
    depth = 0
    while water >= w * ln:
        water -= w * ln
        depth += 1
    assert water == 0 and depth <= h
    return depth
