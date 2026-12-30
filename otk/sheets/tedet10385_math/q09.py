"""ข้อ 9 — ∠CBE = 15°, so a = 180 − 45 − 75 = 60 and b = 15.

``check`` measures the angles with coordinates; t is the angle 60° of the triangle at C and m the factor −1 of b."""
from fractions import Fraction
from cmath import phase, rect
from math import degrees, radians

PARAMS = {'t': 60, 'm': -1}
ANSWER = 45
VARIANTS = [{'t': 50, 'm': 1}]


def solve(t=60, m=-1):
    b = Fraction(180 - 90 - t, 2)
    return 180 - 45 - (90 - b) + m * b


def check(t=60, m=-1):
    A, B, C = 1j, 0j, 1 + 0j
    E = C + rect(1, radians(90 - t))
    angle = lambda u, v: abs(degrees(phase(u / v)))
    a = angle(A - C, B - E)
    b = angle(B - E, C - E)
    return round(a + m * b, 9)

