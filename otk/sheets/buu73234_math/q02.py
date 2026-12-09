"""ข้อ 2 — หมุนสามเหลี่ยม (0, 2), (0, 6), (2, 2) (ใต้ 2x + y = 6, เหนือ y = 2) รอบ y = 2: discs π∫₀²(4 − 2x)²dx = 32π/3.

The paper asks for the integral only; the answer records its value 32π/3. ``check`` uses shells about y = 2 with Gauss
quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": 6.0}
ANSWER = 32 * math.pi / 3
VARIANTS = [{"c": 4.0}, {"c": 10.0}, {"c": 3.0}]
TOL = 1e-9
NOTE = "The paper asks for the integral only; the recorded answer is its value."


def solve(c=6.0):
    h = c - 2                                       # the height above y = 2 at x = 0; the base runs to x = h/2
    return math.pi * h * h * (h / 2) / 3


def check(c=6.0):
    # shells: radius y − 2, length x = (c − y)/2
    return gauss(lambda y: 2 * math.pi * (y - 2) * (c - y) / 2, 2.0, c)
