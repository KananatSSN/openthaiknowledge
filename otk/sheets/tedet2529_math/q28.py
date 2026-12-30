"""ข้อ 28 — 3/4 of 96.

``check`` uses the coordinates of the corners; s is the 96 cm²."""
from fractions import Fraction
from cmath import pi, rect

PARAMS = {'s': 96}
ANSWER = 72
TOL = 1e-06
VARIANTS = [{'s': 60}]


def solve(s=96):
    return Fraction(3, 4) * s


def check(s=96):
    P = [rect(1, pi * k / 3) for k in range(6)]
    M = [(P[k] + P[(k + 1) % 6]) / 2 for k in range(6)]
    area = lambda Q: sum((Q[k - 1].conjugate() * Q[k]).imag for k in range(6)) / 2
    return round(s * area(M) / area(P), 6)

