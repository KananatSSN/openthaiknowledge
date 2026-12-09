"""ข้อ 21 — ประมาณ (1 + d)ⁿ + √(1 + d) (d = 0.001, n = 100) by linearizing at 1: (1 + n d) + (1 + d/2) = 1.1 + 1.0005 = 2.1005.

The answer is 2.1005. The transcriber's 2.0505 drops 0.05; the linearization gives 2.1005 (the true value is ≈ 2.1057).
``check`` uses numeric derivatives of xⁿ and √x at 1.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"d": 0.001, "n": 100}
ANSWER = 2.1005
VARIANTS = [{"d": 0.002}, {"n": 50}, {"d": -0.001, "n": 10}]
TOL = 1e-9
NOTE = "The transcriber's worked answer 2.0505 is off by 0.05: the linear approximation is 1.1 + 1.0005 = 2.1005."


def solve(d=0.001, n=100):
    return 1 + n * d + 1 + d / 2


def check(d=0.001, n=100):
    return 2 + (deriv(lambda x: x ** n, 1.0, 1e-5) + deriv(math.sqrt, 1.0, 1e-5)) * d
