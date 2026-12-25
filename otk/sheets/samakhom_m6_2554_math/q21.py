"""ข้อ 21 — 3n·bₙ ≈ 3n·4n³/3 = 4n⁴ and aₙ ≈ n⁴/4, so the limit is 16.

``k`` is the 3 before nbₙ. ``check`` adds the terms and allows for the tail."""
from fractions import Fraction

PARAMS = {'k': 3}
ANSWER = 16
TOL = 1e-5
VARIANTS = [{'k': 1}, {'k': 6}, {'k': 9}]


def solve(k):
    return k * Fraction(4, 3) / Fraction(1, 4)


def check(k):
    a = b = 0
    at = {}
    for j in range(1, 20001):
        a += j * (j + 1) * (j + 2)
        b += (2 * j - 1) ** 2
        if j in (10000, 20000):
            at[j] = (k * j * b + j * j) / a
    return 2 * at[20000] - at[10000]
