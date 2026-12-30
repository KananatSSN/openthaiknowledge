"""ข้อ 2 — 0 and 3.

``check`` fills the table row by row; s is the first number."""
PARAMS = {'s': 6}
ANSWER = 3
VARIANTS = [{'s': 5}]


def solve(s=6):
    a, b = (s + 4) % 10, (s + 3 + 4) % 10
    return a + b


def check(s=6):
    table = [[s]]
    while len(table) < 5:
        table.append([(table[-1][0] + 1) % 10])
    for row in table:
        while len(row) < 6:
            row.append((row[-1] + 1) % 10)
    return table[4][0] + table[3][4]

