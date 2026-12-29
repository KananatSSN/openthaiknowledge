"""ข้อ 15 — 2 cos θ = tan θ gives 2 sin² θ + sin θ − 2 = 0, so sin θ = (√17 − 1)/4.

``check`` bisects for the angle."""
from math import acos, asin, cos, pi, sqrt, tan

PARAMS = {'k': 2}                               # k·OB = AC
ANSWER = '4'
VARIANTS = [{'k': 1}]
_V = ((sqrt(17) + 1) / 4, (sqrt(17) - 1) / 4)
_O = (None, None, acos(_V[1]), asin(_V[1]))     # the first two take a number above 1


def solve(k=2):
    s = (-1 + sqrt(1 + 4 * k * k)) / (2 * k)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o is not None and _V[0] > 1 and abs(o - asin(s)) < 1e-9) or 'ไม่มี'


def check(k=2):
    lo, hi = 0.0, pi / 2 - 1e-9
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if k * cos(t) > tan(t) else (lo, t)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o is not None and abs(o - lo) < 1e-9) or 'ไม่มี'
