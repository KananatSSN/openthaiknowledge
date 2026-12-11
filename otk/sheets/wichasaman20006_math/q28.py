"""ข้อ 28 — for each x there are (10 − x)² choices of y, z above it: Σ k² for k = 0 … 9 = 285, so 285/1000.

Entries from {1, …, N}. ``check`` lists every matrix."""
from fractions import Fraction

PARAMS = {'N': 10}
ANSWER = Fraction(285, 1000)
VARIANTS = [{'N': 5}, {'N': 6}, {'N': 12}]


def solve(N=10):
    return Fraction((N - 1) * N * (2 * N - 1) // 6, N ** 3)


def check(N=10):
    r = range(1, N + 1)
    return Fraction(sum(1 for x in r for y in r for z in r if x < y and x < z), N ** 3)
