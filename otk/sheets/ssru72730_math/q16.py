"""ข้อ 3.4 (digest 16) — Σ(−1)ⁿ(2n + 1)!/(3n + 1)!: the ratio |a_{n+1}/aₙ| = (2n + 3)(2n + 2)/((3n + 4)(3n + 3)(3n + 2)) → 0, so it converges
absolutely. (With (mn + 1)! below: absolute for m > 2, divergent for m ≤ 2.)

The answer is "absolute", "conditional" or "diverges". ``check`` evaluates the ratio at n = 10⁸ from log-gamma.
"""

import math

from otk.sheets.buu73246_math._conv import ratio

PARAMS = {"m": 3}
ANSWER = "absolute"
VARIANTS = [{"m": 2}, {"m": 4}, {"m": 1}]


def solve(m=3):
    return "absolute" if m > 2 else "diverges"


def check(m=3):
    def log_a(n):
        return math.lgamma(2 * n + 2) - math.lgamma(m * n + 2)

    r = ratio(log_a)
    if r < 0.99:
        return "absolute"
    return "diverges" if log_a(10 ** 6) > -13.8 else None
