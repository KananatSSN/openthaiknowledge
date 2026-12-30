"""ข้อ 23 — a = 45° − 11.25° = 33.75°.

``check`` halves the angles with directions; f is the factor 20."""
from fractions import Fraction
from cmath import phase
from math import degrees

PARAMS = {'f': 20}
ANSWER = 675
TOL = 1e-06
VARIANTS = [{'f': 8}]


def solve(f=20):
    k = Fraction(90, 2)
    n = k / 4
    return f * (k - n)


def check(f=20):
    half = lambda u, v: (u + v) / abs(u + v)     # the direction in the middle
    k = half(1, 1j)
    m = half(1, k)
    n = half(1, m)
    return round(f * degrees(phase(k / n)), 6)

