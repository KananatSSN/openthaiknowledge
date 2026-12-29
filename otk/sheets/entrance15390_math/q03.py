"""ข้อ 3 — 2 choices for each of −2, −1, 1, 2 and 5 for 0.

``check`` lists all the functions."""
from itertools import product

PARAMS = {'n': 2}                               # A = {−n, …, n}
ANSWER = 80
VARIANTS = [{'n': 1}]


def solve(n=2):
    return n ** (2 * n) * (2 * n + 1)


def check(n=2):
    A = range(-n, n + 1)
    return sum(all(v > 0 if x < 0 else v < 0 if x > 0 else True for x, v in zip(A, f)) for f in product(A, repeat=2 * n + 1))
