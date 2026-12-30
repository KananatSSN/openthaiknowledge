"""ข้อ 29 — 1 × 1: 6, 1 × 2: 4 + 2, 1 × 3: 2 and 2 × 2: 1, together 15.

``check`` tests every pair of corners; n is the length of a row."""
PARAMS = {'n': 3}
ANSWER = 15
VARIANTS = [{'n': 4}]


def solve(n=3):
    # every row holds n(n + 1)/2; two rows together share n − 1 columns
    return n * (n + 1) + (n - 1) * n // 2


def check(n=3):
    cells = {(0, c) for c in range(n)} | {(1, c + 1) for c in range(n)}
    count = 0
    for r, c in cells:
        for a, b in cells:
            count += a >= r and b >= c and all((i, j) in cells for i in range(r, a + 1) for j in range(c, b + 1))
    return count

