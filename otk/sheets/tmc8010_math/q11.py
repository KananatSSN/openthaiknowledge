"""ข้อ 11 — The last two throws are ones, so the product comes from three throws; 112 contains 7.

``check`` lists all throws; the number of throws before the ones is the parameter."""
from itertools import product
from math import prod

PARAMS = {'n': 3}
ANSWER = (112,)
VARIANTS = [{'n': 2}]


def solve(n=3):
    values = {1}
    for _ in range(n):
        values = {v * d for v in values for d in range(1, 7)}
    return tuple(v for v in (96, 108, 112, 120, 150) if v not in values)


def check(n=3):
    values = {prod(t) for t in product(range(1, 7), repeat=n + 2) if prod(t[:n]) == prod(t)}
    return tuple(v for v in (96, 108, 112, 120, 150) if v not in values)
