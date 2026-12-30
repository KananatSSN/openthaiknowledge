"""ข้อ 18 — The star has 2 · 3 · 5 and each of the three petals 2 · 5.

``check`` cuts the half circles with coordinates; p is the number of petals."""
from fractions import Fraction
from cmath import phase, pi, rect
from math import degrees

PARAMS = {'p': 3}
ANSWER = 60
TOL = 1e-06
VARIANTS = [{'p': 6}]


def solve(p=3):
    arc = Fraction(2 * 3 * 5, 6)                 # every half circle is cut into three equal arcs
    return 6 * arc + 2 * p * arc


def check(p=3):
    # neighbouring half circles on the sides OA and OB with the angle 120°
    O_, A = 0, 10
    B = rect(10, 2 * pi / 3)
    m1, m2 = (O_ + A) / 2, (O_ + B) / 2
    X = O_ + 2 * (m1 + m2) / 2                   # the mirror image of the corner in the line of the centres
    corner = degrees(abs(phase((X - m1) / (O_ - m1))))
    middle = 180 - 2 * corner
    length = lambda t: t / 180 * 3 * 5
    return round(6 * length(middle) + 2 * p * length(corner), 6)

