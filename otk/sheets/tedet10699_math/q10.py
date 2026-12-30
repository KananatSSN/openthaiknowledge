"""ข้อ 10 — ∠COA = 60° and ∠BOC = 20°.

``check`` measures the angle with coordinates; t is the 80°."""
from fractions import Fraction
from cmath import phase, rect
from math import degrees, radians

PARAMS = {'t': 80}
ANSWER = 80
TOL = 1e-06
VARIANTS = [{'t': 90}]


def solve(t=80):
    return (180 - Fraction(t - 60)) / 2


def check(t=80):
    B, C = rect(1, radians(t)), rect(1, radians(60))
    return round(degrees(abs(phase((B - C) / (0 - C)))), 6)

