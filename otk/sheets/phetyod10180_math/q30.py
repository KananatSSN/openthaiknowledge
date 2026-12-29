"""ข้อ 30 — (1 + t)/(1 − t) = 7/3 with t = tan A tan B gives t = 2/5, tan A = 1/5: (11/5)/(3/5) = 11/3.

``check`` bisects for the angle A."""
from math import atan, cos, tan

PARAMS = {'ratio': 7 / 3}
ANSWER = 11 / 3
VARIANTS = [{'ratio': 3}]


def solve(ratio=7 / 3):
    t = (ratio - 1) / (ratio + 1)
    return (t / 2 + 2) / (1 - t)


def check(ratio=7 / 3):
    B = atan(2)
    lo, hi = 0.0, atan(0.5) - 1e-9
    for _ in range(100):
        A = (lo + hi) / 2
        lo, hi = (A, hi) if cos(A - B) / cos(A + B) < ratio else (lo, A)
    return tan(lo + B)
