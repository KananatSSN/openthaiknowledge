"""ข้อ 27 — 2n + 1 = 33.

``check`` tries the number of coins; r is the rest."""
PARAMS = {'r': 30}
ANSWER = 286
VARIANTS = [{'r': 40}]


def solve(r=30):
    n = (r + 3 - 1) // 2
    return n * n + r


def check(r=30):
    square = {k * k: k for k in range(1, 200)}
    return next(c for c in range(r + 1, 9999) if c - r in square and c + 3 == (square[c - r] + 1) ** 2)

