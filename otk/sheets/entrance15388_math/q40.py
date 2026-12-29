"""ข้อ 40 — sin² β = 1/5 and sin² α = 4/5, so the angles add to 90°.

``check`` finds β by halving."""
from math import asin, cos, sin

PARAMS = {'k': 2}                               # sin α = k sin β
ANSWER = 1
VARIANTS = [{'k': 3}, {'k': 4}]


def solve(k=2):
    t = 4 / (6 * k * k - 4)
    s = k * k * t
    return (s * (1 - t)) ** 0.5 + (t * (1 - s)) ** 0.5


def check(k=2):
    lo, hi = 0.0, asin(1 / k)
    for _ in range(100):
        b = (lo + hi) / 2
        a = asin(k * sin(b))
        lo, hi = (b, hi) if 3 * cos(2 * a) - 2 * cos(2 * b) > -3 else (lo, b)
    return sin(asin(k * sin(lo)) + lo)
