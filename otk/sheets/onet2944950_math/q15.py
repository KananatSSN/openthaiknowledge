"""ข้อ 15 — X = 54 − 42 = 12, so 6 + 5 = 11.

``check`` tries the marks; m is the 9."""
PARAMS = {'m': 9}
ANSWER = 11
VARIANTS = [{'m': 10}]


def solve(m=9):
    return (6 * m - 42) / 2 + 5


def check(m=9):
    return next(x / 2 + 5 for x in range(100) if (4 + 8 + x + 8 + 9 + 13) / 6 == m)

