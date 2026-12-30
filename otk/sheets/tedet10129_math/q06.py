"""ข้อ 6 — 24 ÷ 3.

``check`` hands the pieces out; r is the number of rows."""
PARAMS = {'r': 4}
ANSWER = 8
VARIANTS = [{'r': 5}]


def solve(r=4):
    return r * 6 // 3


def check(r=4):
    left, n = 6 * r, 0
    while left >= 3:
        left, n = left - 3, n + 1
    return n

