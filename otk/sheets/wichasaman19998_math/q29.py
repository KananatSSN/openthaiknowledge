"""ข้อ 29 — x − y = 1 needs m = n + 1, which works for n = 0, …, 8: 9 of the 100 pairs.

The answer is P(m − n = c) on A × A with A = {0, …, N − 1}. ``check`` lists every pair."""

from fractions import Fraction

PARAMS = {'N': 10, 'c': 1}
ANSWER = Fraction(9, 100)
VARIANTS = [{'c': 4}, {'c': -3}, {'N': 7, 'c': 0}]


def solve(N=10, c=1):
    return Fraction(max(0, N - abs(c)), N * N)


def check(N=10, c=1):
    return Fraction(sum(1 for m in range(N) for n in range(N) if m - n == c), N * N)
