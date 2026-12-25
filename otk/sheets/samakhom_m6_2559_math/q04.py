"""ข้อ 4 — for a > 0 and x < 0 the value is ax/(√(a²x² + ax) − ax), which goes to −½ for every a.

``k`` = 1 multiplies |a|x. ``check`` puts small a and large −x in."""
import math
from fractions import Fraction

PARAMS = {'k': 1}
ANSWER = Fraction(-1, 2)
VARIANTS = [{'k': 2}, {'k': -3}, {'k': 5}]


def solve(k):
    return Fraction(-k, 2)


def check(k):
    out = []
    for a in (0.1, 0.001):
        x = -1e8 / a * 100
        out.append(k * a * x / (math.sqrt(a * a * x * x + k * a * x) - a * x))
    assert abs(out[0] - out[1]) < 1e-8
    return out[-1]
