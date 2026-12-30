"""ข้อ 23 — 15² − 12.

``check`` writes the whole table; r is the row and c the column."""
PARAMS = {'r': 13, 'c': 15}
ANSWER = 213
VARIANTS = [{'r': 15, 'c': 13}]


def solve(r=13, c=15):
    return c * c - r + 1 if r <= c else (r - 1) ** 2 + c


def check(r=13, c=15):
    table, n = {}, 1
    for k in range(1, 21):
        # row k from the left to the diagonal, then up column k
        for x in range(1, k + 1):
            table[k, x] = n
            n += 1
        for y in range(k - 1, 0, -1):
            table[y, k] = n
            n += 1
    assert table[1, 4] == 16 and table[2, 3] == 8 and table[4, 1] == 10 and n == 401
    return table[r, c]

