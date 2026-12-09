"""ข้อ 22 — (25.02)^{3/2} by the differential: f(x) = x^{3/2}, f(25) = 125, f′(25) = (3/2)·5 = 7.5, so f(25 + dx) ≈ 125 + 7.5·dx = 125.15
(dx = 0.02).

The answer is the estimate. ``check`` uses a numeric f′(25).
"""

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"dx": 0.02}
ANSWER = 125.15
VARIANTS = [{"dx": 0.1}, {"dx": -0.04}, {"dx": 0.5}]
TOL = 1e-9


def solve(dx=0.02):
    return 125 + 1.5 * 5 * dx


def check(dx=0.02):
    return 25 ** 1.5 + deriv(lambda x: x ** 1.5, 25.0) * dx
