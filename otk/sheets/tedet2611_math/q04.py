"""ข้อ 4 — 140 − 105.

``check`` spends day by day; d is the 15 baht."""
PARAMS = {'d': 15}
ANSWER = 35
VARIANTS = [{'d': 18}]


def solve(d=15):
    return 140 - 7 * d


def check(d=15):
    left = 140
    for _ in range(7):
        left -= d
    return left

