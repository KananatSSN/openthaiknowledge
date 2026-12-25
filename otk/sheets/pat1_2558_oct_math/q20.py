"""ข้อ 20 — aₙ = (n/3)(8/9)ⁿ and Σnrⁿ = r/(1 − r)² = 72, so the series converges to 24.

aₙ = n rⁿ/k. ``check`` adds terms until they no longer matter."""
from fractions import Fraction

PARAMS = {'r': Fraction(8, 9), 'k': 3}
ANSWER = 24
TOL = 1e-8
VARIANTS = [{'r': Fraction(4, 9)}, {'k': 9}, {'r': Fraction(2, 3), 'k': 2}]


def solve(r, k):
    return r / (1 - r) ** 2 / k


def check(r, k):
    total, power = 0.0, 1.0
    for n in range(1, 1500):
        power *= float(r)
        total += n * power / k
    return total
