"""ข้อ 34 — 2⁵ − 2 = 30.

``n`` is the size of A. ``check`` lists the functions."""
from itertools import product

PARAMS = {'n': 5}
ANSWER = 30
VARIANTS = [{'n': 1}, {'n': 3}, {'n': 8}]


def solve(n):
    return 2 ** n - 2


def check(n):
    return sum(set(f) == {'a', 'b'} for f in product('ab', repeat=n))
