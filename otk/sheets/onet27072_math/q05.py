"""ข้อ 5 — One part is 7500, and 7 − 4 = 3 parts are 22500.

``check`` finds the two salaries; p is the 15000."""
PARAMS = {'p': 15000}
ANSWER = 22500
VARIANTS = [{'p': 18000}]


def solve(p=15000):
    return 3 * p // 2


def check(p=15000):
    part = next(v for v in range(1, p + 1) if 2 * v == p)
    return part * 7 - part * 4

