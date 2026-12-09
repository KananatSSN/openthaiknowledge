"""ข้อ 19 — (f⁻¹)′(0) for f = (x − a)/(x² + 2) (a = 1): f(a) = 0, f′(a) = 1/(a² + 2), so (f⁻¹)′(0) = a² + 2 = 3.

The answer is a² + 2. ``check`` inverts f near a by bisection (f increases there) and differences.
"""

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"a": 1.0}
ANSWER = 3.0
VARIANTS = [{"a": 0.0}, {"a": -1.0}, {"a": 0.5}]
TOL = 1e-6


def solve(a=1.0):
    return a * a + 2


def check(a=1.0):
    def f(x):
        return (x - a) / (x * x + 2)

    def inverse(y):
        lo, hi = a - 0.5, a + 0.5
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) < y else (lo, mid)
        return (lo + hi) / 2

    return deriv(inverse, 0.0, 1e-4)
