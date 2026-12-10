"""ข้อ 19 — Σ (ln n)ⁿ/n^{kn} (k = 2): the nth root ln n/nᵏ → 0 < 1, so ลู่เข้า by the root test.

The answer is ("converges", "root"). ``check`` evaluates the nth root far out from ln aₙ (buu73246 ``_conv``).
"""

import math

from otk.sheets.buu73246_math._conv import root

PARAMS = {"k": 2.0}
ANSWER = ("converges", "root")
VARIANTS = [{"k": 1.0}, {"k": 3.0}, {"k": 0.5}]


def solve(k=2.0):
    return ("converges", "root")


def check(k=2.0):
    r = root(lambda n: n * math.log(math.log(n)) - k * n * math.log(n))
    return ("converges" if r < 1 else "diverges", "root")
