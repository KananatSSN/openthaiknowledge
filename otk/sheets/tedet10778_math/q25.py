"""ข้อ 25 — ∠DBC = 22.5° and ∠BCD = 180° − 60°, so ∠BDC = 37.5°.

``check`` meets the two rays with coordinates; a is the angle A = 45°."""
from fractions import Fraction
from cmath import phase, rect
from math import degrees, radians

PARAMS = {'a': 45}
ANSWER = 375
VARIANTS = [{'a': 50}]


def solve(a=45):
    return 10 * (60 - Fraction(90 - a, 2))


def check(a=45):
    b, c = rect(1, radians((90 - a) / 2)), rect(1, radians(60))
    # D = s·b = 1 + t·c with B = 0 and C = 1
    s = c.conjugate().imag / (b * c.conjugate()).imag
    D = s * b
    return round(10 * abs(degrees(phase((0 - D) / (1 - D)))), 6)

