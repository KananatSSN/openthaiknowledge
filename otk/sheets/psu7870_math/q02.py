"""ข้อ 2 — two draws with replacement from 1-20: the first is larger in (400 − 20)/2 = 190 of 400 cases, 19/40.

The answer is the probability. ``check`` lists all pairs."""

from fractions import Fraction

PARAMS = {'n': 20}
ANSWER = 19 / 40
VARIANTS = [{'n': 10}, {'n': 7}, {'n': 100}]
TOL = 1e-12


def solve(n=20):
    return float(Fraction(n * n - n, 2 * n * n))


def check(n=20):
    return sum(1 for a in range(1, n + 1) for b in range(1, n + 1) if a > b) / (n * n)
