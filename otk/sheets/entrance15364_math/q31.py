"""ข้อ 31 — f = ax³/6 + bx + 8 with a/2 + b = −2 and a/6 + b = −4: a = 6, b = −5, and the integral is 1/4 − 5/2 + 8.

``check`` finds a and b by trial and uses Simpson's rule, exact for cubics."""
from fractions import Fraction as F

PARAMS = {'y': 4, 'f0': 8, 'slope': -2}
ANSWER = F(23, 4)
VARIANTS = [{'f0': 6}, {'slope': 0}]


def solve(y=4, f0=8, slope=-2):
    a = 3 * (slope - (y - f0))
    b = slope - F(a, 2)
    return F(a, 24) + b / 2 + f0


def check(y=4, f0=8, slope=-2):
    a, b = next((a, b) for a in range(-40, 41) for b in (F(k, 2) for k in range(-80, 81))
                if F(a, 2) + b == slope and F(a, 6) + b + f0 == y)

    def f(x):
        return F(a, 6) * x ** 3 + b * x + f0
    return (f(0) + 4 * f(F(1, 2)) + f(1)) / 6
