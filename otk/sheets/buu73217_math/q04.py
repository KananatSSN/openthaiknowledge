"""ข้อ 4 — lim_{x→x₀} f, f = e^{2x} (x ≤ 3), x (3 < x < 3.1), 0 (x ≥ 3.1), x₀ = 3.001: near x₀ only the middle piece applies,
so the limit is x₀ = 3.001.

The answer is x₀. ``check`` evaluates f on both sides of x₀.
"""

import math

PARAMS = {"x0": 3.001}
ANSWER = 3.001
VARIANTS = [{"x0": 3.05}, {"x0": 2.5}, {"x0": 4.0}]
TOL = 1e-8


def _f(x):
    return math.exp(2 * x) if x <= 3 else (x if x < 3.1 else 0.0)


def solve(x0=3.001):
    return math.exp(2 * x0) if x0 < 3 else (x0 if 3 < x0 < 3.1 else 0.0)


def check(x0=3.001):
    left, right = _f(x0 - 1e-9), _f(x0 + 1e-9)
    return (left + right) / 2 if abs(left - right) < 1e-6 * max(1.0, abs(left)) else None
