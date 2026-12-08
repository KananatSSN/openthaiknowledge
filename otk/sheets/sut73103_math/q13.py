"""ข้อ 13 — y(x₁) ของ (2x + y) dx + (x − 4) dy = 0, y(x₀) = y₀ (x₀ = 2, y₀ = 10, x₁ = 0).

The potential x² + xy − 4y is constant: C = 4 + 20 − 40 = −16, and at x = 0, −4y = −16, so y = 4.
``check`` integrates with RK4 from x₀ to x₁.
"""

from otk.sheets._shared.calculus import rk4

PARAMS = {"x0": 2.0, "y0": 10.0, "x1": 0.0}
ANSWER = 4.0
VARIANTS = [{"y0": 4.0}, {"x1": 1.0}, {"x0": 3.0, "y0": 1.0}]
TOL = 1e-8


def solve(x0=2.0, y0=10.0, x1=0.0):
    c = x0 * x0 + x0 * y0 - 4 * y0
    return (c - x1 * x1) / (x1 - 4)


def check(x0=2.0, y0=10.0, x1=0.0):
    return rk4(lambda x, s: [-(2 * x + s[0]) / (x - 4)], x0, [y0], x1)[0]
