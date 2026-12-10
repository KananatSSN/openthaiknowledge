"""ข้อ 19 (digest 25) — f = (x² + 3y²)e^{kx + 3y} (k = 2): ∂f/∂x = e^{kx + 3y}(2x + k(x² + 3y²)) = e^{2x + 3y}(2x² + 2x + 6y²).

The answer is the value at (x, y) = (0.5, −0.2), (−1, 0.3). ``check`` differences f in x numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 2.0}
PTS = ((0.5, -0.2), (-1.0, 0.3))
VARIANTS = [{"k": 0.0}, {"k": 1.0}, {"k": -1.0}]
TOL = 1e-7


def solve(k=2.0):
    return tuple(math.exp(k * x + 3 * y) * (2 * x + k * (x * x + 3 * y * y)) for x, y in PTS)


def check(k=2.0):
    def f(x, y):
        return (x * x + 3 * y * y) * math.exp(k * x + 3 * y)

    return tuple(deriv(lambda s: f(s, y), x) for x, y in PTS)


ANSWER = solve()
