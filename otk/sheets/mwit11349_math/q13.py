"""ข้อ 13 — row r holds 2r − 1 even numbers continuing 2, 4, 6, …; rows 1–15 hold 15² = 225, so row 16, place 4 is the 229th even number, 458.

The answer is the entry. ``check`` builds the rows.
"""

PARAMS = {"row": 16, "col": 4}
ANSWER = 458
VARIANTS = [{"row": 1, "col": 1}, {"row": 4, "col": 7}, {"row": 30, "col": 59}]


def solve(row=16, col=4):
    return 2 * ((row - 1) ** 2 + col)


def check(row=16, col=4):
    rows, v = [], 2
    for r in range(1, row + 1):
        rows.append(list(range(v, v + 2 * (2 * r - 1), 2)))
        v = rows[-1][-1] + 2
    return rows[row - 1][col - 1]
