"""ข้อ 21 — the 8 squares left out are white, one in each row and column: odd rows use 4 columns and even rows the other 4, 4!·4! = 576.

``n`` is the 8. ``check`` lists the arrangements."""
from itertools import permutations
from math import factorial

PARAMS = {'n': 8}
ANSWER = 576
VARIANTS = [{'n': 2}, {'n': 4}, {'n': 6}]


def solve(n):
    return factorial(n // 2) ** 2


def check(n):
    return sum(all((r + c) % 2 for r, c in enumerate(p)) for p in permutations(range(n)))
