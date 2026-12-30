"""ข้อ 56 — 2(y − 1)y′ = 4 gives the slope −1 at (3, −1): y = −x + 2, so the intercept is 2.

``check`` finds the line through the point that meets the parabola once; y0 is the y-coordinate of the point."""
from fractions import Fraction

PARAMS = {'y0': -1}
ANSWER = 2
VARIANTS = [{'y0': 3}]


def solve(y0=-1):
    x0 = 2 + Fraction((y0 - 1) ** 2, 4)
    return float(y0 - x0 * Fraction(2, y0 - 1))


def check(y0=-1):
    x0 = 2 + Fraction((y0 - 1) ** 2, 4)
    for k in range(-400, 401):
        t = Fraction(k, 40)             # x = x₀ + t(y − y₀), t = 1/slope
        # (y − 1)² = 4(x₀ − 2 + t(y − y₀))
        b, c = -2 - 4 * t, 1 - 4 * (x0 - 2 - t * y0)
        if t and b * b == 4 * c:
            return float(y0 - x0 / t)
    raise ValueError('no tangent')
