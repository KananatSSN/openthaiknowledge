"""ข้อ 9 — 48 ÷ 8.

``check`` hands out pencils round by round; d is the 4 dozen."""
PARAMS = {'d': 4}
ANSWER = 6
VARIANTS = [{'d': 6}]


def solve(d=4):
    return 12 * d // 8


def check(d=4):
    left, each = sum([12] * d), 0
    while left:
        left -= 8
        each += 1
    return each

