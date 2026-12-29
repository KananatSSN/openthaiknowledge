"""ข้อ 46 — ac ≠ 0: (4/5)².

``check`` lists the matrices."""
from itertools import product

PARAMS = {'m': 2}                               # the entries run from −m to m
ANSWER = 0.64
VARIANTS = [{'m': 1}]


def solve(m=2):
    return (2 * m / (2 * m + 1)) ** 2


def check(m=2):
    v = list(product(range(-m, m + 1), repeat=3))
    return sum(a * c - b * 0 != 0 for a, b, c in v) / len(v)
