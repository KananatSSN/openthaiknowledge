"""ข้อ 27 — 7 with 7, 8 or 9, and 8 or 9 with any digit.

``check`` tests all pairs; n is the number on the left."""
from itertools import product

PARAMS = {'n': 275936054}
ANSWER = 23
VARIANTS = [{'n': 265936054}]


def solve(n=275936054):
    return sum(205930051 + 10000000 * a + 1000 * b > n for a in range(10) for b in range(10))


def check(n=275936054):
    return sum(int(f'2{a}593{b}051') > n for a, b in product(range(10), repeat=2))

