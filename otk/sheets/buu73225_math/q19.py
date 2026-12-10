"""ข้อ 19 — ประมาณ (1 + d)ⁿ (d = 0.03, n = 500) by the linearization at 1: 1 + n d = 16 (a poor estimate of the true 2.6 × 10⁶,
but the one the item asks for).

The answer is 1 + n d. ``check`` uses a numeric derivative of xⁿ at 1 (buu73217 ``_num.deriv``).
"""

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"d": 0.03, "n": 500}
ANSWER = 16.0
VARIANTS = [{"d": 0.001}, {"n": 100}, {"d": -0.01, "n": 20}]
TOL = 1e-8


def solve(d=0.03, n=500):
    return 1 + n * d


def check(d=0.03, n=500):
    return 1 + deriv(lambda x: x ** n, 1.0, 1e-6) * d
