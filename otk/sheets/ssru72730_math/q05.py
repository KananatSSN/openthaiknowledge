"""ข้อ 1.5 — Σ n^p xⁿ (p = 1): the root test gives (n^p)^{1/n} → 1, so the radius is 1 (for every p).

The answer is the radius. ``check`` evaluates 1/|aₙ|^{1/n} at n = 10¹² from logarithms (buu73246 ``_conv.root``).
"""

import math

from otk.sheets.buu73246_math._conv import root

PARAMS = {"p": 1.0}
ANSWER = 1.0
VARIANTS = [{"p": 2.0}, {"p": 0.0}, {"p": -1.0}]
TOL = 1e-9


def solve(p=1.0):
    return 1.0


def check(p=1.0):
    return round(1 / root(lambda n: p * math.log(n), 10 ** 12), 9)
