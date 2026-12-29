"""ข้อ 29 — (2⁵ − 1)(2⁴ − 1) = 31 · 15 = 465 ways.

``check`` lists the purchases."""
from itertools import product

PARAMS = {'shirts': 5, 'trousers': 4}
ANSWER = 465
VARIANTS = [{'shirts': 3}, {'trousers': 6}, {'shirts': 2, 'trousers': 7}]


def solve(shirts=5, trousers=4):
    return (2 ** shirts - 1) * (2 ** trousers - 1)


def check(shirts=5, trousers=4):
    return sum(any(b[:shirts]) and any(b[shirts:]) for b in product((0, 1), repeat=shirts + trousers))
