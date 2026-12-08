"""ข้อ 7 — จุดตัดของ x² + y² = k y กับ x² + y² = R²: y = R²/k = 2, x = ±√(R² − y²) = ±2√3 (k = 8, R² = 16).

The answer is ((−2√3, 2), (2√3, 2)). ``check`` bisects the difference of the two circles along
the circle of radius R, on each side.
"""

import math

PARAMS = {"k": 8.0, "R2": 16.0}
ANSWER = ((-2 * math.sqrt(3), 2.0), (2 * math.sqrt(3), 2.0))
VARIANTS = [{"k": 10.0}, {"R2": 9.0}, {"k": 6.0, "R2": 4.0}]
TOL = 1e-9


def solve(k=8.0, R2=16.0):
    y = R2 / k
    x = math.sqrt(R2 - y * y)
    return ((-x, y), (x, y))


def check(k=8.0, R2=16.0):
    r = math.sqrt(R2)

    def g(t):  # on the circle of radius r, how far inside the other circle
        return r * r - k * r * math.sin(t)

    out = []
    for lo, hi in ((math.pi / 2, math.pi), (0.0, math.pi / 2)):
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (lo, mid) if g(lo) * g(mid) <= 0 else (mid, hi)
        t = (lo + hi) / 2
        out.append((r * math.cos(t), r * math.sin(t)))
    return tuple(out)
