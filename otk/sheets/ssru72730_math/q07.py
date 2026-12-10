"""ข้อ 1.7 — Σ xⁿ/(2n + 1)!: the root test gives (1/(2n + 1)!)^{1/n} → 0, so the radius is infinite and the interval is (−∞, ∞).

The answer is the interval's ends. ``check`` evaluates |aₙ|^{1/n} at n = 10⁶ from log-gamma (buu73246 ``_conv.root``).
"""

import math

from otk.sheets.buu73246_math._conv import root

PARAMS = {"m": 2}
ANSWER = ("-inf", "inf")
VARIANTS = [{"m": 1}, {"m": 3}, {"m": 0}]


def solve(m=2):
    """xⁿ/(mn + 1)!: infinite radius for m ≥ 1; for m = 0 the terms are xⁿ/1, radius 1."""
    return ("-inf", "inf") if m >= 1 else (-1.0, 1.0)


def check(m=2):
    r = root(lambda n: -math.lgamma(m * n + 2))
    if r < 1e-3:
        return ("-inf", "inf")
    return (-round(1 / r, 6), round(1 / r, 6))
