"""ข้อ 5 — product rule at x = 1 with g(x) = x/2 + 2/x: f′g + fg′.

``check`` takes a small difference quotient in exact fractions."""
from fractions import Fraction as F

PARAMS = {'n': 7, 'k': 4}
ANSWER = 36.5
TOL = 1e-6
VARIANTS = [{'n': 5}, {'k': 2}]


def solve(n=7, k=4):
    f, df = (-1) ** n, 2 * n * (-1) ** (n - 1)
    return df * F(1 + k, 2) + f * F(1 - k, 2)


def check(n=7, k=4):
    def y(x):
        return (2 * x - 3) ** n * (x * x + k) / (2 * x)
    h = F(1, 10 ** 6)
    return float((y(1 + h) - y(1 - h)) / (2 * h))
