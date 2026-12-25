"""ข้อ 50 — 2012 is the 671st number, and the columns repeat every 8: 2, 3, 4, 5, 4, 3, 2, 1. 671 = 8·83 + 7 gives column 2.

2012 is ``n``. ``check`` writes the table row by row."""
PARAMS = {'n': 2012}
ANSWER = 2
VARIANTS = [{'n': 47}, {'n': 2555}, {'n': 32}]


def solve(n):
    return (2, 3, 4, 5, 4, 3, 2, 1)[(n - 2) // 3 % 8]


def check(n):
    value, row = 2, 0
    while value <= n:
        for column in ((2, 3, 4) if row % 2 == 0 else (5, 4, 3, 2, 1)):
            if value == n:
                return column
            value += 3
        row += 1
    return None
