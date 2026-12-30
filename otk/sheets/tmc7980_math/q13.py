"""ข้อ 13 — One or three of the numbers are negative: x = 1 or −3, and 1 + 9 = 10.

``check`` tries all signs; n is the number of letters."""
from itertools import product
from math import prod

PARAMS = {'n': 3}
ANSWER = 10
VARIANTS = [{'n': 4}]


def solve(n=3):
    return sum((n - 2 * k) ** 2 for k in range(1, n + 1, 2))


def check(n=3):
    return sum(x * x for x in {sum(s) for s in product((1, -1), repeat=n) if prod(s) < 0})
