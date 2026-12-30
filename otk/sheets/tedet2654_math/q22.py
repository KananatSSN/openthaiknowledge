"""ข้อ 22 — 3 · 3 · 3 · 3 · 3 · 3.

``check`` divides the triangles; n is the 6 times."""
PARAMS = {'n': 6}
ANSWER = 729
VARIANTS = [{'n': 5}]


def solve(n=6):
    return 3 ** n


def check(n=6):
    white = [(0, 0)]
    for _ in range(n):
        white = [(2 * x + a, 2 * y + b) for x, y in white for a, b in ((0, 0), (1, 0), (0, 1))]
    return len(set(white))

