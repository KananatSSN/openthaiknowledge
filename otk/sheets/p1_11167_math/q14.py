"""ข้อ 14 — every row of the 4 × 4 square holds 1 to 4 (10 in all, 40 in the grid); the given cells add to 24, so the blanks add to 16.

The grid uses 0 for a blank. The answer is the sum of the blanks once the Latin square is filled. ``solve`` subtracts the given total from 10n; ``check`` fills the square by backtracking and adds the blanks."""

PARAMS = {'grid': [[0, 3, 2, 0], [4, 0, 1, 3], [0, 1, 4, 0], [2, 0, 3, 1]]}
ANSWER = 16
VARIANTS = [{'grid': [[0, 0, 2, 0], [4, 0, 1, 3], [0, 1, 4, 0], [2, 0, 3, 1]]}, {'grid': [[1, 3, 2, 4], [4, 0, 1, 3], [0, 1, 4, 0], [2, 0, 3, 1]]}, {'grid': [[0, 0, 0], [2, 0, 1], [0, 1, 0]]}]


def solve(grid=[[0, 3, 2, 0], [4, 0, 1, 3], [0, 1, 4, 0], [2, 0, 3, 1]]):
    n = len(grid)
    return n * n * (n + 1) // 2 - sum(map(sum, grid))


def check(grid=[[0, 3, 2, 0], [4, 0, 1, 3], [0, 1, 4, 0], [2, 0, 3, 1]]):
    n = len(grid)
    g = [row[:] for row in grid]
    blanks = [(r, c) for r in range(n) for c in range(n) if g[r][c] == 0]
    def ok(r, c, v):
        return v not in g[r] and all(g[i][c] != v for i in range(n))
    def fill(k):
        if k == len(blanks):
            return True
        r, c = blanks[k]
        for v in range(1, n + 1):
            if ok(r, c, v):
                g[r][c] = v
                if fill(k + 1):
                    return True
                g[r][c] = 0
        return False
    if not fill(0):
        return None
    return sum(g[r][c] for r, c in blanks)
