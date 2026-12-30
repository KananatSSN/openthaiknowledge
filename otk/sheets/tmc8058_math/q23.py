"""ข้อ 23 — 3 choices for f(1) and 2 for each later value: 3 · 2⁴ = 48.

``check`` lists all functions; n is the size of A."""
from itertools import product

PARAMS = {'n': 5}
ANSWER = 48
VARIANTS = [{'n': 6}]


def solve(n=5):
    return 3 * 2 ** (n - 1)


def check(n=5):
    return sum(all(a != b for a, b in zip(f, f[1:])) for f in product((1, 2, 3), repeat=n))
