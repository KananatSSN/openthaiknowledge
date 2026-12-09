"""ข้อ 7 — n lines meet in at most C(n, 2) points: 10 lines, 45 (1, 3, 6, … are the triangular numbers).

The answer is the count. ``check`` adds one line at a time, each meeting all earlier lines.
"""

PARAMS = {"n": 10}
ANSWER = 45
VARIANTS = [{"n": 2}, {"n": 4}, {"n": 25}]


def solve(n=10):
    return n * (n - 1) // 2


def check(n=10):
    pts = 0
    for k in range(1, n):
        pts += k
    return pts
