"""ข้อ 4 — 7 parts of 60: 3 parts are 180.

``check`` tries the amounts; s is the 420."""
PARAMS = {'s': 420}
ANSWER = 180
VARIANTS = [{'s': 350}]


def solve(s=420):
    return s * 3 // 7


def check(s=420):
    return next(a for a in range(s) if 4 * a == 3 * (s - a))

