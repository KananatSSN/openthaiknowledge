"""ข้อ 12 — 14 − 11.

``check`` tries the numbers; g is the 5 for green."""
PARAMS = {'g': 5}
ANSWER = 3
VARIANTS = [{'g': 6}]


def solve(g=5):
    return 14 - 2 - g - 4


def check(g=5):
    return next(p for p in range(15) if 2 + g + 4 + p == 14)

