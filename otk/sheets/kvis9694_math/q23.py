"""ข้อ 4.4 — guessing 4-choice questions, the first right answer is question k = 3: (3/4)²(1/4) = 9/64.

The answer is the probability. ``check`` lists the answer patterns of the first k questions.
"""

from fractions import Fraction
from itertools import product

PARAMS = {"k": 3, "c": 4}
ANSWER = 9 / 64
VARIANTS = [{"k": 1}, {"k": 5}, {"c": 3}]
TOL = 1e-12


def solve(k=3, c=4):
    return float(Fraction(c - 1, c) ** (k - 1) * Fraction(1, c))


def check(k=3, c=4):
    t = list(product(range(c), repeat=k))
    return sum(1 for x in t if 0 not in x[:-1] and x[-1] == 0) / len(t)
