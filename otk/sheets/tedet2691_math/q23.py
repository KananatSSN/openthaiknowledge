"""ข้อ 23 — 15 days, 330 − 285.

``check`` reads day by day; p is the number of pages."""
PARAMS = {'p': 330}
ANSWER = 45
VARIANTS = [{'p': 396}]


def solve(p=330):
    return p - 19 * (p // 22)


def check(p=330):
    first = second = p
    while first > 0:
        first -= 22
        second -= 19
    return second

