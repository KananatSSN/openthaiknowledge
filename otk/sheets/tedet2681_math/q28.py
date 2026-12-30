"""ข้อ 28 — 246 ÷ 6 = 41, and 41 stands in row 7, column 5.

``check`` writes the table square by square; c is the first place."""
PARAMS = {'c': (11, 16)}
ANSWER = 12
VARIANTS = [{'c': (5, 16)}]


def solve(c=(11, 16)):
    value = lambda r, k: k * k - r + 1 if r <= k else (r - 1) ** 2 + k
    n = value(*c) // value(3, 2)
    return next(r + k for r in range(1, 40) for k in range(1, 40) if value(r, k) == n)


def check(c=(11, 16)):
    table, n = {}, 0
    for size in range(1, 20):
        for k in range(1, size):
            n += 1
            table[size, k] = n
        for r in range(size, 0, -1):
            n += 1
            table[r, size] = n
    place = {v: p for p, v in table.items()}
    assert table[c] % table[3, 2] == 0
    return sum(place[table[c] // table[3, 2]])

