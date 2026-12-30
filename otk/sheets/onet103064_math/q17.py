"""ข้อ 17 — 1449 − 400 − 150 = 899.

``check`` tries p; s is the 1449."""
PARAMS = {'s': 1449}
ANSWER = 899
VARIANTS = [{'s': 1020}]


def solve(s=1449):
    return s - 550


def check(s=1449):
    return next(p for p in range(2000) if 4 * 100 + 3 * 50 + p == s)

