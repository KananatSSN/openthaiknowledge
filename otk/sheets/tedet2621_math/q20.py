"""ข้อ 20 — 81 − 56.

``check`` sticks the stars one constellation at a time; n is the 7."""
PARAMS = {'n': 7}
ANSWER = 25
VARIANTS = [{'n': 9}]


def solve(n=7):
    return 9 * 9 - 8 * n


def check(n=7):
    left = len([(r, c) for r in range(9) for c in range(9)])
    for _ in range(n):
        left -= 8
    return left

