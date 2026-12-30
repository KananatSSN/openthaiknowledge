"""ข้อ 3 — 3 · 4 + 5 · 3.

``check`` fills the table by adding; c is the column 4 of the dot."""
PARAMS = {'c': 4}
ANSWER = 27
VARIANTS = [{'c': 6}]


def solve(c=4):
    return 3 * c + 5 * 3


def check(c=4):
    table = {(r, 1): r for r in range(1, 6)}
    for r in range(1, 6):
        for k in range(2, 7):
            table[r, k] = table[r, k - 1] + r
    return table[3, c] + table[5, 3]

