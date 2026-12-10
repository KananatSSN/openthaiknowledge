"""ข้อ 23 — the corner is 2; moving right adds 3 and moving down adds 5, so row 25, column 25 holds
2 + 24·3 + 24·5 = 194.

The answer is the entry at (row, col). ``check`` fills the table row by row."""

PARAMS = {'corner': 2, 'dr': 3, 'dc': 5, 'row': 25, 'col': 25}
ANSWER = 194
VARIANTS = [{'row': 10}, {'dr': 4, 'dc': 7}, {'corner': 1, 'dr': 2, 'dc': 2, 'row': 3, 'col': 40}]


def solve(corner=2, dr=3, dc=5, row=25, col=25):
    return corner + (col - 1) * dr + (row - 1) * dc


def check(corner=2, dr=3, dc=5, row=25, col=25):
    first_col = [corner + i * dc for i in range(row)]
    table = [[start + j * dr for j in range(col)] for start in first_col]
    return table[row - 1][col - 1]
