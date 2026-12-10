"""ข้อ 21 (digest 28) — w = 5v + 3 tan u, u = 2 − 4xe^{3y}, v = 2x³ − 3y⁴: ∂w/∂y = −60y³ − 36xe^{3y}sec²u.

The answer is the value at (x, y) = (0.3, −0.2), (0.05, 0), (−0.2, 0.1). ``check`` differences w(u(x, y), v(x, y)) numerically.
The parameter c scales v (c = 5 as printed).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"c": 5.0}
PTS = ((0.3, -0.2), (0.05, 0.0), (-0.2, 0.1))
VARIANTS = [{"c": 0.0}, {"c": 1.0}, {"c": -2.0}]
TOL = 1e-7


def solve(c=5.0):
    return tuple(-12 * c * y ** 3 - 36 * x * math.exp(3 * y) / math.cos(2 - 4 * x * math.exp(3 * y)) ** 2 for x, y in PTS)


def check(c=5.0):
    def w(x, y):
        u = 2 - 4 * x * math.exp(3 * y)
        v = 2 * x ** 3 - 3 * y ** 4
        return c * v + 3 * math.tan(u)

    return tuple(deriv(lambda s: w(x, s), y) for x, y in PTS)


ANSWER = solve()
