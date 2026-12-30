"""ข้อ 7 — 144 − 24 = 120.

``check`` marks the two diagonals; n is the 12."""
PARAMS = {'n': 12}
ANSWER = 120
VARIANTS = [{'n': 10}]


def solve(n=12):
    return n * n - 2 * n


def check(n=12):
    return sum(r != c and r + c != n - 1 for r in range(n) for c in range(n))

