"""ข้อ 5 — The rows are 7 apart.

``check`` fills the table; k is the row 5 of A."""
PARAMS = {'k': 5}
ANSWER = 357
VARIANTS = [{'k': 4}]


def solve(k=5):
    return 325 + 7 * (k - 1) + 4


def check(k=5):
    table, v = {}, 325
    for r in range(1, 10):
        for c in range(7):
            table[r, c] = v
            v += 1
    assert table[2, 0] == 332 and table[3, 0] == 339
    return table[k, 4]

