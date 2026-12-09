"""ข้อ 3 — Σ((4n + 5)/(2n − 1))^{2n}: by the root test |aₙ|^{1/n} = ((4n + 5)/(2n − 1))² → 4 > 1, ลู่ออก.

With a in place of 4: (a/2)² < 1 converges. The answer is the verdict. ``check`` evaluates the n-th root at n = 10⁶
(buu73246 ``_conv.root``) and, when it is near 1, the terms themselves.
"""

import math

from otk.sheets.buu73246_math._conv import root

PARAMS = {"a": 4.0}
ANSWER = "diverges"
VARIANTS = [{"a": 1.0}, {"a": 3.0}, {"a": 1.5}]


def solve(a=4.0):
    return "converges" if (a / 2) ** 2 < 1 else "diverges"


def check(a=4.0):
    r = root(lambda n: 2 * n * math.log((a * n + 5) / (2 * n - 1)))
    return "converges" if r < 0.99 else "diverges"
