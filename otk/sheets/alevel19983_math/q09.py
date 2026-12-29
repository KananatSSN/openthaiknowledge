"""ข้อ 9 — g′ = 2f·f′ gives f′(7) = 1/6; the inner derivative at 2 is 12, so the answer is 2.

``f7`` and ``g7`` are f and g′ where 2x² + 4x − 9 lands. ``check`` differentiates a sample f numerically."""
from fractions import Fraction

PARAMS = {'f7': 3, 'g7': 1, 'x': 2}
ANSWER = 2
VARIANTS = [{'f7': 2}, {'g7': 5}, {'x': 3}]
TOL = 1e-6


def solve(f7=3, g7=1, x=2):
    return Fraction(g7, 2 * f7) * (4 * x + 4)


def check(f7=3, g7=1, x=2):
    def inner(t):
        return 2 * t * t + 4 * t - 9
    e, at = 1e-4, inner(x)
    unit = ((f7 + e) ** 2 - (f7 - e) ** 2) / (2 * e)            # slope of f² when f has slope 1

    def f(t):
        return f7 + (g7 / unit) * (t - at)
    return (f(inner(x + e)) - f(inner(x - e))) / (2 * e)
