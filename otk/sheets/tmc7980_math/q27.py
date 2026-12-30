"""ข้อ 27 — EF is the difference of the sides, 3, so 2ab = 87² − 3² and the area is 3780.

``check`` finds the points of contact for the sides; d is the diagonal 87."""
from math import sqrt

PARAMS = {'d': 87}
ANSWER = 3780
VARIANTS = [{'d': 15}]


def solve(d=87):
    return (d * d - 9) // 2


def check(d=87):
    lo, hi = d / sqrt(2), float(d)
    for _ in range(200):
        a = (lo + hi) / 2                                   # a = AB, b = BC
        b = sqrt(max(0.0, d * d - a * a))
        e, f = (d + a - b) / 2, (d + b - a) / 2              # AE and AF along AC
        lo, hi = (a, hi) if e - f < 3 else (lo, a)
    return round(lo * sqrt(d * d - lo * lo), 6)
