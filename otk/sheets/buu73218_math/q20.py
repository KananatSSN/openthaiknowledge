"""ข้อ 20 — ประมาณ 2 + √(a + d) (a = 100, d = 1) by the linearization of √x at a: 2 + √a + d/(2√a) = 12 + 1/20 = 12.05.

The answer is 241/20. ``check`` uses a numeric derivative of √x at a.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"a": 100.0, "d": 1.0}
ANSWER = 12.05
VARIANTS = [{"a": 49.0}, {"d": -2.0}, {"a": 25.0, "d": 0.5}]
TOL = 1e-8


def solve(a=100.0, d=1.0):
    return 2 + math.sqrt(a) + d / (2 * math.sqrt(a))


def check(a=100.0, d=1.0):
    return 2 + math.sqrt(a) + deriv(math.sqrt, a) * d
