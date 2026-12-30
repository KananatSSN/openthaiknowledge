"""ข้อ 8 — 1,873 − 900.

``check`` counts down; n is the 9 steps."""
PARAMS = {'n': 9}
ANSWER = 973
VARIANTS = [{'n': 10}]


def solve(n=9):
    return 1873 - 100 * n


def check(n=9):
    v = 1873
    for _ in range(n):
        v -= 100
    return v

