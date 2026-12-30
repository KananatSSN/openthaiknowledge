"""ข้อ 12 — A + B = 13, C = 9 and D = 6.

``check`` tries the digits; m is the 2 in the right column."""
from itertools import product

PARAMS = {'m': 2}
ANSWER = 10
VARIANTS = [{'m': 3}]


def solve(m=2):
    ab = 17 - 4
    c = 17 - 8
    d = 17 - m - c
    return ab + d - c


def check(m=2):
    found = {a + b + d - c for a, b, c, d in product(range(1, 10), repeat=4) if a + b + 4 == 4 + 4 + c == d + m + c == 17}
    return found.pop() if len(found) == 1 else None

