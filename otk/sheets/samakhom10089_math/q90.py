"""ข้อ 90 — x ≤ −1: x² − 1 = 2, x = −√3; −1 < x < 1: 1 − x² = −2x, x = 1 − √2; x ≥ 1: x² = −1, none.

``check`` scans the whole line; k is the 1 in x² − 1 and in both absolute values."""
from math import sqrt

PARAMS = {'k': 1}
ANSWER = (-sqrt(3), 1 - sqrt(2))
VARIANTS = [{'k': 2}]


def solve(k=1):
    # x² − k² = 2k and k² − x² = −2x
    return -sqrt(k * k + 2 * k), 1 - sqrt(1 + k * k)


def check(k=1):
    def f(x):
        return abs(x * x - k * k) - abs(x - k) + abs(x + k)
    xs, roots = [i / 100 + 0.003 for i in range(-1000, 1000)], []
    for lo, hi in zip(xs, xs[1:]):
        if f(lo) * f(hi) < 0:
            up = f(hi) > 0
            for _ in range(60):
                x = (lo + hi) / 2
                lo, hi = (x, hi) if (f(x) < 0) == up else (lo, x)
            roots.append(lo)
    return tuple(roots)
