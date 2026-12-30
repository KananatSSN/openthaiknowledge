"""ข้อ 14 — 7,000 − 6,600.

``check`` puts the things in one by one; t is the tablet's 620 g."""
PARAMS = {'t': 620}
ANSWER = 400
VARIANTS = [{'t': 540}]


def solve(t=620):
    return 7000 - (2250 + 3730 + t)


def check(t=620):
    return next(g for g in range(7000) if 2250 + 3730 + t + g == 7000)

