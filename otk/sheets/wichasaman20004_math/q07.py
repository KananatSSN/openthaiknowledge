"""ข้อ 7 — 3d = 11 − 5, d = 2; S₂₀ = 10(2 · 5 + 19 · 2) = 480.

The answer is S_N from a₁ and a_k. ``check`` adds the terms."""

from fractions import Fraction

PARAMS = {'a1': 5, 'k': 4, 'ak': 11, 'N': 20}
ANSWER = 480
VARIANTS = [{'N': 7}, {'ak': -4}, {'a1': 1, 'k': 3, 'ak': 2, 'N': 10}]


def solve(a1=5, k=4, ak=11, N=20):
    d = Fraction(ak - a1, k - 1)
    return Fraction(N, 2) * (2 * a1 + (N - 1) * d)


def check(a1=5, k=4, ak=11, N=20):
    d = Fraction(ak - a1, k - 1)
    return sum(a1 + i * d for i in range(N))
