"""ข้อ 13 — 4 · 0.6 · 0.4³ = 0.1536.

``check`` lists the 10⁴ draws; green is the number of green balls."""
from itertools import product

PARAMS = {'green': 6}
ANSWER = 0.1536
VARIANTS = [{'green': 5}]


def solve(green=6):
    p = green / 10
    return 4 * p * (1 - p) ** 3


def check(green=6):
    return sum(sum(b < green for b in t) == 1 for t in product(range(10), repeat=4)) / 10 ** 4
