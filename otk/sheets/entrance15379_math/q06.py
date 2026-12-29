"""ข้อ 6 — g = f′ = 4x³ + 8x, so g′ = 12x² + 8.

``check`` takes the second difference of f."""
from fractions import Fraction as F

PARAMS = {'c': 2, 'x': 1}
ANSWER = 20
TOL = 1e-6
VARIANTS = [{'x': 2}, {'c': 5}]


def solve(c=2, x=1):
    return 12 * x * x + 4 * c


def check(c=2, x=1):
    def f(t):
        return (t * t + c) ** 2
    h = F(1, 10 ** 5)
    return float((f(x + h) - 2 * f(x) + f(x - h)) / h ** 2)
