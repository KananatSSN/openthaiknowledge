"""ข้อ 17 — 24 days of work for one person.

``check`` does the work day by day; n is the 4 people."""
PARAMS = {'n': 4}
ANSWER = 6
VARIANTS = [{'n': 6}]


def solve(n=4):
    return 3 * 8 // n


def check(n=4):
    left, days = 3 * 8, 0
    while left > 0:
        left -= n
        days += 1
    return days if left == 0 else None

