"""ข้อ 30 — dy/dx = sin x/(2y + 1), y(0) = y₀ (y₀ = 2): separable, (2y + 1)dy = sin x dx, y² + y = −cos x + C with C = y₀² + y₀ + 1 = 7:
y² + y = 7 − cos x, y = (−1 + √(4C + 1 − 4cos x))/2.

The answer is y at x = 1, 2, 3. ``check`` integrates the equation with RK4.
"""

import math

from otk.sheets._shared.calculus import trajectory

PARAMS = {"y0": 2.0}
XS = (1.0, 2.0, 3.0)
VARIANTS = [{"y0": 1.0}, {"y0": 0.5}, {"y0": 4.0}]
TOL = 1e-8


def solve(y0=2.0):
    c = y0 * y0 + y0 + 1
    return tuple((-1 + math.sqrt(4 * c + 1 - 4 * math.cos(x))) / 2 for x in XS)


def check(y0=2.0):
    return tuple(trajectory(lambda x, s: [math.sin(x) / (2 * s[0] + 1)], 0.0, [y0], XS))


ANSWER = solve()
