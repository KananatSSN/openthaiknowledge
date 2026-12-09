"""ข้อ 17 (digest 20) — (2xy − 3x²)dx + (x² − 2y + 1)dy = 0 is exact (M_y = 2x = N_x): F = x²y − x³ − y² + y = C.

The answer is the solution through (1, y₀) (y₀ = 0, so C = −1) at x = 1.2, 1.4: the root of y² − (x² + 1)y + x³ + C = 0 on the
branch through (1, y₀). ``check`` integrates dy/dx = −M/N by RK4.
"""

import math

from otk.sheets._shared.calculus import trajectory

PARAMS = {"y0": 0.0}
XS = (1.2, 1.4)
VARIANTS = [{"y0": 0.1}, {"y0": -1.0}, {"y0": -0.5}]
TOL = 1e-8


def solve(y0=0.0):
    C = y0 - 1 - y0 * y0 + y0                                # F(1, y₀) = y₀ − 1 − y₀² + y₀
    sign = -1 if y0 < 1 else 1                                # y₀ < (1 + 1)/2 lies on the lower root at x = 1
    out = []
    for x in XS:
        b = x * x + 1
        out.append((b + sign * math.sqrt(b * b - 4 * (x ** 3 + C))) / 2)
    return tuple(out)


def check(y0=0.0):
    return tuple(trajectory(lambda x, s: [-(2 * x * s[0] - 3 * x * x) / (x * x - 2 * s[0] + 1)], 1.0, [y0], XS, 2000))


ANSWER = solve()
