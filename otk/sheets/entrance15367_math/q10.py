"""ข้อ 10 — the four sets leave 5, 4, 3 and 2 values.

``check`` lists every function."""
from itertools import product
from math import prod

PARAMS = {'n': 6, 'sets': 4}
ANSWER = 120
VARIANTS = [{'n': 5}, {'sets': 3}]


def solve(n=6, sets=4):
    return prod(n - k for k in range(1, sets + 1))


def check(n=6, sets=4):
    B = [set(range(1, k + 1)) for k in range(1, sets + 1)]
    return sum(all(v not in x for v, x in zip(f, B)) for f in product(range(1, n + 1), repeat=sets))
