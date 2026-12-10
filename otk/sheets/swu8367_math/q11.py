"""ข้อ 11 — each leaf is two quarter circles of radius 7 less their 7 × 7 square: 49(π/2 − 1) = 28 with π = 22/7; four leaves are 112.

The answer is the shaded area. ``check`` counts grid points in one leaf and rescales π to 22/7."""

from fractions import Fraction

PARAMS = {'s': 14, 'leaves': 4}
ANSWER = 112
VARIANTS = [{'s': 28}, {'leaves': 2}, {'s': 7, 'leaves': 4}]


def solve(s=14, leaves=4):
    r = Fraction(s, 2)
    v = leaves * (2 * Fraction(22, 7) * r * r / 4 - r * r)
    return int(v) if v.denominator == 1 else float(v)


def check(s=14, leaves=4):
    import math
    import numpy as np
    r = s / 2
    g = np.linspace(0, r, 1501)
    X, Y = np.meshgrid(g, g)
    leaf = (X ** 2 + Y ** 2 <= r * r) & ((X - r) ** 2 + (Y - r) ** 2 <= r * r)
    area = leaf.mean() * r * r
    exact_pi = (area / (r * r) + 1) * 2                   # leaf = r²(π/2 − 1)
    v = leaves * r * r * ((22 / 7) / 2 - 1) * (exact_pi / math.pi)
    return int(round(v))
