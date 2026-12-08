"""ข้อ 2 — ปริมาตรของทรงตันในข้อ 1: (x₂ − x₁)∫_{−b}^{b}(c − h − y²) dy = (x₂ − x₁)(4/3)(c − h)^{3/2} = 6·32/3 = 64.

``check`` integrates the height over the (x, y) rectangle with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss2

PARAMS = {"c": 9.0, "h": 5.0, "x1": -1.0, "x2": 5.0}
ANSWER = 64.0
VARIANTS = [{"h": 0.0}, {"c": 13.0}, {"x1": 0.0, "x2": 2.0}]


def solve(c=9.0, h=5.0, x1=-1.0, x2=5.0):
    return (x2 - x1) * 4 / 3 * (c - h) ** 1.5


def check(c=9.0, h=5.0, x1=-1.0, x2=5.0):
    b = math.sqrt(c - h)
    return gauss2(lambda x, y: c - y * y - h, x1, x2, lambda x: -b, lambda x: b)
