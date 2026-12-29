"""ข้อ 31 — f(5) = f(−1) = π/4, and g⁻¹ is sin(π/4 − A) = (2/√5 − 1/√5)/√2.

``check`` solves g(x) = f(5) by halving."""
from math import acos, asin, cos, pi, sin, sqrt

PARAMS = {'x': 5}
ANSWER = 0.31622776601683794
VARIANTS = [{'x': 7}, {'x': 0}]


def solve(x=5):
    while x > 3:
        x -= 6
    t = pi * (x + 7) / 24
    return sin(t) * 2 / sqrt(5) - cos(t) / sqrt(5)


def check(x=5):
    x = (x + 3) % 6 - 3
    x, A = 3 if x == -3 else x, acos(2 / sqrt(5))
    goal, lo, hi = pi * (x + 7) / 24, -1.0, 1.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if A + asin(m) < goal else (lo, m)
    return lo
