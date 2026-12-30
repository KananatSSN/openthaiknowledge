"""ข้อ 8 — 24 ÷ 3.

``check`` tries the numbers; n is the 24."""
PARAMS = {'n': 24}
ANSWER = 8
VARIANTS = [{'n': 27}]


def solve(n=24):
    return n // 3


def check(n=24):
    return next(v for v in range(n) if v + v + v == n)

