"""ข้อ 40 — White, red, blue or red, blue, white: 2 of the 8 results.

``check`` lists the results."""
from itertools import product

PARAMS = {'third': 'BW'}                        # the sides of the third coin
ANSWER = 0.25
VARIANTS = [{'third': 'GG'}]                    # green on both sides


def solve(third='BW'):
    pairs = (('W', 'B'), ('W', 'R'), ('R', 'B'), ('R', 'R'))
    return sum(a != b and c not in (a, b) for a, b in pairs for c in third) / 8


def check(third='BW'):
    rows = list(product('WR', 'BR', third))
    return sum(len(set(r)) == 3 for r in rows) / len(rows)
