"""ข้อ 4.3 — f(x) = eˣ − e⁻ˣ = 2 sinh x: f(x) = y gives cosh x = √(1 + y²/4), so (f⁻¹)′(y) = 1/(2 cosh x) = 1/√(y² + 4); at y = 3/2, 2/5.

The answer is (f⁻¹)′(y) at y = 3/2. ``check`` inverts f by bisection and differentiates the inverse by a central difference.
"""

import math

PARAMS = {"y": 1.5}
ANSWER = 0.4
VARIANTS = [{"y": 0.0}, {"y": 4.0}, {"y": -2.0}]
TOL = 1e-6


def solve(y=1.5):
    return 1 / math.sqrt(y * y + 4)


def check(y=1.5):
    def inv(v):
        lo, hi = -50.0, 50.0
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if math.exp(mid) - math.exp(-mid) < v else (lo, mid)
        return (lo + hi) / 2

    h = 1e-5
    return (inv(y + h) - inv(y - h)) / (2 * h)
