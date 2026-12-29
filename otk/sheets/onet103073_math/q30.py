"""ข้อ 30 — 4 branches for จุก and 3 for ปอ: 12.

``check`` lists the choices."""
from itertools import product

PARAMS = {'branches': 4, 'people': 2}
ANSWER = 12
VARIANTS = [{'branches': 6}, {'people': 3}, {'branches': 5, 'people': 3}]


def solve(branches=4, people=2):
    out = 1
    for i in range(people):
        out *= branches - i
    return out


def check(branches=4, people=2):
    return sum(len(set(c)) == people for c in product(range(branches), repeat=people))
