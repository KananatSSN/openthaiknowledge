"""ข้อ 15 — The cell lies on the 12th slanted line, which starts with 67.

``check`` writes the numbers along the slanted lines; c is the column 6."""
PARAMS = {'c': 6}
ANSWER = 72
VARIANTS = [{'c': 4}]


def solve(c=6):
    d = 7 + c - 1
    start = d * (d - 1) // 2 + 1
    return start + (c if d % 2 == 0 else 7) - 1


def check(c=6):
    table, v = {}, 1
    for d in range(1, 20):
        cells = [(r, d + 1 - r) for r in range(1, d + 1)]
        if d % 2 == 0:
            cells.reverse()                      # from the lower left to the upper right
        for cell in cells:
            table[cell] = v
            v += 1
    assert [table[1, k] for k in range(1, 7)] == [1, 3, 4, 10, 11, 21]
    return table[7, c]

