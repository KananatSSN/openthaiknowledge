"""ข้อ 21 — ประมาณ √(a + d) (a = 100, d = −0.1) by the linearization at a: 10 + d/20 = 9.995.

The answer is √a + d/(2√a). ``check`` uses a numeric derivative of √x at a.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"a": 100.0, "d": -0.1}
ANSWER = 9.995
VARIANTS = [{"a": 49.0}, {"d": 0.5}, {"a": 4.0, "d": 0.1}]
TOL = 1e-10


def solve(a=100.0, d=-0.1):
    return math.sqrt(a) + d / (2 * math.sqrt(a))


def check(a=100.0, d=-0.1):
    return math.sqrt(a) + deriv(math.sqrt, a) * d
