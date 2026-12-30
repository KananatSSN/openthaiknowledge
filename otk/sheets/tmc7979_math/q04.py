"""ข้อ 4 — ABCE is a square and CDE an equilateral triangle; ADE has ∠AED = 150°, so ∠ADE = 15° and ∠ADC = 60° − 15° = 45°.

``check`` uses coordinates; apex is the angle EDC (60° for equal sides)."""
from math import atan2, degrees, radians, tan

PARAMS = {'apex': 60}
ANSWER = 45
TOL = 1e-6
VARIANTS = [{'apex': 90}]


def solve(apex=60):
    if apex == 60:
        return apex - (180 - 90 - 60) / 2
    h = 0.5 / tan(radians(apex / 2))
    return apex / 2 + degrees(atan2(0.5, 1 + h))


def check(apex=60):
    # A(0, 0), B(1, 0), C(1, 1), E(0, 1), D above EC
    x, y = 0.5, 1 + 0.5 / tan(radians(apex / 2))
    return abs(degrees(atan2(1 - y, 1 - x) - atan2(-y, -x))) % 360 if y > 1 else None

