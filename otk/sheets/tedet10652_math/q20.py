"""ข้อ 20 — 40 minutes more are as much again.

``check`` tries the time; s is the minute of the first start after 2."""
PARAMS = {'s': 20}
ANSWER = 40
VARIANTS = [{'s': 35}]


def solve(s=20):
    return 60 - s


def check(s=20):
    return next(x for x in range(1, 600) if 60 - s + x == 2 * x)

