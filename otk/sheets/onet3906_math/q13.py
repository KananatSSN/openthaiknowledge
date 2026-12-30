"""ข้อ 13 — Bought for 4200, profit 1050: 25 %.

``check`` tries the percentages; d is the 20."""
PARAMS = {'d': 20}
ANSWER = 25
VARIANTS = [{'d': 50}]


def solve(d=20):
    return 100 * d / (100 - d)


def check(d=20):
    cost = 5250 * (100 - d) // 100
    return next(p for p in range(1000) if cost * (100 + p) == 5250 * 100)

