"""ข้อ 15 — 33 = 39 − 11 + 5.

``check`` tries the numbers; c is the 5."""
PARAMS = {'c': 5}
ANSWER = 11
VARIANTS = [{'c': 8}]


def solve(c=5):
    return 39 + c - (42 - 9)


def check(c=5):
    return next(v for v in range(40) if 39 - v + c == 42 - 9)

