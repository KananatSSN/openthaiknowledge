"""ข้อ 25 — |a| + b = 0 means b = −|a|, which lies in S for every a: 21 of the 21² pairs, so 1/21.

The answer is P(|a| + b = 0) on S × S with S = {−N, …, N}. ``check`` lists every pair."""

from fractions import Fraction

PARAMS = {'N': 10}
ANSWER = Fraction(1, 21)
VARIANTS = [{'N': 3}, {'N': 50}, {'N': 1}]


def solve(N=10):
    return Fraction(2 * N + 1, (2 * N + 1) ** 2)


def check(N=10):
    S = range(-N, N + 1)
    return Fraction(sum(1 for a in S for b in S if abs(a) + b == 0), len(S) ** 2)
