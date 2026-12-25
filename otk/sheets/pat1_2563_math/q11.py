"""ข้อ 11 — the terms are 1 − 1/2ᵏ, so Sₙ = n − 1 + 1/2ⁿ and Sₙ/S₂ₙ → 1/2.

The index 2n is ``k``n. ``check`` confirms the sum formula on small n and takes the ratio at n = 10⁹."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = Fraction(1, 2)
TOL = 1e-8
VARIANTS = [{'k': 3}, {'k': 4}, {'k': 10}]


def solve(k):
    return Fraction(1, k)


def check(k):
    for n in range(1, 15):
        assert sum(1 - Fraction(1, 2 ** i) for i in range(1, n + 1)) == n - 1 + Fraction(1, 2 ** n)
    n = 10 ** 9                                          # 1/2ⁿ is far below rounding here
    return (n - 1) / (k * n - 1)
