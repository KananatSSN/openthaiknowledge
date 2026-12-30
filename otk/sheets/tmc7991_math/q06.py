"""ข้อ 6 — f(−2) = 2, f(2) = 2/3 and g(2) = 1/(1 + 3/2) = 2/5.

``check`` works with exact fractions; x is the −2."""
from fractions import Fraction

PARAMS = {'x': -2}
ANSWER = 2 / 5
VARIANTS = [{'x': 3}]


def solve(x=-2):
    # f(x) = x/(x + 1), g(x) = x/(2x + 1), g(f(x)) = x/(3x + 1)
    return x / (3 * x + 1)


def check(x=-2):
    def f(v):
        return 1 / (1 + 1 / v)
    return float(1 / (1 + 1 / f(f(Fraction(x)))))
