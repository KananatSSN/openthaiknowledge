"""ข้อ 6 — 2⁵ functions less the 2 that miss a value.

``check`` lists them."""
from itertools import product

PARAMS = {'n': 5}
ANSWER = 30
VARIANTS = [{'n': 4}, {'n': 6}]


def solve(n=5):
    return 2 ** n - 2


def check(n=5):
    return sum(len(set(f)) == 2 for f in product('ab', repeat=n))
