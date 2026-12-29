"""ข้อ 3 — the product folds to log₂(n + 2) = 7.

``check`` multiplies the logarithms one at a time."""
from math import log

PARAMS = {'value': 7}
ANSWER = 126
VARIANTS = [{'value': 5}, {'value': 8}]


def solve(value=7):
    return 2 ** value - 2


def check(value=7):
    p, n = 1.0, 0
    while p < value - 1e-9:
        n += 1
        p *= log(n + 2) / log(n + 1)
    return n
