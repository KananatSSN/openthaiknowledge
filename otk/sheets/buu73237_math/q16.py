"""ข้อ 12 (digest 16) — พื้นที่ภายใน r = a + a cos θ (a = 2) ในจตุภาคที่ 2: ½∫_{π/2}^{π}a²(1 + cos θ)²dθ = (a²/2)(3π/4 − 2) = 3π/2 − 4.

The answer is 3π/2 − 4. ``check`` locates the quadrant's start (cos θ = 0) by bisection and integrates ½r² by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 2.0}
ANSWER = 1.5 * math.pi - 4
VARIANTS = [{"a": 1.0}, {"a": 3.0}, {"a": 0.5}]
TOL = 1e-9


def solve(a=2.0):
    return a * a / 2 * (3 * math.pi / 4 - 2)


def check(a=2.0):
    # the second-quadrant part: points with x ≤ 0 ≤ y, i.e. θ where cos θ ≤ 0 ≤ sin θ for r ≥ 0
    lo, hi = 0.0, math.pi
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if math.cos(mid) > 0 else (lo, mid)
    start = (lo + hi) / 2
    return gauss(lambda t: 0.5 * (a * (1 + math.cos(t))) ** 2, start, math.pi, 64)
