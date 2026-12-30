"""ข้อ 65 — C(7, 2) · C(9, 2) = 21 · 36 = 756.

``check`` lists the exchanges; the parameters are the numbers of books."""
from itertools import combinations
from math import comb

PARAMS = {'a': 7, 'b': 9}
ANSWER = 756
VARIANTS = [{'a': 5, 'b': 6}]


def solve(a=7, b=9):
    return comb(a, 2) * comb(b, 2)


def check(a=7, b=9):
    start = frozenset(range(a))
    after = {start - set(x) | set(y) for x in combinations(range(a), 2) for y in combinations(range(a, a + b), 2)}
    return len(after)
