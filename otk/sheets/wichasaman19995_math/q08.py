"""ข้อ 8 — the ratio is 2 sin²(π/12) = 1 − cos(π/6), so the sum is 1/cos(π/6) = 2√3/3.

The answer is Σₙ≥₀ (√2 sin(π/m))²ⁿ. ``check`` adds terms until they vanish."""

import math

PARAMS = {'m': 12}
ANSWER = 2 * math.sqrt(3) / 3
VARIANTS = [{'m': 8}, {'m': 6}, {'m': 18}]


def solve(m=12):
    return 1 / math.cos(2 * math.pi / m)


def check(m=12):
    r, total, term = 2 * math.sin(math.pi / m) ** 2, 0.0, 1.0
    while term > 1e-17:
        total += term
        term *= r
    return total
