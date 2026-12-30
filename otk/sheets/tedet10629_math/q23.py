"""ข้อ 23 — 1 + 5 + 9 + 13.

``check`` colours all places; n is the number of the picture."""
PARAMS = {'n': 7}
ANSWER = 28
VARIANTS = [{'n': 9}]


def solve(n=7):
    return sum(2 * k - 1 for k in range(n, 0, -2)) if n % 2 else sum(2 * k - 1 for k in range(1, n, 2))


def check(n=7):
    return sum(max(r, c) % 2 == 1 for r in range(1, n + 1) for c in range(1, n + 1))

