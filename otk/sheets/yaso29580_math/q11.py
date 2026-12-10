"""ข้อ 1.11 — 16 − 4m ≥ 0 gives the largest m = 4, so (m − 1)² = 9.

The answer is (m − 1)² for x² + bx + m. ``check`` scans m."""

from fractions import Fraction

PARAMS = {'b': 4}
ANSWER = 9
VARIANTS = [{'b': 6}, {'b': 2}, {'b': 10}]
TOL = 1e-9


def solve(b=4):
    v = (Fraction(b * b, 4) - 1) ** 2
    return int(v) if v.denominator == 1 else float(v)


def check(b=4):
    best = max(i / 100 for i in range(-10000, 10000) if b * b - 4 * (i / 100) >= -1e-12)
    v = (best - 1) ** 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
