"""ข้อ 25 — 40 + 2 · (7.5 + 10).

``check`` measures the parts with coordinates; s is the side 10 cm."""
from fractions import Fraction
from cmath import phase
from math import degrees

PARAMS = {'s': 10}
ANSWER = 75
TOL = 1e-06
VARIANTS = [{'s': 20}]


def solve(s=10):
    arc = Fraction(2 * 3 * s, 8)
    return 4 * s + 2 * (arc + s)


def check(s=10):
    A, B, C = complex(0, s), complex(s, s), complex(s, 0)
    mid = (A + C) / 2
    E = C + (A - C) / abs(A - C) * s
    arc = degrees(abs(phase((B - C) / (E - C)))) / 180 * 3 * s
    white = arc + abs(E - mid) + abs(B - mid)
    return round(4 * s + 2 * white, 6)

