"""ข้อ 20 — 14 days, 350 − 308.

``check`` reads day by day; p is the number of pages."""
PARAMS = {'p': 350}
ANSWER = 42
VARIANTS = [{'p': 300}]


def solve(p=350):
    return p - 22 * (p // 25)


def check(p=350):
    first = second = p
    while first > 0:
        first -= 25
        second -= 22
    return second

