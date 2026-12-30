"""ข้อ 12 — OA = OB = 5√2: 1/2 · 50 · sin 120° = 25√3/2.

``check`` turns the point and uses the coordinates; c is the 5."""
from cmath import rect
from math import pi, sqrt

PARAMS = {'c': 5}
ANSWER = 21.650635094610966
TOL = 1e-09
VARIANTS = [{'c': 4}]


def solve(c=5):
    return c * c * sqrt(3) / 2


def check(c=5):
    a = complex(c, c)
    b = a * rect(1, -2 * pi / 3)
    return abs(a.real * b.imag - a.imag * b.real) / 2

