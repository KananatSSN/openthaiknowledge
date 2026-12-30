"""ข้อ 22 — 365 + 366 + 213.

``check`` goes day by day; e is the last day and month."""
PARAMS = {'e': (30, 12)}
ANSWER = 944
VARIANTS = [{'e': (30, 11)}]


def solve(e=(30, 12)):
    length = {6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}
    return 365 + 366 + sum(length[m] for m in range(6, e[1])) + e[0]


def check(e=(30, 12)):
    day, month, year, n = 31, 5, 2569, 0
    while (day, month, year) != (*e, 2571):
        leap = 29 if (year - 543) % 4 == 0 else 28
        day, n = day + 1, n + 1
        if day > (31, leap, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)[month - 1]:
            day, month = 1, month + 1
        if month > 12:
            month, year = 1, year + 1
    return n

