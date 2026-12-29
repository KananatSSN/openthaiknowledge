"""ข้อ 35 — 6·4 + 6·3 + 4·3 = 54 of the 78 pairs.

``check`` lists the pairs."""
from itertools import combinations

PARAMS = {'n': 13}
ANSWER = 54 / 78
VARIANTS = [{'n': 15}]


def solve(n=13):
    y = n - 10
    return (24 + 10 * y) / (n * (n - 1) / 2)


def check(n=13):
    c = list(combinations('r' * 6 + 'w' * 4 + 'y' * (n - 10), 2))
    return sum(a != b for a, b in c) / len(c)
