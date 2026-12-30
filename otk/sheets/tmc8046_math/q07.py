"""ข้อ 7 — 1 · 2 · … · 10 = 10! = 3628800.

``check`` reads the Roman numbers; count is how many of them are multiplied."""
from math import factorial

PARAMS = {'count': 10}
ANSWER = 3628800
VARIANTS = [{'count': 7}]


def solve(count=10):
    return factorial(count)


def check(count=10):
    one, product = {'I': 1, 'V': 5, 'X': 10}, 1
    for text in ('I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X')[:count]:
        v = [one[c] for c in text]
        product *= sum(-a if a < b else a for a, b in zip(v, v[1:] + [0]))
    return product

