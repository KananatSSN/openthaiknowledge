"""ข้อ 27 — 1 × 1: 6, 1 × 2: 3 + 3, 1 × 3: 1 + 1 and 2 × 2: 1, together 15.

``check`` tests every pair of corners; n is the length of the top row."""
PARAMS = {'n': 3}
ANSWER = 15
VARIANTS = [{'n': 4}]


def solve(n=3):
    # the rectangles with the lower right corner in the cell (r, c) number r · c
    return sum(r * c for r in range(1, n + 1) for c in range(1, n + 2 - r))


def check(n=3):
    cells = {(r, c) for r in range(n) for c in range(n - r)}
    count = 0
    for r, c in cells:
        for a, b in cells:
            count += a >= r and b >= c and all((i, j) in cells for i in range(r, a + 1) for j in range(c, b + 1))
    return count

