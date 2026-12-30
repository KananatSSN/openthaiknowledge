"""ข้อ 16 — 40 is 4 more than 36.

``check`` tries the numbers; b is the 36."""
PARAMS = {'b': 36}
ANSWER = 4
VARIANTS = [{'b': 33}]


def solve(b=36):
    return 40 - b


def check(b=36):
    return next(v for v in range(41) if 45 + b == 45 + 40 - v)

