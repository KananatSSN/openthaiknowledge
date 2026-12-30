"""ข้อ 12 — 49 days after the first visit the father is free, so 3 · 300.

``check`` counts the days one by one; d is the first visit (month, day)."""
PARAMS = {'d': (11, 10)}
ANSWER = 900
VARIANTS = [{'d': (10, 10)}]


def solve(d=(11, 10)):
    days = (30 - d[1]) + 29 if d[0] == 11 else (31 - d[1]) + 30 + 29
    return 300 * (4 - (days <= 60))


def check(d=(11, 10)):
    size = {10: 31, 11: 30, 12: 31}
    month, day = d
    free = False
    for _ in range(60):
        day += 1
        if day > size[month]:
            month, day = month % 12 + 1, 1
            size.setdefault(1, 31)
        free = free or (month, day) == (12, 29)
    return sum(300 for person in range(4) if person or not free)

