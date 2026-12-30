"""ข้อ 12 — Five squares of 2 × 2 cells.

``check`` uses running totals of the birds; g is the picture."""
PARAMS = {'g': ('.B..', '..BB', 'B.B.', '.BB.')}
ANSWER = 5
VARIANTS = [{'g': ('.B..', '..BB', 'B.B.', '....')}]


def solve(g=('.B..', '..BB', 'B.B.', '.BB.')):
    n = 0
    for s in range(1, 5):
        for r in range(5 - s):
            for c in range(5 - s):
                n += sum(row[c:c + s].count('B') for row in g[r:r + s]) == 2
    return n


def check(g=('.B..', '..BB', 'B.B.', '.BB.')):
    total = [[0] * 5 for _ in range(5)]
    for r in range(4):
        for c in range(4):
            total[r + 1][c + 1] = total[r][c + 1] + total[r + 1][c] - total[r][c] + (g[r][c] == 'B')
    return sum(total[b][d] - total[a][d] - total[b][c] + total[a][c] == 2 for a in range(5) for b in range(a + 1, 5) for c in range(5) for d in range(5) if d - c == b - a)

