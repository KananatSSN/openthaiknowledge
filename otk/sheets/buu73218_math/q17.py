"""ข้อ 17 — x = t³ + 1, y = t^{3/2} + 5: dy/dx = (3/2)t^{1/2}/(3t²) = t^{−3/2}/2, d²y/dx² = (−(3/4)t^{−5/2})/(3t²) = −1/(4t^{9/2}).

The answer is d²y/dx² at t = 1, 2. ``check`` writes y as a function of x (t = (x − 1)^{1/3}) and differentiates twice
numerically (buu73217 ``_num.deriv2``).
"""

from otk.sheets.buu73217_math._num import deriv2

PARAMS = {"c": 5.0}
TS = (1.0, 2.0)
ANSWER = tuple(-1 / (4 * t ** 4.5) for t in TS)
VARIANTS = [{"c": 0.0}, {"c": -3.0}, {"c": 1.0}]
TOL = 1e-6


def solve(c=5.0):
    """The constant c in y = t^{3/2} + c does not affect the derivatives."""
    return tuple(-1 / (4 * t ** 4.5) for t in TS)


def check(c=5.0):
    return tuple(deriv2(lambda x: (x - 1) ** 0.5 + c, t ** 3 + 1, 1e-3) for t in TS)
