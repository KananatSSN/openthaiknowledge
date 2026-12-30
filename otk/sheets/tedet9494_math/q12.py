"""ข้อ 12 — 53 boys and 49 girls.

``check`` tries the number; d is the difference."""
PARAMS = {'d': 4}
ANSWER = 12
VARIANTS = [{'d': 6}]


def solve(d=4):
    return 13 + 12 + 14 + 10 + d - 17 - 10 - 14


def check(d=4):
    return next(x for x in range(99) if (17 - 13) + (10 - 12) + (x - 14) + (14 - 10) == d)

