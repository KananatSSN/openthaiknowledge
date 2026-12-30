"""ข้อ 2 — 18 − 6 − 3.

``check`` places the lines; d is the distance between A and D."""
PARAMS = {'d': 18}
ANSWER = 9
VARIANTS = [{'d': 20}]


def solve(d=18):
    return d - 6 - 3


def check(d=18):
    b, c = 6, d - 3
    assert b < c
    return len(range(b, c))

