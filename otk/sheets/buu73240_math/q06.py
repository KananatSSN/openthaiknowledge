"""ข้อ 6 — Σ2/(bⁿ + 2) (b = 3): 2/(3ⁿ + 2) < 2/3ⁿ, a convergent geometric series, so ลู่เข้า by comparison. For b ≤ 1 the terms do
not tend to 0.

The answer is the verdict. ``check`` looks at the terms at n = 10⁹, then at the ratio of terms from logarithms.
"""

import math

from otk.sheets.buu73246_math._conv import ratio

PARAMS = {"b": 3.0}
ANSWER = "converges"
VARIANTS = [{"b": 1.0}, {"b": 0.5}, {"b": 2.0}]


def solve(b=3.0):
    return "converges" if b > 1 else "diverges"


def check(b=3.0):
    def log_term(n):
        big = n * math.log(b)
        return math.log(2) - (big + math.log1p(2 * math.exp(-big)) if big > 0 else math.log(math.exp(big) + 2))

    if math.exp(log_term(10 ** 9)) > 1e-6:
        return "diverges"
    return "converges" if ratio(log_term) < 0.99 else "diverges"
