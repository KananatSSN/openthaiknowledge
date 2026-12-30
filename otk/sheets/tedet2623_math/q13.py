"""ข้อ 13 — The steps are 210: 219, 429, 639, 849.

``check`` tries the digits; b is the last number."""
from itertools import product

PARAMS = {'b': 849}
ANSWER = 219
VARIANTS = [{'b': 829}]


def solve(b=849):
    step = (b - 429) // 2
    return (429 - step) // 10 * 10 + (429 + step) % 10


def check(b=849):
    for v, e, d in product(range(10, 100), range(10), range(10)):
        row = (10 * v + 9, 429, 600 + 10 * e + d, b)
        if len({y - x for x, y in zip(row, row[1:])}) == 1:
            return 10 * v + d
    return None

