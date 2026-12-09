"""ข้อ 9 — Σ (−1)ⁿ n/bⁿ (b = 2): Σ n/bⁿ converges by the ratio test (ratio → 1/b < 1), so ลู่เข้าอย่างสัมบูรณ์.

The answer is ("converges", "absolutely"). ``check`` evaluates the ratio of |aₙ| far out (``_conv``).
"""

import math

from ._conv import ratio

PARAMS = {"b": 2.0}
ANSWER = ("converges", "absolutely")
VARIANTS = [{"b": 3.0}, {"b": 1.5}, {"b": 10.0}]


def solve(b=2.0):
    return ("converges", "absolutely") if b > 1 else ("diverges", "")


def check(b=2.0):
    r = ratio(lambda n: math.log(n) - n * math.log(b))
    return ("converges", "absolutely") if r < 1 - 1e-6 else ("unknown", "")
