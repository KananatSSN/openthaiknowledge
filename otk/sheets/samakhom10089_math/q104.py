"""ข้อ 104 — The squared distance is y² − 9y + 35 for y ≥ −10, least at y = 9/2: √59/2.

``check`` minimises over x; k is the 10 in the parabola."""
from math import hypot, sqrt

PARAMS = {'k': 10}
ANSWER = 59 ** 0.5 / 2
VARIANTS = [{'k': 4}]


def solve(k=10):
    # (y + k) + (y − 5)²
    return sqrt(k + 25 - 81 / 4)


def check(k=10):
    def f(x):
        return hypot(x, x * x - k - 5)
    x = min((i / 1000 for i in range(0, 10001)), key=f)
    lo, hi = x - 0.001, x + 0.001
    for _ in range(100):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if f(a) < f(b) else (a, hi)
    return f(lo)
