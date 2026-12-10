"""ข้อ 8 — lim_{x→0} (1 − cos ax)/tan(bx) (a = 2, b = 4): ≈ (a²x²/2)/(bx) → 0. ``check`` evaluates near 0."""

import math

PARAMS = {"a": 2.0, "b": 4.0}
ANSWER = 0.0
VARIANTS = [{"a": 3.0}, {"b": 1.0}, {"a": 5.0, "b": 2.0}]
TOL = 1e-6


def solve(a=2.0, b=4.0):
    return 0.0


def check(a=2.0, b=4.0):
    return round(max(abs((1 - math.cos(a * x)) / math.tan(b * x)) for x in (1e-7, -1e-7)), 6)
