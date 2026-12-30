"""ข้อ 8 — ∠NHG = 135° − 60° = 75° and ∠HNG = 52.5°.

``check`` measures the angle with coordinates; n is the number of sides 8."""
from fractions import Fraction
from cmath import phase, pi, rect
from math import degrees

PARAMS = {'n': 8}
ANSWER = 225
TOL = 1e-06
VARIANTS = [{'n': 12}]


def solve(n=8):
    inner = 180 - Fraction(360, n)
    return 2 * (60 + (180 - (inner - 60)) / 2)


def check(n=8):
    p = [rect(1, 2 * pi * k / n) for k in range(n)]
    A, H, G = p[0], p[1], p[2]
    N = min((A + (H - A) * rect(1, s * pi / 3) for s in (1, -1)), key=abs)
    return round(2 * abs(degrees(phase((A - N) / (G - N)))), 6)

