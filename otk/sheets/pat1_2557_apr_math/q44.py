"""ข้อ 44 — A = 1/1009 + … + 1/2016, and each term of B is (1/k + 1/(3025 − k))/3025, so B = 2A/3025. 20·3025/(11·2) = 2750.

A has ``half`` terms, 1008 as printed. ``check`` adds both sums."""
from fractions import Fraction

PARAMS = {'half': 1008}
ANSWER = 2750
VARIANTS = [{'half': 4}, {'half': 100}, {'half': 501}]


def solve(half):
    return Fraction(10 * (3 * half + 1), 11)


def check(half):
    n = 2 * half
    A = sum(1 / ((2 * k - 1) * (2 * k)) for k in range(1, half + 1))
    B = sum(1 / (k * (3 * half + 1 - k)) for k in range(half + 1, n + 1))
    return 20 * A / (11 * B)
