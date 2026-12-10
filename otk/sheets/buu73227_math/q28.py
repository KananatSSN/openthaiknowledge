"""ข้อ 28 — ประมาณ (1 + d)ⁿ + √(1 + d) (d = 0.001, n = 20) by linearizing at 1: (1 + n d) + (1 + d/2) = 1.02 + 1.0005 = 2.0205.

The answer is 2.0205. ``check`` uses numeric derivatives of xⁿ and √x at 1.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"d": 0.001, "n": 20}
ANSWER = 2.0205
VARIANTS = [{"d": 0.002}, {"n": 100}, {"d": -0.001, "n": 5}]
TOL = 1e-9


def solve(d=0.001, n=20):
    return 2 + n * d + d / 2


def check(d=0.001, n=20):
    return 2 + (deriv(lambda x: x ** n, 1.0, 1e-5) + deriv(math.sqrt, 1.0, 1e-5)) * d
