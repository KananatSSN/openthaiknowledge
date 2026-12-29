"""ข้อ 38 — 3s² + s − 2 = 0 gives s = 2/3 or −1, and −1 makes cos θ = 0.

``check`` looks for sign changes of the difference on both sides of the circle."""
from fractions import Fraction as F
from math import cos, pi, sin, tan

PARAMS = {'k': 2}                               # k cos 2θ/cos θ
ANSWER = F(2, 3)
TOL = 1e-8
VARIANTS = [{'k': 3}, {'k': 5}]


def solve(k=2):
    # (2k − 1)s² + s − k = 0, and cos θ ≠ 0 keeps |s| below 1
    r = (1 + 4 * k * (2 * k - 1)) ** 0.5
    return sum(s for s in ((r - 1) / (4 * k - 2), (-r - 1) / (4 * k - 2)) if abs(s) < 1)


def check(k=2):
    def f(t):
        return tan(t) * (1 - sin(t)) - k * cos(2 * t) / cos(t)
    found = []
    n = 2003
    for i in range(1, n - 1):
        lo, hi = -pi / 2 + pi * i / n, -pi / 2 + pi * (i + 1) / n
        if f(lo) * f(hi) < 0:
            up = f(hi) > 0
            for _ in range(100):
                m = (lo + hi) / 2
                if (f(m) > 0) == up:
                    hi = m
                else:
                    lo = m
            if abs(f(lo)) < 1e-6:
                found.append(sin(lo))
    return sum(found)
