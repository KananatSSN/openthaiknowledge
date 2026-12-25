"""ข้อ 43 — no colour can be used more than 5 times, so the supply never matters: 3⁷ − 3·2⁷ + 3 = 1806.

There are ``n`` places and ``colours`` colours. ``check`` lists every row."""
from itertools import product
from math import comb

PARAMS = {'n': 7, 'colours': 3}
ANSWER = 1806
VARIANTS = [{'n': 5}, {'n': 6}, {'colours': 4}]


def solve(n, colours):
    return sum((-1) ** j * comb(colours, j) * (colours - j) ** n for j in range(colours))


def check(n, colours):
    return sum(len(set(row)) == colours for row in product(range(colours), repeat=n))
