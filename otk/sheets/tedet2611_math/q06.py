"""ข้อ 6 — 24 + 48.

``check`` sticks sheet by sheet; h is the 6 hearts on a sheet."""
PARAMS = {'h': 6}
ANSWER = 72
VARIANTS = [{'h': 5}]


def solve(h=6):
    return 6 * 4 + 8 * h


def check(h=6):
    return sum([4] * 6 + [h] * 8)

