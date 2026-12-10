"""ชุดเสริม ข้อ 5 — 1/(k(k + 1)) = 1/k − 1/(k + 1), so the sum is 1/4 − 1/100 = 6/25 (option 1).

The answer is the sum. ``check`` adds the terms."""

from fractions import Fraction

PARAMS = {'lo': 4, 'hi': 99}
ANSWER = 6 / 25
VARIANTS = [{'lo': 2}, {'hi': 49}, {'lo': 10, 'hi': 19}]
TOL = 1e-12


def solve(lo=4, hi=99):
    return float(Fraction(1, lo) - Fraction(1, hi + 1))


def check(lo=4, hi=99):
    return float(sum(Fraction(1, k * (k + 1)) for k in range(lo, hi + 1)))
