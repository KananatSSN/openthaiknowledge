"""ข้อ 30 — พื้นที่ = ∫_{θ₁}^{π/2} ((2b sin θ)² − a²)/2 dθ = b²((π/2 − θ₁) + sin 2θ₁/2) − a²(π/2 − θ₁)/2.

For a = b = 1 this is π/6 + √3/4. ``check`` integrates the region's height in Cartesian form, piecewise.
"""

import math

from otk.sheets._shared.calculus import gauss2

PARAMS = {"a": 1.0, "b": 1.0}
ANSWER = math.pi / 6 + math.sqrt(3) / 4
VARIANTS = [{"b": 2.0}, {"a": math.sqrt(2)}, {"a": 1.5, "b": 1.0}]
TOL = 1e-6


def solve(a=1.0, b=1.0):
    t = math.asin(a / (2 * b))
    return b * b * ((math.pi / 2 - t) + math.sin(2 * t) / 2) - a * a * (math.pi / 2 - t) / 2


def check(a=1.0, b=1.0):
    t = math.asin(a / (2 * b))
    xi = a * math.cos(t)

    def top(x):
        return b + math.sqrt(max(b * b - x * x, 0.0))

    # x = b sin u in both pieces softens the square-root edge of the circle at x = b
    um = math.asin(xi / b)
    total = gauss2(lambda u, y: b * math.cos(u), 0.0, um,
                   lambda u: math.sqrt(a * a - (b * math.sin(u)) ** 2), lambda u: top(b * math.sin(u)), n=64)
    # beyond the crossing x = xi: if it lies on the disc's lower arc (a²/2b < b), the whole column of the
    # disc is outside r = a; if on the upper arc, the circle r = a covers the column and nothing is left
    if a * a / (2 * b) < b:
        total += gauss2(lambda u, y: b * math.cos(u), um, math.pi / 2,
                        lambda u: b - b * math.cos(u), lambda u: top(b * math.sin(u)), n=64)
    return total
