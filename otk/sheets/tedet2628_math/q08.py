"""ข้อ 8 — 13 lychees and 8 rambutans.

``check`` tries the numbers; n is the 21."""
PARAMS = {'n': 21}
ANSWER = 8
VARIANTS = [{'n': 25}]


def solve(n=21):
    return n - (6 + 3 + 4)


def check(n=21):
    return next(r for r in range(n) if n - r - 6 - 3 == 4)

