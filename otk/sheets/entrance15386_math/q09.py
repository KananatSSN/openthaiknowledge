"""ข้อ 9 — 5 cos 2A = −3, and tan² A = (1 − cos 2A)/(1 + cos 2A) = 4.

``check`` finds A by halving in the printed equation."""
from math import cos, pi, sin, tan

PARAMS = {'k': -3}
ANSWER = 2
VARIANTS = [{'k': 3}, {'k': -4}]


def solve(k=-3):
    return ((5 - k) / (5 + k)) ** 0.5


def check(k=-3):
    lo, hi = 0.0, pi / 2
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if 5 * cos(3 * m) * cos(m) + 5 * sin(3 * m) * sin(m) > k else (lo, m)
    return tan(lo)
