"""ข้อ 12 — 9 = 7 + 2.

``check`` tries the numbers; s is the 9."""
PARAMS = {'s': 9}
ANSWER = 7
VARIANTS = [{'s': 8}]


def solve(s=9):
    return s - 2


def check(s=9):
    return next(v for v in range(18) if 17 - v - 2 == 17 - s)

