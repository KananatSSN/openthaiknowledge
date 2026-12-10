"""ข้อ 39 — the roots of 3x² + ax − 12 = 0 multiply to −4, so x₂ = −4/(−6) = 2/3 and x₁ + x₂ = −16/3 = −5⅓ (option 1).

The answer is x₁ + x₂ for kx² + ax + c with known root r. ``check`` finds a and solves."""

from fractions import Fraction

PARAMS = {'k': 3, 'c': -12, 'r': -6}
ANSWER = -5.333333333333333
VARIANTS = [{'r': -4}, {'c': -24}, {'k': 2, 'c': -10, 'r': 5}]
TOL = 1e-9


def solve(k=3, c=-12, r=-6):
    x2 = Fraction(c, k) / r
    v = r + x2
    return int(v) if v.denominator == 1 else float(v)


def check(k=3, c=-12, r=-6):
    import numpy as np
    a = -(k * r * r + c) / r
    v = float(sum(np.roots([k, a, c]).real))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
