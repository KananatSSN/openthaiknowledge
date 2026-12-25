"""ข้อ 50 — the rows repeat every 8 numbers: 2, 3, 4, 5, 4, 3, 2, 1 for 2, 3, …, 9. 2400 = 8·300 goes with 8: row 2.

2400 is ``n``. ``check`` writes the table column by column."""
PARAMS = {'n': 2400}
ANSWER = 2
VARIANTS = [{'n': 2553}, {'n': 13}, {'n': 999}]


def solve(n):
    return (2, 3, 4, 5, 4, 3, 2, 1)[(n - 2) % 8]


def check(n):
    value, column = 2, 0
    while True:
        rows = (2, 3, 4, 5) if column % 2 == 0 else (4, 3, 2, 1)
        for r in rows:
            if value == n:
                return r
            value += 1
        column += 1
