"""ข้อ 44 — The marks differ by 1, so the deviations are equal and the ratio is 5/4 (means 4 and 5).

``check`` works out both coefficients."""
from fractions import Fraction as F
from math import sqrt

PARAMS = {'shift': 1}                           # maths mark = statistics mark + shift
ANSWER = F(5, 4)
VARIANTS = [{'shift': 2}]
_X = (8, 5, 4, 2, 1)


def solve(shift=1):
    return F(sum(_X) + 5 * shift, sum(_X))


def check(shift=1):
    def v(x):
        m = sum(x) / len(x)
        return sqrt(sum((t - m) ** 2 for t in x) / len(x)) / m
    return v(_X) / v([t + shift for t in _X])
