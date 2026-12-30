"""ข้อ 3 — 2,385 − 1,395.

``check`` tries David's money; d is the 835."""
PARAMS = {'d': 835}
ANSWER = 990
VARIANTS = [{'d': 815}]


def solve(d=835):
    return 1550 + d - 1395


def check(d=835):
    return next(v for v in range(3000) if v + 1395 - d == 1550)

