"""ข้อ 12 — 15 − 10 = 5.

``check`` tries the numbers; a is the 3 put on."""
PARAMS = {'a': 3}
ANSWER = 10
VARIANTS = [{'a': 5}]


def solve(a=3):
    return 7 + a


def check(a=3):
    return next(v for v in range(50) if 12 + a - v == 12 - 7)

