"""ข้อ 20 — 3 by 4 tiles.

``check`` builds the best shape tile by tile; n is the number of tiles."""
PARAMS = {'n': 12}
ANSWER = 112
VARIANTS = [{'n': 15}]


def solve(n=12):
    return 8 * min(2 * (a + b) for a in range(1, n + 1) for b in range(1, n + 1) if a * b >= n)


def check(n=12):
    # shape by rows: a new tile saves two sides where it touches two others
    best = 4 * n
    for width in range(1, n + 1):
        sides = 0
        for k in range(n):
            sides += 4 - 2 * ((k % width > 0) + (k >= width))
        best = min(best, sides)
    return 8 * best

