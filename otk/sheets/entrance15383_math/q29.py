"""ข้อ 29 — (3x² − 2x)/(2√x) = (3/2)x^(3/2) − x^(1/2), so (3/5)x^(5/2) − (2/3)x^(3/2) + c.

``check`` compares slopes of the options."""
from math import sqrt

PARAMS = {'k': -1}                              # g = d/dx (x³ + kx² + 5)
ANSWER = '1'
VARIANTS = [{'k': 1}]


def solve(k=-1):
    mine = ((0.6, 2.5), (2 * k / 3, 1.5))
    options = (((0.6, 2.5), (-2 / 3, 1.5)), ((1, 2.5), (-1, 1.5)), ((0.75, 1.5), (-0.75, 0.5)), ((1.5, 1.5), (-1, 0.5)))
    return ', '.join(str(i) for i, o in enumerate(options, 1) if o == mine) or 'ไม่มี'


def check(k=-1):
    options = (lambda x: 0.6 * x ** 2.5 - 2 / 3 * x ** 1.5, lambda x: x ** 2.5 - x ** 1.5,
               lambda x: 0.75 * x ** 1.5 - 0.75 * x ** 0.5, lambda x: 1.5 * x ** 1.5 - x ** 0.5)
    h = 1e-5

    def slope(f, x):
        return (f(x + h) - f(x - h)) / (2 * h)
    return ', '.join(str(i) for i, o in enumerate(options, 1) if all(
        abs(slope(o, x) - slope(lambda t: t ** 3 + k * t * t + 5, x) * slope(sqrt, x)) < 1e-5 for x in (0.5, 2, 3))) or 'ไม่มี'
