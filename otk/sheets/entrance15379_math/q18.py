"""ข้อ 18 — f(x) = 2x/(x − 1), so g(4) = 17/3 − 8/3 = 3 and f(3) = 3.

``check`` finds f at a number by solving f⁻¹(y) = x."""
from fractions import Fraction as F

PARAMS = {'x': 4}
ANSWER = 3
VARIANTS = [{'x': 3}, {'x': 6}]


def solve(x=4):
    g = F(x * x + 1 - 2 * x, x - 1)
    return 2 * g / (g - 1)


def check(x=4):
    def f(t):
        return next(F(p, q) for q in range(1, 60) for p in range(-300, 301) if p != 2 * q and F(p, q) == t * (F(p, q) - 2))
    return f(F(x * x + 1, x - 1) - f(x))
