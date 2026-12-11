"""ข้อ 10 — each guess is wrong with probability 4/5, independently: (4/5)⁵.

The answer is P(all n guesses wrong) with c choices each. ``check`` enumerates every answer sheet."""

from fractions import Fraction
from itertools import product

PARAMS = {'n': 5, 'c': 5}
ANSWER = Fraction(4, 5) ** 5
VARIANTS = [{'n': 3}, {'c': 4}, {'n': 4, 'c': 3}]


def solve(n=5, c=5):
    return Fraction(c - 1, c) ** n


def check(n=5, c=5):
    sheets = list(product(range(c), repeat=n))          # choice 0 is the right one
    return Fraction(sum(1 for s in sheets if 0 not in s), len(sheets))
