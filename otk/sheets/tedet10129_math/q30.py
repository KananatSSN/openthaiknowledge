"""ข้อ 30 — The dates for 20 to 26.

``check`` goes through the calendar; e is the last year."""
PARAMS = {'e': 2026}
ANSWER = 23
VARIANTS = [{'e': 2025}]


def solve(e=2026):
    last = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    return sum((y - 2000) % m == 0 and (y - 2000) // m <= last[m - 1] for y in range(2020, e + 1) for m in range(1, 13))


def check(e=2026):
    year, month, day, n = 2020, 1, 1, 0
    while year <= e:
        n += day * month == year % 100
        day += 1
        if day > (30 if month in (4, 6, 9, 11) else 31 if month != 2 else 29 if year % 4 == 0 else 28):
            month, day = month + 1, 1
        if month == 13:
            year, month = year + 1, 1
    return n
