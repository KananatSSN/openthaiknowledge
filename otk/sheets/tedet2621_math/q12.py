"""ข้อ 12 — 56 − 38.

``check`` counts the days one by one; d is the 3 days."""
PARAMS = {'d': 3}
ANSWER = 18
VARIANTS = [{'d': 5}]


def solve(d=3):
    return 8 * 7 - (5 * 7 + d)


def check(d=3):
    weeks, days, n = 5, d, 0
    while weeks < 8:
        days += 1
        n += 1
        if days == 7:
            weeks, days = weeks + 1, 0
    return n

