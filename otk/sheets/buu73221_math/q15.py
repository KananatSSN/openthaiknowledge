"""ข้อ 15 — Σ ((n^{2/3} + a n + 1)/(5n))ⁿ (a = 4): the nth root (n^{2/3} + a n + 1)/(5n) → a/5 = 4/5 < 1, so ลู่เข้า by the root test.

The answer is ("converges", "root", a/5). ``check`` evaluates the nth root far out (buu73246 ``_conv``).
"""

import math

from otk.sheets.buu73246_math._conv import root

PARAMS = {"a": 4.0}
ANSWER = ("converges", "root", 0.8)
VARIANTS = [{"a": 1.0}, {"a": 6.0}, {"a": 2.5}]
TOL = 1e-3


def solve(a=4.0):
    lim = a / 5
    return ("converges" if lim < 1 else "diverges", "root", lim)


def check(a=4.0):
    r = root(lambda n: n * math.log((n ** (2 / 3) + a * n + 1) / (5 * n)), 10 ** 9)
    return ("converges" if r < 1 else "diverges", "root", r)
