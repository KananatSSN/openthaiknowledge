"""ข้อ 8 — 4 · 8 · 6 = 192.

``check`` fills with metre cubes; w is the 4."""
from itertools import product

PARAMS = {'w': 4}
ANSWER = 192
VARIANTS = [{'w': 2}]


def solve(w=4):
    return w * 2 * w * 3 * w // 2


def check(w=4):
    length = 2 * w
    depth = length * 3 // 4
    return sum(1 for _ in product(range(w), range(length), range(depth)))

