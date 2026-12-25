"""ข้อ 11 — B either hits more or misses more than A, never both, and the two chances are equal: ½.

``n`` is A's 100 shots; B has one more. ``check`` adds the binomial chances."""
from fractions import Fraction
from math import comb

PARAMS = {'n': 100}
ANSWER = Fraction(1, 2)
VARIANTS = [{'n': 1}, {'n': 5}, {'n': 30}]


def solve(n):
    return Fraction(1, 2)


def check(n):
    good, below = 0, 0                                    # below: ways for A to have fewer than b
    for b in range(1, n + 2):
        below += comb(n, b - 1)
        good += comb(n + 1, b) * below
    return Fraction(good, 2 ** (2 * n + 1))
