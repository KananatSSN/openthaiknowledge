"""ข้อ 3 — Each row starts 10 higher: B = 39 and A = 41.

``check`` fills the table step by step; b is how far B is to the right of the 2."""
PARAMS = {'b': 7}
ANSWER = 80
VARIANTS = [{'b': 5}]


def solve(b=7):
    return (2 + 3 * 10 + b) + (2 + 4 * 10 - 1)


def check(b=7):
    table = {(0, 0): 2}
    for r in range(5):
        if r:
            table[r, 0] = table[r - 1, 0] + 10
        table[r, -1] = table[r, 0] - 1
        for c in range(1, 9):
            table[r, c] = table[r, c - 1] + 1
    assert (table[0, 1], table[1, 1], table[1, 2], table[2, 2]) == (3, 13, 14, 24)
    return table[3, b] + table[4, -1]

