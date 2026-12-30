"""ข้อ 1 — 44 + 34 − 49.

``check`` keeps the account; m is the 34 million more."""
PARAMS = {'m': 34}
ANSWER = 29
VARIANTS = [{'m': 25}]


def solve(m=34):
    return 44 + m - 49


def check(m=34):
    account = [44, -49, m]
    left = 0
    for v in account:
        left += v
    return left

