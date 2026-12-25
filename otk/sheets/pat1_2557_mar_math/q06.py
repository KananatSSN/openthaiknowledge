"""ข้อ 6 — f(x) = 2(x + 1) + 2/(x + 1), so the range is (−∞, −4] ∪ [4, ∞), inside x² + x − 12 ≥ 0 (x ≤ −4 or x ≥ 3).

The numerator is 2x² + 4x + c. The answer is the two ends of the gap. ``check`` finds the top of the left branch and the
bottom of the right one by search."""
import math

PARAMS = {'c': 4}
ANSWER = (-4, 4)
TOL = 1e-7
VARIANTS = [{'c': 10}, {'c': 3}, {'c': 34}]


def solve(c):
    r = 2 * math.sqrt(2 * (c - 2))
    return -r, r


def check(c):
    f = lambda x: (2 * x * x + 4 * x + c) / (x + 1)

    def best(side):
        lo, hi = 1e-3, 100.0                             # the distance from x = −1
        for _ in range(200):
            p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            lo, hi = (lo, q) if side * f(-1 + side * p) < side * f(-1 + side * q) else (p, hi)
        return f(-1 + side * lo)
    return best(-1), best(1)
