"""ข้อ 12 — 3 on each of the 12 edges.

``check`` looks at every small cube; n is the 5."""
from itertools import product

PARAMS = {'n': 5}
ANSWER = 36
VARIANTS = [{'n': 6}]


def solve(n=5):
    return 12 * (n - 2)


def check(n=5):
    return sum(1 for p in product(range(n), repeat=3) if sum(v in (0, n - 1) for v in p) == 2)

