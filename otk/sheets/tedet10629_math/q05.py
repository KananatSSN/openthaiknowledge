"""ข้อ 5 — 21 − 15.

``check`` tries the number; n is the number of pupils."""
PARAMS = {'n': 21}
ANSWER = 6
VARIANTS = [{'n': 23}]


def solve(n=21):
    return n - 7 - 5 - 3


def check(n=21):
    return next(x for x in range(n + 1) if 7 + 5 + x + 3 == n)

