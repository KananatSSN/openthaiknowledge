"""ข้อ 28 — 1 + 6 + 10 ways with none, one and two pairs.

``check`` lays the tiles column by column; n is the length 7."""
from math import comb

PARAMS = {'n': 7}
ANSWER = 17
VARIANTS = [{'n': 8}]


def solve(n=7):
    return sum(comb(n - k, k) for k in range(3))


def check(n=7):
    def lay(left, pairs):
        if left == 0:
            return 1
        return lay(left - 1, pairs) + (lay(left - 2, pairs - 1) if left > 1 and pairs else 0)
    return lay(n, 2)

