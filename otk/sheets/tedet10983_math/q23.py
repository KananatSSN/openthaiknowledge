"""ข้อ 23 — 16 + 7 + 3 + 1.

``check`` looks for the corners of all triangles; n is the number of parts of a side."""
from itertools import combinations

PARAMS = {'n': 4}
ANSWER = 27
VARIANTS = [{'n': 3}]


def solve(n=4):
    up = sum((n - k + 1) * (n - k + 2) // 2 for k in range(1, n + 1))
    down = sum((n - 2 * k + 1) * (n - 2 * k + 2) // 2 for k in range(1, n // 2 + 1))
    return up + down


def check(n=4):
    dots = [(x, y) for x in range(n + 1) for y in range(n + 1 - x)]
    count = 0
    for a, b, c in combinations(dots, 3):
        # squared distances on the triangular grid; all sides must lie on grid lines
        d = [(p[0] - r[0], p[1] - r[1]) for p, r in ((a, b), (b, c), (a, c))]
        size = {x * x + x * y + y * y for x, y in d}
        count += len(size) == 1 and all(x == 0 or y == 0 or x + y == 0 for x, y in d)
    return count

