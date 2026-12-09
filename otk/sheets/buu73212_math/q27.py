"""ข้อ 27 — ประมาณ (1 + d)ⁿ (d = 0.001, n = 365) by the linearization of xⁿ at 1: 1 + n d = 1.365.

The answer is 1 + n d, rounded to 3 decimals: 1.365. ``check`` uses a numeric derivative of xⁿ at 1.
"""

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"d": 0.001, "n": 365}
ANSWER = 1.365
VARIANTS = [{"d": 0.002}, {"n": 100}, {"d": -0.001, "n": 50}]
TOL = 1e-9


def solve(d=0.001, n=365):
    return round(1 + n * d, 3)


def check(d=0.001, n=365):
    return round(1 + deriv(lambda x: x ** n, 1.0) * d, 3)
