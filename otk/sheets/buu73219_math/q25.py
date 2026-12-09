"""ข้อ 25 — ประมาณ ∛(a + d) (a = 8, d = 0.001) by the linearization at a: ∛a + d/(3a^{2/3}) = 2 + 0.001/12 = 2 + 1/12000.

The answer is 2 + 1/12000. ``check`` uses a numeric derivative of ∛x at a.
"""

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"a": 8.0, "d": 0.001}
ANSWER = 2 + 1 / 12000
VARIANTS = [{"a": 27.0}, {"d": -0.01}, {"a": 64.0, "d": 0.5}]
TOL = 1e-10


def solve(a=8.0, d=0.001):
    return a ** (1 / 3) + d / (3 * a ** (2 / 3))


def check(a=8.0, d=0.001):
    return a ** (1 / 3) + deriv(lambda x: x ** (1 / 3), a) * d
