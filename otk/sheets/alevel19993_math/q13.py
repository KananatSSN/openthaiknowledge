"""ข้อ 13 — 9 of the 24 orders leave everyone with another's phone: 3/8.

``check`` lists the orders."""
from fractions import Fraction
from itertools import permutations
from math import factorial

PARAMS = {'n': 4}
ANSWER = Fraction(3, 8)
VARIANTS = [{'n': 3}, {'n': 5}, {'n': 6}]


def solve(n=4):
    return sum(Fraction((-1) ** k, factorial(k)) for k in range(n + 1))


def check(n=4):
    orders = list(permutations(range(n)))
    return Fraction(sum(all(i != p for i, p in enumerate(o)) for o in orders), len(orders))
