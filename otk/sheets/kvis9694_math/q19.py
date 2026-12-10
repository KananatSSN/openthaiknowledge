"""ข้อ 4.1.1 — two 4-choice questions guessed: exactly one right in C(2, 1)·1·3 = 6 of the answer patterns.

The answer is the count. ``check`` lists all answer pairs (choice 0 right).
"""

from itertools import product
from math import comb

PARAMS = {"Q": 2, "c": 4}
ANSWER = 6
VARIANTS = [{"Q": 3}, {"c": 5}, {"Q": 4, "c": 2}]


def solve(Q=2, c=4):
    return comb(Q, 1) * (c - 1) ** (Q - 1)


def check(Q=2, c=4):
    return sum(1 for t in product(range(c), repeat=Q) if t.count(0) == 1)
