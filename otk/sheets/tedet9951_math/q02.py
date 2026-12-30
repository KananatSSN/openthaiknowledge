"""ข้อ 2 — 2,660 ml in a week.

``check`` drinks day by day; d is the milk for a day."""
PARAMS = {'d': 380}
ANSWER = 340
VARIANTS = [{'d': 320}]


def solve(d=380):
    return 3000 - 7 * d


def check(d=380):
    left = 3000
    for _ in range(7):
        left -= d
    return left

