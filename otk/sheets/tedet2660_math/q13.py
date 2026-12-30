"""ข้อ 13 — 25 − 18.

``check`` tries the numbers; n is the 25."""
PARAMS = {'n': 25}
ANSWER = 7
VARIANTS = [{'n': 27}]


def solve(n=25):
    return n - 6 - 8 - 4


def check(n=25):
    return next(v for v in range(n) if 6 + 8 + 4 + v == n)

