"""ข้อ 3 — The curve is y = (2/25)(3x − 2)², with slope −12/5 at x = −1: the tangent is 12x + 5y + 2 = 0, sum 19.

``check`` measures the slope numerically."""
from fractions import Fraction
from math import gcd

PARAMS = {'t': 2}
ANSWER = 19
VARIANTS = [{'t': 5}]


def solve(t=2):
    # 6t·x + 5y + t = 0
    return (6 * t + 5 + t) // gcd(6 * t, 5, t)


def check(t=2):
    k, h = t / 25, 1e-5
    slope = Fraction((k * (3 * (-1 + h) - 2) ** 2 - k * (3 * (-1 - h) - 2) ** 2) / (2 * h)).limit_denominator(100)
    # −m x + y − (t + m) = 0
    a, b, c = -slope, Fraction(1), -(t + slope)
    m = slope.denominator
    a, b, c = int(a * m), int(b * m), int(c * m)
    return (a + b + c) // gcd(a, b, c)
