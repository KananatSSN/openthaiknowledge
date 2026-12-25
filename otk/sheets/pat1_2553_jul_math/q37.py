"""ข้อ 37 — f(x) = p(x − 1)² + 4(x − 1) + 2 and ∫₋₁² = 3p − 6 + 6 = 12, p = 4. f(−1) + f″ = 10 + 8 = 18.

12 is ``area``. ``check`` finds f through Simpson's rule."""
from fractions import Fraction

PARAMS = {'area': 12}
ANSWER = 18
VARIANTS = [{'area': 3}, {'area': 0}, {'area': -9}]


def solve(area):
    p = Fraction(area, 3)
    return 4 * p - 8 + 2 + 2 * p


def check(area):
    # f = px² + qx + r: 2p + q = 4, p + q + r = 2
    f = lambda p, x: p * x * x + (4 - 2 * p) * x + (p - 2)
    whole = lambda p: Fraction(1, 2) * (f(p, -1) + 4 * f(p, Fraction(1, 2)) + f(p, 2))
    p = (area - whole(0)) / (whole(1) - whole(0))
    return f(p, -1) + 2 * p
