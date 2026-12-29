"""ข้อ 36 — 60 people use A or B, so B has 60 − 40 + 15 = 35.

``check`` tries the number who use B only."""
PARAMS = {'other': 10}
ANSWER = 35
VARIANTS = [{'other': 20}]


def solve(other=10):
    return 70 - other - 40 + 15


def check(other=10):
    return next(b + 15 for b in range(71) if (40 - 15) + 15 + b + other == 70)
