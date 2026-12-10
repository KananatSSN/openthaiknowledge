"""ข้อ 15 — the 7 unit squares plus the one 2 by 2 square they contain make 8 squares (option 2).

The figure is a set of unit cells (row, column). The answer is the number of squares of any size made wholly of cells. ``solve`` slides every square size over the grid; ``check`` builds each square from its top-left corner one cell at a time."""

PARAMS = {'cells': [(1, 3), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3)]}
ANSWER = 8
VARIANTS = [{'cells': [(1, 1), (1, 2), (2, 1), (2, 2)]}, {'cells': [(1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (3, 3)]}, {'cells': [(1, 1), (1, 2), (2, 2), (2, 3)]}]


def solve(cells=[(1, 3), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3)]):
    s = set(cells)
    rows = [r for r, _ in s]
    cols = [c for _, c in s]
    total = 0
    for k in range(1, 10):
        for r in range(min(rows), max(rows) + 1):
            for c in range(min(cols), max(cols) + 1):
                if all((r + i, c + j) in s for i in range(k) for j in range(k)):
                    total += 1
    return total


def check(cells=[(1, 3), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3)]):
    s = set(cells)
    total = 0
    for (r, c) in s:
        k = 1
        while True:
            block = [(r + i, c + j) for i in range(k) for j in range(k)]
            if not all(b in s for b in block):
                break
            total += 1
            k += 1
    return total
