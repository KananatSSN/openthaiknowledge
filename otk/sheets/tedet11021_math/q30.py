"""ข้อ 30 — 1, 2, 4, 8, 16, 32.

``check`` runs the program; r is the result."""
PARAMS = {'r': 6}
ANSWER = 32
VARIANTS = [{'r': 5}]


def solve(r=6):
    return 2 ** (r - 1)


def check(r=6):
    for n in range(1, 200):
        row = []
        for _ in range(n):
            row.append(1)
            while len(row) > 1 and row[-1] == row[-2]:
                row[-2:] = [row[-1] + 1]
        if row == [r]:
            return n
    return None
