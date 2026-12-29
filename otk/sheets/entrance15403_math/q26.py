"""ข้อ 26 — With u = xi → 3: (√(2u + 3) − u)/(u − 3) = −(u + 1)/(√(2u + 3) + u) → −4/6.

``check`` takes values of x near −3i."""
from cmath import sqrt
from fractions import Fraction as F

PARAMS = {'u': 3}                               # the value that xi goes to
ANSWER = F(-2, 3)
VARIANTS = [{'u': 11}]                          # an ordinary value
TOL = 1e-6


def solve(u=3):
    if u == 3:
        return F(-(u + 1), 3 + u)
    return ((2 * u + 3) ** 0.5 - u) / (u - 3)


def check(u=3):
    x = -1j * (u + 1e-7)
    y = -1j * (u - 1e-7)

    def f(x):
        return (sqrt(2 * x * 1j + 3) - x * 1j) / (1j * x - 3)
    return ((f(x) + f(y)) / 2).real
