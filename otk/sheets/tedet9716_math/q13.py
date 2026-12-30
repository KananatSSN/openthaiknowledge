"""ข้อ 13 — 2 fencers are over 90, so there are 30 fencers and 20 artists: 20 − 15.

``check`` fills the hidden bars; d is the 10 pupils."""
PARAMS = {'d': 10}
ANSWER = 5
VARIANTS = [{'d': 7}]


def solve(d=10):
    return 1 + 5 + 8 + 10 + 4 + 2 - d - 15


def check(d=10):
    fence, art = [1, 5, 8, 10, 4], [2, 1, 8, 3, 1]
    return next(y for x in range(40) for y in range(40) if x == art[-1] + 1 and sum(fence) + x == sum(art) + y + d)

