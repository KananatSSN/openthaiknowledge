"""ข้อ 1.14 — the square (196) less a half circle and two quarter circles of radius 7, i.e. one whole circle (154): 42.

The answer is the shaded area with π = 22/7. ``check`` counts grid points with numpy and rescales π."""

from fractions import Fraction

PARAMS = {'s': 14}
ANSWER = 42
VARIANTS = [{'s': 28}, {'s': 42}, {'s': 56}]


def solve(s=14):
    v = s * s - Fraction(22, 7) * Fraction(s, 2) ** 2
    return int(v) if v.denominator == 1 else float(v)


def check(s=14):
    import math
    import numpy as np
    r = s / 2
    g = np.linspace(0, s, 1601)
    X, Y = np.meshgrid(g, g)                                  # A (0, 0), D (s, 0), B (0, s), C (s, s)
    removed = ((X - r) ** 2 + Y ** 2 <= r * r) | (X ** 2 + (Y - s) ** 2 <= r * r) | ((X - s) ** 2 + (Y - s) ** 2 <= r * r)
    circle_true = removed.mean() * s * s
    v = s * s - circle_true * (22 / 7) / math.pi
    return int(round(v))
