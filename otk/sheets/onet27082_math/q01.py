"""ข้อ 1 — Guava : grape : orange = 3 : 5 : 9; 4 parts are 480, so all 17 parts are 2040.

``check`` tries the parts; d is the 480."""
PARAMS = {'d': 480}
ANSWER = 2040
VARIANTS = [{'d': 320}]


def solve(d=480):
    return d // 4 * 17


def check(d=480):
    return next(g + 5 * g // 3 + 3 * g for g in range(3, 5000, 3) if 3 * g - 5 * g // 3 == d)

