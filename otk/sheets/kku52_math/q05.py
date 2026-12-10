"""ข้อ 5 — the arm (80 cm) is level and the 45 cm ruler upright at the hand, so tan A = 45/80 = 9/16.

The answer is tan A. ``check`` measures the angle of the sight line through the ruler's top."""

from fractions import Fraction

PARAMS = {'arm': 80, 'ruler': 45}
ANSWER = 9 / 16
VARIANTS = [{'arm': 60}, {'ruler': 30}, {'arm': 70, 'ruler': 35}]
TOL = 1e-12


def solve(arm=80, ruler=45):
    return float(Fraction(ruler, arm))


def check(arm=80, ruler=45):
    import math
    return math.tan(math.atan2(ruler, arm))
