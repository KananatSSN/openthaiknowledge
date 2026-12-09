"""ข้อ 21 — xy′ + 4y = 8x⁴, y(1) = y₁ (y₁ = 3): (x⁴y)′ = 8x⁷, x⁴y = x⁸ + C, y = x⁴ + C/x⁴ with C = y₁ − 1 = 2: y = x⁴ + 2/x⁴.

The answer is y at x = 2 and 0.5. ``check`` integrates the IVP by RK4 forward and backward from x = 1.
"""

from otk.sheets._shared.calculus import rk4

PARAMS = {"y1": 3.0}
XS = (2.0, 0.5)
VARIANTS = [{"y1": 1.0}, {"y1": 0.0}, {"y1": -2.0}]
TOL = 1e-7


def solve(y1=3.0):
    return tuple(x ** 4 + (y1 - 1) / x ** 4 for x in XS)


def check(y1=3.0):
    return tuple(float(rk4(lambda x, s: [(8 * x ** 4 - 4 * s[0]) / x], 1.0, [y1], x, 4000)[0]) for x in XS)


ANSWER = solve()
