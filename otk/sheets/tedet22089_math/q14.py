"""ข้อ 14 — 34 − 11 foreign men − 2 boys.

``check`` tries the number; t is the number of Thai people."""
PARAMS = {'t': 30}
ANSWER = 21
VARIANTS = [{'t': 32}]


def solve(t=30):
    return 34 - (52 - t) // 2 - 2


def check(t=30):
    return next(x for x in range(53) if x + 2 + (52 - t) / 2 == 34)

