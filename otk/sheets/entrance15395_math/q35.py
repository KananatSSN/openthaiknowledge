"""ข้อ 35 — The choices for f(1), …, f(5) are 4, 3, 3, 2 and 1.

``check`` lists the functions."""
from itertools import product

PARAMS = {'n': 5}
ANSWER = 72
VARIANTS = [{'n': 4}]


def solve(n=5):
    p = 1
    for x in range(1, n + 1):
        p *= n - x + (3 <= x)
    return p


def check(n=5):
    return sum(all(v > x or v == 3 for x, v in enumerate(f, 1)) for f in product(range(1, n + 1), repeat=n))
