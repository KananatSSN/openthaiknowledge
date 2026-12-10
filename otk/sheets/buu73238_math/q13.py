"""ข้อ 13 — ∬_R y dA, R between x = y² and x = 2y − y² (meeting at y = 0, 1): ∫₀¹ y(2y − 2y²)dy = 2/3 − 1/2 = 1/6.

The answer is 1/6. ``check`` integrates in the other order (x outside), the curves' branches y = √x and y = 1 ± √(1 − x), with
x = h² sin²u to smooth the square roots.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": 2.0}
ANSWER = 1 / 6
VARIANTS = [{"c": 4.0}, {"c": 3.0}, {"c": 1.0}]
TOL = 1e-9


def solve(c=2.0):
    """x = c y − y² against x = y² meet at y = c/2; ∫₀^{c/2} y(c y − 2y²)dy."""
    h = c / 2
    return c * h ** 3 / 3 - h ** 4 / 2


def check(c=2.0):
    h = c / 2
    # x = y² gives y = √x; x = c y − y² gives y = h ± √(h² − x); the region is y² ≤ x ≤ c y − y²
    def slice_(x):
        top = h + math.sqrt(max(h * h - x, 0.0))
        low = h - math.sqrt(max(h * h - x, 0.0))
        lo = math.sqrt(x)
        a, b = max(low, 0.0), min(lo, top)
        return (b * b - a * a) / 2 if b > a else 0.0

    return gauss(lambda u: slice_(h * h * math.sin(u) ** 2) * 2 * h * h * math.sin(u) * math.cos(u), 0.0, math.pi / 2, 200)
