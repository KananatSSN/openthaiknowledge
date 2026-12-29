"""ข้อ 25 — Two heads on average: 2·3 − 5 = 1 baht.

``check`` averages over the 16 results."""
from itertools import product

PARAMS = {'prize': 3}
ANSWER = 1
VARIANTS = [{'prize': 2}]


def solve(prize=3):
    return 4 * 0.5 * prize - 5


def check(prize=3):
    rows = list(product((0, 1), repeat=4))
    return sum(prize * sum(r) - 5 for r in rows) / len(rows)
