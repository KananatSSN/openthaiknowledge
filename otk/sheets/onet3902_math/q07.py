"""ข้อ 7 — 1100/30 = 36.7, so 37 days.

``check`` lets it grow day by day; m is the 11."""
PARAMS = {'m': 11}
ANSWER = 37
VARIANTS = [{'m': 12}]


def solve(m=11):
    return 100 * m // 30 + 1


def check(m=11):
    height, n = 0, 0
    while height <= 100 * m:
        height, n = height + 30, n + 1
    return n

