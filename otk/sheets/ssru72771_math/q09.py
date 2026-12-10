"""ข้อ 9 — Σ arctan(1/kᵖ) converges for p > 1: arctan(1/kᵖ)/(1/kᵖ) → 1, so it converges with the p-series (limit comparison).

A "show that" item; the answer records the verdict for p = 2. ``solve`` uses the p-series; ``check`` compares the blocks of terms
10³…10⁴ and 10⁴…10⁵ (their ratio tends to 10^(1 − p); below 1/2 means geometric decay).
"""

import math

PARAMS = {"p": 2.0}
ANSWER = "converges"
VARIANTS = [{"p": 1.5}, {"p": 1.0}, {"p": 0.5}]
NOTE = "A 'show that' item; recorded as the verdict for p = 2 (the variants include p ≤ 1)."


def solve(p=2.0):
    return "converges" if p > 1 else "diverges"


def check(p=2.0):
    def block(lo, hi):
        return sum(math.atan(k ** -p) for k in range(lo, hi))

    return "converges" if block(10 ** 4, 10 ** 5) < 0.5 * block(10 ** 3, 10 ** 4) else "diverges"
