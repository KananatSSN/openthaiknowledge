"""ข้อ 26 — C = a/x + b x (a = 120, b = 600): C′ = −a/x² + b = 0 at x = √(a/b) = √5/5 ตร.นิ้ว.

The answer is √(a/b). ``check`` minimizes C by golden-section search.
"""

import math

PARAMS = {"a": 120.0, "b": 600.0}
ANSWER = math.sqrt(5) / 5
VARIANTS = [{"a": 600.0}, {"b": 30.0}, {"a": 50.0, "b": 2.0}]
TOL = 1e-7


def solve(a=120.0, b=600.0):
    return math.sqrt(a / b)


def check(a=120.0, b=600.0):
    lo, hi = 1e-6, 100.0
    g = (math.sqrt(5) - 1) / 2
    for _ in range(300):
        m1, m2 = hi - g * (hi - lo), lo + g * (hi - lo)
        lo, hi = (lo, m2) if a / m1 + b * m1 < a / m2 + b * m2 else (m1, hi)
    return (lo + hi) / 2
