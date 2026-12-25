"""ข้อ 47 — f(t) = (t − 1)² + 7(t − 1) = t² + 5t − 6: f″ = 2, f′(2) = 9 and f(9) = 120.

14 is ``m``. ``check`` uses differences, which are exact for a quadratic."""
from fractions import Fraction

PARAMS = {'m': 14}
ANSWER = 120
VARIANTS = [{'m': 0}, {'m': 6}, {'m': -4}]


def solve(m):
    k = Fraction(m, 2)
    d = 2 * (2 - 1) + k
    return (d - 1) ** 2 + k * (d - 1)


def check(m):
    def f(t):
        x = Fraction(t - 1) / 2
        return 4 * x * x + m * x
    second = f(2554) - 2 * f(2553) + f(2552)
    return f((f(second + 1) - f(second - 1)) / 2)
