"""ข้อ 8 — at least one of the first four, any two of the second four.

``check`` lists every choice of the eight questions."""
from itertools import product
from math import comb

PARAMS = {'n': 4, 'k': 2}
ANSWER = 90
VARIANTS = [{'n': 5}, {'k': 3}]


def solve(n=4, k=2):
    return (2 ** n - 1) * comb(n, k)


def check(n=4, k=2):
    return sum(any(pick[:n]) and sum(pick[n:]) == k for pick in product((0, 1), repeat=2 * n))
