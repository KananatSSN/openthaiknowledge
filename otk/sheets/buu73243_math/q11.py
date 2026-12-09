"""ข้อ 11 — Σ(−1)ⁿ(n + 4)/bⁿ (b = 3): Σ(n + 4)/3ⁿ converges by the ratio test (ratio → 1/3), so ลู่เข้าอย่างสัมบูรณ์. For b ≤ 1 the
terms do not tend to 0.

The answer is "absolute", "conditional" or "diverges". ``check`` looks at the term at n = 1000, then the ratio of |aₙ|.
"""

import math

from otk.sheets.buu73246_math._conv import ratio

PARAMS = {"b": 3.0}
ANSWER = "absolute"
VARIANTS = [{"b": 1.0}, {"b": 0.5}, {"b": 2.0}]


def solve(b=3.0):
    return "absolute" if b > 1 else "diverges"


def check(b=3.0):
    def log_term(n):
        return math.log(n + 4) - n * math.log(b)

    if log_term(1000) > -13.8:
        return "diverges"
    return "absolute" if ratio(log_term) < 0.99 else "conditional"
