"""ข้อ 29 — θ₁ + θ₂ = arcsin(a/2b) + π/2 = 2π/3 (a = b = 1).

``check`` scans first-quadrant angles where 2b sin θ ≥ a.
"""

import math

PARAMS = {"a": 1.0, "b": 1.0}
ANSWER = 2 * math.pi / 3
VARIANTS = [{"b": 2.0}, {"a": math.sqrt(2)}, {"a": 1.5, "b": 1.0}]
TOL = 1e-5


def solve(a=1.0, b=1.0):
    return math.asin(a / (2 * b)) + math.pi / 2


def check(a=1.0, b=1.0):
    n = 400000
    ts = [math.pi / 2 * k / n for k in range(n + 1)]
    inside = [t for t in ts if 2 * b * math.sin(t) >= a]
    return min(inside) + max(inside)
