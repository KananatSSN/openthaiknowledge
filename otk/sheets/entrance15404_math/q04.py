"""ข้อ 4 — cos²(θ/2) = (1 − ½)/2 = ¼: ±½, and −½ is listed (θ = 240°).

``check`` tests every whole degree up to 720."""
from math import cos, radians, sqrt

PARAMS = {'c': -0.5}
ANSWER = '1'
VARIANTS = [{'c': 0.5}]
_O = (-1 / 2, -sqrt(3) / 2, sqrt(3) / 2, (sqrt(6) + sqrt(2)) / 4, (sqrt(6) - sqrt(2)) / 4)


def solve(c=-0.5):
    h = sqrt((1 + c) / 2)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if abs(abs(o) - h) < 1e-9)


def check(c=-0.5):
    v = [cos(radians(d / 2)) for d in range(720) if abs(cos(radians(d)) - c) < 1e-9]
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if any(abs(o - x) < 1e-9 for x in v))
