"""ข้อ 5 — the area is a²/3 + 2a + 10, least at a = −3; the curve 9x² − 12x + 10 stays above the axis.

``check`` tries tenths for a and adds the area exactly by Simpson's rule."""
from fractions import Fraction as F

PARAMS = {'m': 4, 'c': 10}
ANSWER = 7
VARIANTS = [{'m': 2}, {'c': 12}]


def solve(m=4, c=10):
    return c - F(3 * m * m, 16)


def check(m=4, c=10):
    def area(a):
        def y(x):
            return a * a * x * x + m * a * x + c
        return (y(0) + 4 * y(F(1, 2)) + y(1)) / 6
    a = min((F(k, 10) for k in range(-100, 101)), key=area)
    assert min(a * a * F(j, 50) ** 2 + m * a * F(j, 50) + c for j in range(51)) > 0
    return area(a)
