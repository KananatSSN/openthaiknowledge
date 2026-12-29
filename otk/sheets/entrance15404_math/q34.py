"""ข้อ 34 — AB = (4, −6) and AC = (6, 4) are equal and at right angles, the area is 26 and AE = (5, −1). With the Y axis AB makes cos⁻¹(3√13/13); 2√13/13 belongs to the X axis.

``check`` measures from the coordinates."""
from math import atan2, cos, dist, hypot, sqrt

PARAMS = {'axis': 'Y'}
ANSWER = '4'
VARIANTS = [{'axis': 'X'}]


def solve(axis='Y'):
    return '4' if axis == 'Y' else 'ไม่มี'


def check(axis='Y'):
    A, B, C = (-1, 2), (3, -4), (5, 6)
    p, q, r = dist(A, B), dist(A, C), dist(B, C)
    h = (p + q + r) / 2
    turn = atan2(-6, 4)
    c = abs(cos(turn)) if axis == 'X' else abs(cos(turn - atan2(1, 0)))
    e = (4 + 1, 1 - 2)
    t = (abs(p * p + q * q - r * r) < 1e-9, abs(p - q) < 1e-9, abs(sqrt(h * (h - p) * (h - q) * (h - r)) - 26) < 1e-9,
         abs(c - 2 * sqrt(13) / 13) < 1e-9, abs(e[0] / hypot(*e) - 5 / sqrt(26)) + abs(e[1] / hypot(*e) + 1 / sqrt(26)) < 1e-9)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v) or 'ไม่มี'
