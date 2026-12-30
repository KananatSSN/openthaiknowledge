"""ข้อ 16 — 46 days, and 12 days for both ways. The answer is the number at the place.

``check`` walks day by day; d is the day in February."""
PARAMS = {'d': 15}
ANSWER = 2
VARIANTS = [{'d': 16}]


def solve(d=15):
    k = (1 + 31 + d - 1) % 12
    return min(k, 12 - k)


def check(d=15):
    way = ['A', 1, 2, 3, 4, 5, 'B', 5, 4, 3, 2, 1]
    day, month, k = 31, 12, 0
    while (day, month) != (d, 2):
        day, k = day + 1, (k + 1) % len(way)
        if day == 32:
            day, month = 1, month % 12 + 1
    return way[k]

