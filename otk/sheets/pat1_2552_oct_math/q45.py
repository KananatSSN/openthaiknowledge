"""ข้อ 45 — C(8, 6) = 28 ways to choose the 6 things and 2 ways to choose who gets them: 56.

``n`` and ``k`` are the 8 and 6. ``check`` gives each thing to one of the two."""
from itertools import product
from math import comb

PARAMS = {'n': 8, 'k': 6}
ANSWER = 56
VARIANTS = [{'n': 5, 'k': 3}, {'n': 6, 'k': 3}, {'n': 7, 'k': 1}]


def solve(n, k):
    return comb(n, k) * (1 if 2 * k == n else 2)


def check(n, k):
    return sum(sum(g) in (k, n - k) for g in product((0, 1), repeat=n))
