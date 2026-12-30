"""ข้อ 8 — The cells are named, so 4! = 24.

``check`` lists the colourings; n is the number of colours."""
from itertools import product

PARAMS = {'n': 4}
ANSWER = 24
VARIANTS = [{'n': 5}]


def solve(n=4):
    return n * (n - 1) * (n - 2) * (n - 3)


def check(n=4):
    return sum(len(set(c)) == 4 for c in product(range(n), repeat=4))

