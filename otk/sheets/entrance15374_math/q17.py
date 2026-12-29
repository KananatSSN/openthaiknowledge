"""ข้อ 17 — sin x (1/cos x + 2) = 0: x = 0, π, 2π or cos x = −1/2 (2π/3, 4π/3); the sum is 5π.

The answer is in units of π. ``check`` tests every multiple of 1/360 of a turn."""
from math import acos, cos, pi, sin

PARAMS = {'k': 2, 'open_end': False}
ANSWER = 5
VARIANTS = [{'open_end': True}, {'k': 0.5}]


def solve(k=2, open_end=False):
    roots = [0, 1] + ([] if open_end else [2])
    if k >= 1:
        t = acos(-1 / k) / pi
        roots += [t, 2 - t] if k > 1 else []
    return sum(roots)


def check(k=2, open_end=False):
    total = 0
    for d in range(0, 360 if open_end else 361):
        x = d * pi / 180
        if d % 180 != 90 and abs(sin(x) + k * sin(x) * cos(x)) < 1e-12:
            total += d
    return total / 180
