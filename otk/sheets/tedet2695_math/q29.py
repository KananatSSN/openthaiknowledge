"""ข้อ 29 — Every metre takes 93 black tiles, and 261 + 5040 = 57 · 93.

``check`` lays the pavement column by column; m is the number of tiles still needed."""
PARAMS = {'m': 5040}
ANSWER = 57
VARIANTS = [{'m': 5133}]


def solve(m=5040):
    laid = (4 * 25 - 5 + 9 - 25) + (3 * 9 + 2 * 25 + 2 + 4 * 3) + (3 * 25 + 9 + 2 * 3 + 1)
    metre = (25 + 9 + 25) + (9 + 25)
    assert laid == 261 and (laid + m) % metre == 0
    return (laid + m) // metre


def check(m=5040):
    rows = ('BWBR', 'RBRB', 'BRBW')
    def black(row, col):
        kind = rows[row // 5][col // 5 % 4]
        return kind == 'B' or kind == 'R' and 0 < row % 5 < 4 and 0 < col % 5 < 4
    done = [24] * 5 + [27] + [28] * 4 + [28] * 3 + [29] * 2         # tiles laid in each of the 15 rows
    have = m + sum(black(r, c) for r in range(15) for c in range(done[r]))
    col = 0
    while have > 0:
        have -= sum(black(r, col) for r in range(15))
        col += 1
    return col // 10 if have == 0 and col % 10 == 0 else None

