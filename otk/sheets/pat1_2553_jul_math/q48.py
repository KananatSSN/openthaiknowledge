"""ข้อ 48 — the table in the figure is _ 5 4 _ _ / 1 3 _ _ _ / _ _ 5 3 _ / 2 _ 3 1 _ / _ _ _ _ x. Filling it one box at a time gives x = 3.

``shift`` moves every digit on by that much (5 is followed by 1). ``check`` goes through whole rows."""
from itertools import permutations

PARAMS = {'shift': 0}
ANSWER = 3
VARIANTS = [{'shift': 1}, {'shift': 2}, {'shift': 4}]
TABLE = ((0, 5, 4, 0, 0), (1, 3, 0, 0, 0), (0, 0, 5, 3, 0), (2, 0, 3, 1, 0), (0, 0, 0, 0, 0))


def moved(shift):
    return [[(v + shift - 1) % 5 + 1 if v else 0 for v in row] for row in TABLE]


def solve(shift):
    grid, found = moved(shift), set()

    def step():
        open_boxes = [(i, j) for i in range(5) for j in range(5) if not grid[i][j]]
        if not open_boxes:
            found.add(grid[4][4])
            return
        free = lambda i, j: set(range(1, 6)) - set(grid[i]) - {row[j] for row in grid}
        i, j = min(open_boxes, key=lambda p: len(free(*p)))
        for v in free(i, j):
            grid[i][j] = v
            step()
            grid[i][j] = 0
    step()
    return found.pop() if len(found) == 1 else None


def check(shift):
    grids = [()]
    for row in moved(shift):
        options = [p for p in permutations(range(1, 6)) if all(v in (0, w) for v, w in zip(row, p))]
        grids = [g + (p,) for g in grids for p in options if all(p[j] != r[j] for r in g for j in range(5))]
    last = {g[4][4] for g in grids}
    return last.pop() if len(last) == 1 else None
