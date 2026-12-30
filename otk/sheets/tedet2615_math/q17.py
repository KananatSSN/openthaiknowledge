"""ข้อ 17 — 23 + 113.

``check`` takes twice the first number and the difference; d is the 90."""
PARAMS = {'d': 90}
ANSWER = 136
VARIANTS = [{'d': 71}]


def solve(d=90):
    return 23 + (23 + d)


def check(d=90):
    return next(t for t in range(23, 500) if t - 23 - 23 == d)

