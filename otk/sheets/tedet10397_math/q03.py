"""ข้อ 3 — 430, 280 and 320.

``check`` adds pictures; t is the total."""
PARAMS = {'t': 1550}
ANSWER = 520
VARIANTS = [{'t': 1650}]


def solve(t=1550):
    return t - 430 - 280 - 320


def check(t=1550):
    return next(x for x in range(0, t, 10) if 100 * (4 + 2 + 3) + 10 * (3 + 8 + 2) + x == t)

