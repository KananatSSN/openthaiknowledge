"""ข้อ 13 — 9 cuts and 8 rests.

``check`` follows the work; n is the number of pieces."""
PARAMS = {'n': 10}
ANSWER = 88
VARIANTS = [{'n': 8}]


def solve(n=10):
    return (n - 1) * 8 + (n - 2) * 2


def check(n=10):
    minutes, pieces = 0, 1
    while pieces < n:
        minutes += 8
        pieces += 1
        if pieces < n:
            minutes += 2
    return minutes

