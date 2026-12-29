"""ข้อ 25 — bc = 1800 and b² + c² − bc = 2700: b + c = 90, so the sides are 30 and 60.

``check`` bisects for the smallest angle in the circle of radius 30."""
from math import pi, sin, sqrt

PARAMS = {'k': 450}                             # the area is k√3
ANSWER = 30
VARIANTS = [{'k': 600}]


def solve(k=450):
    return (sqrt(2700 + 12 * k) - sqrt(2700 - 4 * k)) / 2


def check(k=450):
    R = 30 * sqrt(3) / (2 * sin(pi / 3))
    lo, hi = 0.0, pi / 3
    for _ in range(100):
        b = (lo + hi) / 2
        area = 2 * R * R * sin(pi / 3) * sin(b) * sin(2 * pi / 3 - b)
        lo, hi = (b, hi) if area < k * sqrt(3) else (lo, b)
    return 2 * R * sin(lo)
