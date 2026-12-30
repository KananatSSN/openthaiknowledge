"""ข้อ 9 — 20 · 12 · 2.

``check`` subtracts the volumes; b is the new height."""
PARAMS = {'b': 9}
ANSWER = 480
VARIANTS = [{'b': 10}]


def solve(b=9):
    return 20 * 12 * (b - 7)


def check(b=9):
    return sum(20 * 12 for _ in range(b)) - sum(20 * 12 for _ in range(7))

