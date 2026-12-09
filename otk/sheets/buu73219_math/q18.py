"""ข้อ 18 — (f⁻¹)′(1) for f = (2x + 1)/(3x − 2): f(x) = 1 at x = 3; f′(x) = −7/(3x − 2)², f′(3) = −1/7, so (f⁻¹)′(1) = −7.

The answer is −7. ``check`` inverts f by bisection on (1, 100) (where f decreases) and differences.
"""

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"y0": 1.0}
ANSWER = -7.0
VARIANTS = [{"y0": 2.0}, {"y0": 0.8}, {"y0": 3.0}]
TOL = 1e-6


def solve(y0=1.0):
    x = (2 * y0 + 1) / (3 * y0 - 2)          # the inverse of f is the same Möbius form
    return (3 * x - 2) ** 2 / -7


def check(y0=1.0):
    def f(x):
        return (2 * x + 1) / (3 * x - 2)

    def inverse(y):
        lo, hi = 2 / 3 + 1e-9, 1000.0
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) > y else (lo, mid)
        return (lo + hi) / 2

    return deriv(inverse, y0, 1e-4)
