"""ข้อ 28 — Angles 56°, 60° and 64° at E.

``check`` uses coordinates; t is the 68°."""
from fractions import Fraction
from cmath import exp, phase
from math import degrees, radians

PARAMS = {'t': 68}
ANSWER = 64
VARIANTS = [{'t': 70}]


def solve(t=68):
    at_e = 180 - Fraction(180 - t, 2) - 60
    return at_e


def check(t=68):
    # B = 0 and C = 1; D is the second point of the line AE on the circle around C
    a, e = exp(1j * radians(60 + t)), exp(1j * radians(60))
    way = (e - a) / abs(e - a)
    d = e + 2 * ((1 - e) * way.conjugate()).real * way
    return round(abs(degrees(phase((a - d) / (1 - d)))), 6)

