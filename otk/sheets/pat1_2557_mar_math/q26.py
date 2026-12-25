"""ข้อ 26 — aₙ + ½ = (5/2)·3ⁿ⁻¹, so Sₙ = 5(3ⁿ − 1)/4 − n/2 and 4Sₙ = 5(3ⁿ) − 2n − 5.

a₁ is ``a1`` and aₙ = 3aₙ₋₁ + d. The answer is (A, B, C) with 4Sₙ = A·3ⁿ + Bn + C. ``check`` fits them to the first sums and tests
more."""
from fractions import Fraction

PARAMS = {'a1': 2, 'd': 1}
ANSWER = (5, -2, -5)
VARIANTS = [{'a1': 1}, {'d': 4}, {'a1': -3, 'd': 2}]


def solve(a1, d):
    return 2 * a1 + d, -2 * d, -2 * a1 - d


def check(a1, d):
    sums, a, total = [], a1, 0
    for _ in range(12):
        total += a
        sums.append(4 * total)
        a = 3 * a + d
    A = Fraction((sums[2] - sums[1]) - (sums[1] - sums[0]), 12)
    B = sums[1] - sums[0] - 6 * A
    C = sums[0] - 3 * A - B
    assert all(s == A * 3 ** n + B * n + C for n, s in enumerate(sums, 1))
    return A, B, C
