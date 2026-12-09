"""ข้อ 6 — Σ3^{9n}/n^{pn} (p = 2): the root test gives 3⁹/n^p → 0 < 1, ลู่เข้า (for p ≤ 0 the terms grow).

The answer is the verdict. ``check`` evaluates the n-th root at n = 10¹⁸ from logarithms (buu73246 ``_conv.root``).
"""

import math

from otk.sheets.buu73246_math._conv import root

PARAMS = {"p": 2.0}
ANSWER = "converges"
VARIANTS = [{"p": 0.0}, {"p": -1.0}, {"p": 0.5}]


def solve(p=2.0):
    return "converges" if p > 0 else "diverges"


def check(p=2.0):
    r = root(lambda n: 9 * n * math.log(3) - p * n * math.log(n), 10 ** 18)
    return "converges" if r < 0.99 else "diverges"
