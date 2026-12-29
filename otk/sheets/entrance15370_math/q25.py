"""ข้อ 25 — f = x³ − 6x² + 9x + 2 has its high point at x = 1: f(1) = 6.

``check`` adds the slope up in small steps and looks for a value above both neighbours."""
from fractions import Fraction as F

PARAMS = {'c': 2}
ANSWER = 6
VARIANTS = [{'c': 0}, {'c': -1}]


def solve(c=2):
    return 1 - 6 + 9 + c


def check(c=2):
    def d(x):
        return 3 * x * x - 12 * x + 9
    h, v = F(1, 8), [F(c)]
    for i in range(40):                         # Simpson's rule, exact here
        x = i * h
        v.append(v[-1] + h / 6 * (d(x) + 4 * d(x + h / 2) + d(x + h)))
    out, = [b for a, b, e in zip(v, v[1:], v[2:]) if a < b > e]
    return out
