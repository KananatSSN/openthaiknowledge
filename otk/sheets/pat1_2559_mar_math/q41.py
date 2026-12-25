"""ข้อ 41 — r₁ is |x − 1| ≤ |y − 2| and r₂ is (x − 1)² + y² ≤ 34 with y ≥ 0. The widest point has y = 2 + |x − 1|:
2t² + 4t − 30 = 0, t = 3. The domain is [−2, 4] and 4 + 16 = 20.

34 is ``R2`` and the 2 of y − 2 is c. ``check`` tests, for each x, the heights y that r₂ allows."""
import math

PARAMS = {'R2': 34, 'c': 2}
ANSWER = 20
TOL = 1e-6
VARIANTS = [{'R2': 58}, {'R2': 25, 'c': 1}, {'R2': 100}]


def solve(R2, c):
    t = max(c, (-c + math.sqrt(2 * R2 - c * c)) / 2)     # t ≤ c is always possible, with y = 0
    return (1 - t) ** 2 + (1 + t) ** 2


def check(R2, c):
    def reached(x):
        if (x - 1) ** 2 > R2:
            return False
        top = math.sqrt(R2 - (x - 1) ** 2)
        # x² − y² − 2x + 2cy ≤ c² − 1, as printed for c = 2
        return any(x * x - y * y - 2 * x + 2 * c * y <= c * c - 1 + 1e-12 for y in (top * k / 200 for k in range(201)))

    def edge(sign):
        lo, hi = 0.0, math.sqrt(R2) + 1
        for _ in range(60):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if reached(1 + sign * m) else (lo, m)
        return 1 + sign * lo
    return edge(-1) ** 2 + edge(1) ** 2
