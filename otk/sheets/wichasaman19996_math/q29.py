"""ข้อ 29 — 4⁴ = 256 four-digit strings use 1–4, and 3⁴ = 81 of them avoid 3, so 175 contain a 3.

The answer is how many contain the digit at least once. ``check`` lists every number."""

from itertools import product

PARAMS = {'digits': (1, 2, 3, 4), 'length': 4, 'must': 3}
ANSWER = 175
VARIANTS = [{'length': 3}, {'digits': (1, 2, 3, 4, 5, 6)}, {'digits': (3, 7), 'length': 5}]


def solve(digits=(1, 2, 3, 4), length=4, must=3):
    n = len(digits)
    return n ** length - (n - 1) ** length


def check(digits=(1, 2, 3, 4), length=4, must=3):
    return sum(1 for t in product(digits, repeat=length) if must in t)
