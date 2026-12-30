"""ข้อ 28 — a = ∠BDE, b = ∠EDF and c = ∠FDC make up ∠BDC.

``check`` measures the angles with coordinates; c is the angle DCB = 50°."""
from cmath import phase
from math import degrees, radians, tan

PARAMS = {'c': 50}
ANSWER = 90
TOL = 1e-06
VARIANTS = [{'c': 60}]


def solve(c=50):
    return 180 - 40 - c


def check(c=50):
    B, E, F = 0, 1, 2                            # and C = 3
    # D from the two angles at the side BC
    h = 3 / (1 / tan(radians(40)) + 1 / tan(radians(c)))
    D = complex(h / tan(radians(40)), h)
    A = D - 1
    angle = lambda p, v, q: degrees(abs(phase((p - v) / (q - v))))
    return round(angle(A, B, D) + angle(A, E, D) + angle(A, F, D), 6)

