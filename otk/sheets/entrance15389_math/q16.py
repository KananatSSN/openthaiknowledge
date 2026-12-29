"""ข้อ 16 — the left side is 4 sin θ − 4 sin³ θ, so sin θ = ¼: 8/7 + 1/4.

``check`` tests the angle in the printed equation."""
from fractions import Fraction as F
from math import asin, cos, pi, sin

PARAMS = {'k': 1}                               # k − 4 sin³ θ
ANSWER = F(39, 28)
VARIANTS = [{'k': 2}, {'k': -1}]


def solve(k=1):
    s = F(k, 4)
    return 1 / (1 - 2 * s * s) + s


def check(k=1):
    t = asin(k / 4)
    assert abs(sin(3 * t) + sin(t) - k + 4 * sin(t) ** 3) < 1e-9
    return 1 / cos(2 * t) + cos(3 * pi / 2 + t)
