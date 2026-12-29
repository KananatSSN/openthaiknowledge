"""ข้อ 30 — 2a + b = 12 from the slope and 2a + 3b = 20 from the integral, so a = b = 4.

``check`` tries whole a and b, integrating by Simpson's rule."""
from fractions import Fraction as F

PARAMS = {'slope': 15, 'area': F(55, 12)}
ANSWER = 10
VARIANTS = [{'slope': 11, 'area': F(47, 12)}, {'slope': 9, 'area': F(43, 12)}]


def solve(slope=15, area=F(55, 12)):
    u, v = slope - 3, 6 * (area - F(5, 4))
    b = (v - u) / 2
    return 2 + (u - b) / 2 + b


def check(slope=15, area=F(55, 12)):
    for a in range(-40, 41):
        for b in range(-40, 41):
            def f(x):
                return x ** 3 + a * x * x + b * x + 1
            if 3 + 2 * a + b == slope and (f(0) + 4 * f(F(1, 2)) + f(1)) / 6 == area:
                return f(1)
