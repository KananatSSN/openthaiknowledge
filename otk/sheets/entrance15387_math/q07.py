"""ข้อ 7 — 2⁷ functions less the two constant ones.

``check`` lists the functions."""
from itertools import product

PARAMS = {'a': 7, 'b': 2}
ANSWER = 126
VARIANTS = [{'a': 5}, {'a': 5, 'b': 3}]


def solve(a=7, b=2):
    return {2: 2 ** a - 2, 3: 3 ** a - 3 * 2 ** a + 3}[b]


def check(a=7, b=2):
    return sum(len(set(f)) == b for f in product(range(b), repeat=a))
