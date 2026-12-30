"""ข้อ 20 — 41 days after 5 June.

``check`` walks through the calendar; n is the 6 weeks."""
PARAMS = {'n': 6}
ANSWER = 16
VARIANTS = [{'n': 5}]


def solve(n=6):
    return 5 + 7 * n - 1 - 30


def check(n=6):
    day, month = 5, 6
    for _ in range(7 * n - 1):
        day += 1
        if day > {6: 30, 7: 31}[month]:
            day, month = 1, month + 1
    return day

