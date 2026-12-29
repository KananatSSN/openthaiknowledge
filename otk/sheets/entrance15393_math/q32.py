"""ข้อ 32 — 3⁶ − 3·2⁶ + 3 = 540: every job gets somebody.

``check`` lists the assignments."""
from itertools import product

PARAMS = {'n': 6}
ANSWER = 540
VARIANTS = [{'n': 5}]


def solve(n=6):
    return 3 ** n - 3 * 2 ** n + 3


def check(n=6):
    return sum(len(set(p)) == 3 for p in product(range(3), repeat=n))
