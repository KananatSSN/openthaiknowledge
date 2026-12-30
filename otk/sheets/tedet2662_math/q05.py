"""ข้อ 5 — 56 ÷ 8.

``check`` hands the oranges out; m is the 30."""
PARAMS = {'m': 30}
ANSWER = 7
VARIANTS = [{'m': 38}]


def solve(m=30):
    return (26 + m) // 8


def check(m=30):
    left, each = 26 + m, 0
    while left >= 8:
        left -= 8
        each += 1
    return each if left == 0 else None

