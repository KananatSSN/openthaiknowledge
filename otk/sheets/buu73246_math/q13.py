"""ข้อ 13 — dy/dx = 3x²/(3y² − 6), y(1) = y₀ (0): (3y² − 6)dy = 3x²dx, y³ − 6y = x³ + C, C = y₀³ − 6y₀ − 1 = −1.

The answer is C = −1. ``check`` integrates with RK4 and averages y³ − 6y − x³ along the solution.
"""

from otk.sheets._shared.calculus import sample, trajectory

PARAMS = {"y0": 0.0}
ANSWER = -1.0
VARIANTS = [{"y0": 0.5}, {"y0": -0.5}, {"y0": 3.0}]
TOL = 1e-7


def solve(y0=0.0):
    return y0 ** 3 - 6 * y0 - 1


def check(y0=0.0):
    xs = sample(1.0, 1.3)
    ys = trajectory(lambda x, s: [3 * x * x / (3 * s[0] ** 2 - 6)], 1.0, [y0], xs)
    vals = [y ** 3 - 6 * y - x ** 3 for x, y in zip(xs, ys)]
    return sum(vals) / len(vals)
