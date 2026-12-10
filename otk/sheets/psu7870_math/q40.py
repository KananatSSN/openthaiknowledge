"""ข้อ 40 — x ∗ y = (2/3)(1/x + 1/y), so each bracket is (2/3)(1/(k(k+1)(k+2)) + 1/((k+1)(k+2)(k+3))) for k = 1, 3, …, 17, and the sum
is (2/3) Σⱼ₌₁¹⁸ 1/(j(j+1)(j+2)) = (2/3)·½(½ − 1/380) = 63/380.

The answer is the sum. ``last`` is the last k. ``solve`` telescopes; ``check`` applies ∗ to each pair."""

from fractions import Fraction

PARAMS = {'last': 17}
ANSWER = 63 / 380
VARIANTS = [{'last': 5}, {'last': 9}, {'last': 1}]
TOL = 1e-12


def solve(last=17):
    J = last + 1
    return float(Fraction(2, 3) * Fraction(1, 2) * (Fraction(1, 2) - Fraction(1, (J + 1) * (J + 2))))


def check(last=17):
    op = lambda x, y: Fraction(2 * x + 2 * y, 3 * x * y)
    return float(sum(op(k * (k + 1) * (k + 2), (k + 1) * (k + 2) * (k + 3)) for k in range(1, last + 1, 2)))
