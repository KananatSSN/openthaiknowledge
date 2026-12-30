"""ข้อ 9 — 300 + 8.

``check`` lays out the metres; m is the 3 metres."""
PARAMS = {'m': 3}
ANSWER = 308
VARIANTS = [{'m': 5}]


def solve(m=3):
    return 100 * m + 8


def check(m=3):
    return sum([100] * m) + 8

