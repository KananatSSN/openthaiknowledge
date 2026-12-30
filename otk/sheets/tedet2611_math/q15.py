"""ข้อ 15 — 25 before Jamie, Jamie and 34 behind.

``check`` tries the lengths; b is the 35."""
PARAMS = {'b': 35}
ANSWER = 60
VARIANTS = [{'b': 41}]


def solve(b=35):
    return 26 + b - 1


def check(b=35):
    return next(n for n in range(1, 200) if n - 26 == b - 1)

