"""ข้อ 30 — 2f(−3)f′(−3) = 2 · 3 · (−4) = −24 and f′(10) · 6 = 108.

``check`` takes exact small difference quotients."""
from fractions import Fraction as F

PARAMS = {'p': -3, 'q': 3}
ANSWER = 84
TOL = 1e-5
VARIANTS = [{'p': 3}, {'q': 2}]


def solve(p=-3, q=3):
    f, slope = p * p - 2 * abs(p), 2 * p - (2 if p > 0 else -2)
    return 2 * f * slope + (2 * (q * q + 1) - 2) * 2 * q


def check(p=-3, q=3):
    def f(x):
        return x * x - 2 * abs(x)

    def g(x):
        return x * x + 1
    h = F(1, 10 ** 5)
    return float((g(f(p + h)) - g(f(p - h)) + f(g(q + h)) - f(g(q - h))) / (2 * h))
