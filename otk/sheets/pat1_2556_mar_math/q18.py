"""ข้อ 18 — aₙ = 1/(2n(n + 1)), and the sum is ½(1 − ½ + ½ − …) = ½.

4 is ``k``. ``check`` adds many terms, with the tail estimated from the last one."""
from fractions import Fraction

PARAMS = {'k': 4}
ANSWER = Fraction(1, 2)
TOL = 1e-6
VARIANTS = [{'k': 2}, {'k': 3}, {'k': 10}]


def solve(k):
    return Fraction(2, k)


def check(k):
    bottom = total = 0
    N = 20000
    for n in range(1, N + 1):
        bottom += k * n
        total += 1 / bottom
    return total + N / bottom                            # the terms fall like 1/n², so the tail is about N·a_N
