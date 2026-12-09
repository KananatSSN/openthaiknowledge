"""ข้อ 15 — (f⁻¹)′(−c) for f = (x + c)/(2x − 1) (c = 5): f(x) = −c at x = 0, f′(x) = −(2c + 1)/(2x − 1)², f′(0) = −11, so
(f⁻¹)′(−c) = −1/11.

The answer is −1/(2c + 1). ``check`` inverts f by bisection on (−0.4, 0.4) and differences.
"""

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"c": 5.0}
ANSWER = -1 / 11
VARIANTS = [{"c": 1.0}, {"c": 2.0}, {"c": 10.0}]
TOL = 1e-7


def solve(c=5.0):
    return -1 / (2 * c + 1)


def check(c=5.0):
    def f(x):
        return (x + c) / (2 * x - 1)

    def inverse(y):
        lo, hi = -0.4, 0.4                     # f is decreasing on x < 1/2
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) > y else (lo, mid)
        return (lo + hi) / 2

    return deriv(inverse, -c, 1e-3)
