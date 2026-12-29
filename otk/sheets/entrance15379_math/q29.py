"""ข้อ 29 — F(x) = ((x − 3)/2)/√x = √x/2 − 3/(2√x), whose integral is x√x/3 − 3√x + c.

``check`` differentiates the options numerically."""
from math import sqrt

PARAMS = {'c': 3}
ANSWER = '1'
VARIANTS = [{'c': -2}]


def solve(c=3):
    # the coefficients of x√x and √x
    pair = (1 / 3, -c)
    options = ((1 / 3, -3), (1 / 2, 2 / 3), (1 / 2, -2 / 3))
    return ', '.join(str(i) for i, o in enumerate(options, 1) if o == pair) or 'ไม่มี'


def check(c=3):
    def composed(x):
        t = (x - c) / 2
        return t / sqrt(2 * t + c)
    options = (lambda x: x * sqrt(x) / 3 - 3 * sqrt(x), lambda x: x * sqrt(x) / 2 + 2 * sqrt(x) / 3,
               lambda x: x * sqrt(x) / 2 - 2 * sqrt(x) / 3, lambda x: 4 * x * sqrt(x) / 3 + 3 * x)
    h = 1e-5
    return ', '.join(str(i) for i, o in enumerate(options, 1)
                     if all(abs((o(x + h) - o(x - h)) / (2 * h) - composed(x)) < 1e-6 for x in (0.7, 2.0, 5.5))) or 'ไม่มี'
