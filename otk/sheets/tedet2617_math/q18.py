"""ข้อ 18 — 3 + 2 + 1 places.

``check`` tests all places on the figure; n is the 5 rows."""
PARAMS = {'n': 5}
ANSWER = 6
VARIANTS = [{'n': 6}]


def solve(n=5):
    return (n - 2) * (n - 1) // 2


def check(n=5):
    cells = {(r, c) for r in range(n) for c in range(n - 1 - r, n)}
    return sum({(r, c), (r + 1, c), (r, c + 1), (r + 1, c + 1)} <= cells for r in range(n) for c in range(n))

