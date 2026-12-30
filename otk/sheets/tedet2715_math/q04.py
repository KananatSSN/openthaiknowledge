"""ข้อ 4 — 15 − 6.

``check`` tries the distance; d is the distance of A and C."""
PARAMS = {'d': 15}
ANSWER = 9
VARIANTS = [{'d': 17}]


def solve(d=15):
    return d - 6


def check(d=15):
    return next(x for x in range(1, d) if 6 + x == d)

