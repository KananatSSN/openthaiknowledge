"""ข้อ 12 — There are 7 weekdays, so 8 students always have two of the same day.

``check`` spreads N students over the days as evenly as it can; k is the number of students wanted on one day."""
PARAMS = {'k': 2}
ANSWER = 8
VARIANTS = [{'k': 3}]


def solve(k=2):
    return 7 * (k - 1) + 1


def check(k=2):
    n = 1
    while True:
        days = [0] * 7
        for i in range(n):
            days[i % 7] += 1
        if max(days) >= k:
            return n
        n += 1

