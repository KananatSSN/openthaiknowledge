"""ข้อ 15 — The left side is 3/2 − (cos 40° + cos 80° + cos 160°)/2 = 3/2, so sin A = √3/2 and A = 60.

``check`` bisects for A; k is the factor 2 on the right."""
from math import asin, degrees, radians, sin, sqrt

PARAMS = {'k': 2}
ANSWER = 60
VARIANTS = [{'k': 3}]


def solve(k=2):
    return degrees(asin(sqrt(3 / (2 * k))))


def check(k=2):
    left = sum(sin(radians(d)) ** 2 for d in (20, 40, 80))
    lo, hi = 0.0, 90.0
    for _ in range(100):
        A = (lo + hi) / 2
        lo, hi = (A, hi) if k * sin(radians(A)) ** 2 < left else (lo, A)
    return round(lo, 7)
