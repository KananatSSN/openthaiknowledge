"""ข้อ 18 — Σ (n + 1)!/bⁿ (b = 3): a_{n+1}/aₙ = (n + 2)/b → ∞ > 1, so ลู่ออก by the ratio test.

The answer is (False, "ratio"). ``check`` computes a₆₁/a₆₀ from the exact terms (fractions).
"""

import math
from fractions import Fraction

PARAMS = {"b": 3.0}
ANSWER = (False, "ratio")
VARIANTS = [{"b": 10.0}, {"b": 2.0}, {"b": 50.0}]


def solve(b=3.0):
    return (False, "ratio")


def check(b=3.0):
    def term(n):
        return Fraction(math.factorial(n + 1), int(b) ** n)

    ratio = float(term(61) / term(60))
    return (False, "ratio") if ratio > 1 else (None, "inconclusive")
