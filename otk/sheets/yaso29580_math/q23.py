"""ข้อ 1.23 — y = a(x + 5)(x − 3) has its vertex at x = −1 with y = −16a = 32, so a = −2 and a + b + c = y(1) = 24.

The answer is y(1) for roots r₁, r₂ and vertex height k. ``check`` expands and sums coefficients."""

from fractions import Fraction

PARAMS = {'r1': -5, 'r2': 3, 'k': 32}
ANSWER = 24
VARIANTS = [{'k': 16}, {'r1': -3}, {'r1': -1, 'r2': 7, 'k': 48}]
TOL = 1e-6


def solve(r1=-5, r2=3, k=32):
    h = Fraction(r1 + r2, 2)
    a = Fraction(k) / ((h - r1) * (h - r2))
    v = a * (1 - r1) * (1 - r2)
    return int(v) if v.denominator == 1 else float(v)


def check(r1=-5, r2=3, k=32):
    import numpy as np
    base = np.poly1d([1, -(r1 + r2), r1 * r2])
    xs = np.linspace(min(r1, r2), max(r1, r2), 200001)
    ext = base(xs).min()
    a = k / ext
    v = float(sum(a * base.coeffs))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
