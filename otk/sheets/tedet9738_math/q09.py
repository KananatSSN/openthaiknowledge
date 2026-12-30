"""ข้อ 9 — 45 − 34.

``check`` adds the differences from the mean; m is the mean."""
PARAMS = {'m': 9}
ANSWER = 11
VARIANTS = [{'m': 8}]


def solve(m=9):
    return 5 * m - (9 + 8 + 7 + 10)


def check(m=9):
    return m + sum(m - x for x in (9, 8, 7, 10))

