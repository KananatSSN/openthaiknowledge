"""ข้อ 23 — cos θ = tan θ gives sin² θ + sin θ − 1 = 0, so sin θ = (√5 − 1)/2.

``check`` bisects for the angle."""
from math import acos, asin, cos, pi, sqrt, tan

PARAMS = {'k': 1}                               # k·OB = AC
ANSWER = '3'
VARIANTS = [{'k': 2}]
_v = (sqrt(5) - 1) / 2
_O = (None, None, asin(_v), acos(_v))           # the first two take (√5 + 1)/2, a number above 1


def solve(k=1):
    s = (-1 + sqrt(1 + 4 * k * k)) / (2 * k)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o is not None and abs(o - asin(s)) < 1e-9) or 'ไม่มี'


def check(k=1):
    lo, hi = 0.0, pi / 2 - 1e-9
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if k * cos(t) > tan(t) else (lo, t)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o is not None and abs(o - lo) < 1e-9) or 'ไม่มี'
