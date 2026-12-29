"""ข้อ 22 — sin 3C = 2 sin C gives sin C = ½: 60°, 90°, 30°, so b = 2/√3, c = 1/√3 and the perimeter is 1 + √3.

``check`` bisects for the angle C."""
from math import asin, pi, sin, sqrt

PARAMS = {'k': 2}                               # b = kc
ANSWER = 1 + sqrt(3)
VARIANTS = [{'k': 2.5}]


def solve(k=2):
    c = asin(sqrt((3 - k) / 4))                 # 3 − 4 sin² C = k
    return 1 + (sin(3 * c) + sin(c)) / sin(4 * c)


def check(k=2):
    lo, hi = 1e-6, pi / 4 - 1e-9
    for _ in range(200):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if sin(3 * c) > k * sin(c) else (lo, c)
    A = pi - 4 * lo
    return 1 + (sin(3 * lo) + sin(lo)) / sin(A)
