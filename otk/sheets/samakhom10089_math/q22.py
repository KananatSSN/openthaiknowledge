"""ข้อ 22 — det A = 2y − x² > 0 holds for 4 + 4 + 2 = 10 of the 25 pairs: 2/5.

``check`` lists the pairs; top is the largest number."""
from itertools import product

PARAMS = {'top': 4}
ANSWER = 2 / 5
VARIANTS = [{'top': 6}]


def solve(top=4):
    return sum(max(0, top - x * x // 2) for x in range(top + 1)) / (top + 1) ** 2


def check(top=4):
    pairs = list(product(range(top + 1), repeat=2))
    return sum(x * (-x) - y * (-2) > 0 for x, y in pairs) / len(pairs)
