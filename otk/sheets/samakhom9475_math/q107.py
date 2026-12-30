"""ข้อ 107 — Eldest and youngest count as one: 3⁵ − 3 · 2⁵ + 3 = 150.

``check`` lists all choices; n is the number of children."""
from itertools import product

PARAMS = {'n': 6}
ANSWER = 150
VARIANTS = [{'n': 5}]


def solve(n=6):
    return 3 ** (n - 1) - 3 * 2 ** (n - 1) + 3


def check(n=6):
    return sum(t[0] == t[-1] and len(set(t)) == 3 for t in product(range(3), repeat=n))
