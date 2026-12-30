"""ข้อ 2 — 6 · 6.

``check`` takes the border from all places; n is the side 8."""
PARAMS = {'n': 8}
ANSWER = 36
VARIANTS = [{'n': 9}]


def solve(n=8):
    return (n - 2) ** 2


def check(n=8):
    return sum(0 < r < n - 1 and 0 < c < n - 1 for r in range(n) for c in range(n))

