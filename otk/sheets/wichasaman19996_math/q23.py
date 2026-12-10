"""ข้อ 23 — each pair a₂ₖ₋₁ − a₂ₖ is −d = −1/2; ten pairs give −5, and a₂₁ = 5 + 20 · 1/2 = 15: 10.

The answer is a₁ − a₂ + … + a_N for odd N. ``check`` adds the terms with alternating signs."""

from fractions import Fraction

PARAMS = {'a1': 5, 'd': Fraction(1, 2), 'N': 21}
ANSWER = 10
VARIANTS = [{'d': 3}, {'N': 41}, {'a1': -2, 'd': Fraction(-3, 4), 'N': 15}]


def solve(a1=5, d=Fraction(1, 2), N=21):
    return -d * (N // 2) + a1 + (N - 1) * d


def check(a1=5, d=Fraction(1, 2), N=21):
    return sum((-1) ** i * (a1 + i * d) for i in range(N))
