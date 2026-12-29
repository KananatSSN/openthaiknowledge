"""ข้อ 47 — 3,800 is z = 2 in both years: 0.5 − 0.4773 = 0.0227.

``check`` uses the normal curve itself."""
from math import erf, sqrt

PARAMS = {'cut': 3800}
ANSWER = '3'
VARIANTS = [{'cut': 3400}]


def solve(cut=3800):
    a, b = (cut - 3000) / 400, (cut - 3200) / 300
    return '4' if a != b else '3' if a == 2 else None


def check(cut=3800):
    p, q = ((1 - erf((cut - m) / s / sqrt(2))) / 2 for m, s in ((3000, 400), (3200, 300)))
    if abs(p - q) > 1e-9:
        return '4'
    return next(str(i) for i, v in enumerate((0.9773, 0.4773, 0.0227), 1) if abs(v - p) < 2e-4)
