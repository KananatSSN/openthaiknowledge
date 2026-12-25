"""ข้อ 37 — Sₙ = Sₙ₋₁·2n/(n − 1), so Sₙ = n·2ⁿ⁻¹a₁ and n/Sₙ = 1/(2ⁿ⁻¹a₁) → 0.

2 is ``a1``. ``check`` runs the rule to n = 200."""
from fractions import Fraction

PARAMS = {'a1': 2}
ANSWER = 0
VARIANTS = [{'a1': 5}, {'a1': -1}, {'a1': Fraction(1, 10)}]


def solve(a1):
    first, ratio = Fraction(1) / a1, Fraction(1, 2)       # n/Sₙ is a geometric sequence
    return 0 if abs(ratio) < 1 else first


def check(a1):
    total = Fraction(a1)
    for n in range(2, 201):
        total += Fraction(n + 1, n - 1) * total
    return float(200 / total)
