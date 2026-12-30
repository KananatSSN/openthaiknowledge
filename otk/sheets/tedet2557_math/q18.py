"""ข้อ 18 — a + b = 90, so a = 72 and x = 72 − 45.

``check`` turns a square until the ratio fits; k is the 4."""
from fractions import Fraction
from cmath import phase, rect
from math import degrees, radians

PARAMS = {'k': 4}
ANSWER = 27
VARIANTS = [{'k': 2}]


def solve(k=4):
    return Fraction(90 * k, k + 1) - 45


def check(k=4):
    low, high = 45.0, 90.0
    for _ in range(100):
        a = (low + high) / 2
        B = rect(1, radians(180 + a))               # A = 0 on the upper line
        D = B * 1j
        C = B + D
        b = 180 - degrees(phase(B - C))
        low, high = (a, high) if a < k * b else (low, a)
    return round(degrees(phase(D - B)), 6)

