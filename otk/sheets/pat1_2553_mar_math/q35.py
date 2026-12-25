"""ข้อ 35 — aₙ = n(n + 1)/n² → 1.

The numbers go up by ``d`` = 2 from d. ``check`` adds the terms for a large n and removes the last bit of size d/(2n)."""
from fractions import Fraction

PARAMS = {'d': 2}
ANSWER = 1
TOL = 1e-6
VARIANTS = [{'d': 1}, {'d': 6}, {'d': 5}]


def solve(d):
    return Fraction(d, 2)


def check(d):
    a = lambda n: sum(range(d, d * n + 1, d)) / n ** 2
    return 2 * a(20000) - a(10000)
