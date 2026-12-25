"""ข้อ 34 — the pieces are 1/(1 − x), ax + b and (x + b)²: continuity at 0 gives b = 1, at 1 gives a + b = 4, and f(4) = 25.

The first piece is taken as k times the printed one. ``check`` reads both one-sided limits numerically."""
from fractions import Fraction

PARAMS = {'k': 1}
ANSWER = 25
TOL = 1e-5
VARIANTS = [{'k': 2}, {'k': Fraction(1, 2)}, {'k': 3}]


def solve(k):
    s = (1 + k) ** 2                                     # a + b
    return (s + k) ** 2


def check(k):
    k, h = float(k), 1e-7
    b = k * -h / (-h - h * h)                            # left limit at 0 equals f(0) = b
    middle = lambda a, x: (a * x * x + (b - a) * x - b) / (x - 1)
    want = (1 + b) ** 2
    y0, y1 = middle(0.0, 1 - h), middle(1.0, 1 - h)      # linear in a
    a = (want - y0) / (y1 - y0)
    assert a + b >= 1
    return (a + b + b) ** 2
