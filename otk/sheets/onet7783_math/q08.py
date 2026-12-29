"""ข้อ 8 — 6 + 12 + 24 + … (8 plantings) = 6 + 12(2⁸ − 1) = 3,066 trees.

``check`` plants year by year."""

PARAMS = {'start': 6, 'first': 12, 'years': 8}
ANSWER = 3066
VARIANTS = [{'years': 5}, {'start': 10}, {'first': 20, 'years': 6}]


def solve(start=6, first=12, years=8):
    return start + first * (2 ** years - 1)


def check(start=6, first=12, years=8):
    plant = first
    for _ in range(years):
        start, plant = start + plant, plant * 2
    return start
