"""ข้อ 19 — with c = cosec θ: 9c² − 18c + 5 = 0 gives c = 5/3 (1/3 is too small), a 3-4-5 angle.

``check`` finds θ by halving."""
from math import cos, pi, sin, sqrt, tan

PARAMS = {'k': 14}
ANSWER = 2.15
VARIANTS = [{'k': 9}, {'k': 1}]


def solve(k=14):
    c = 1 + sqrt(1 + (9 - k) / 9)
    s = 1 / c
    return s + sqrt(1 - s * s) + s / sqrt(1 - s * s)


def check(k=14):
    lo, hi = 1e-6, pi / 2
    for _ in range(200):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if 9 / tan(t) ** 2 - 18 / sin(t) + k > 0 else (lo, t)
    return sin(lo) + cos(lo) + tan(lo)
