"""ข้อ 43 — f′(0) = 2 and f′(2) = 2 − 3 = −1. g′(2) = f(2)/4 + 2f′(2) = 0 gives f(2) = 8.

−3 is ``area``. ``check`` takes cubics with the given slopes and finds the f(2) that makes g′(2) zero."""
import math

PARAMS = {'area': -3}
ANSWER = 8
TOL = 1e-6
VARIANTS = [{'area': -2}, {'area': 0}, {'area': 1}]


def solve(area):
    return -8 * (2 + area)


def check(area):
    def slope(w):                                         # g′(2) for f(2) = w
        # f = 3 + 2x + ax² + bx³: 4a + 12b = area, 4a + 8b = w − 7
        b = (area - (w - 7)) / 4
        a = (area - 12 * b) / 4
        g = lambda x: math.sqrt(x + 2) * (3 + 2 * x + a * x * x + b * x ** 3)
        return (8 * (g(2.001) - g(1.999)) - (g(2.002) - g(1.998))) / 0.012
    s0, s1 = slope(0), slope(1)
    return s0 / (s0 - s1)
