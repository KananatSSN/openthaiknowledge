"""ข้อ 17 — 1 + 2 + 3 + 4 + 5 + 6 = 21.

``check`` adds a row each day; n is the 6."""
PARAMS = {'n': 6}
ANSWER = 21
VARIANTS = [{'n': 9}]


def solve(n=6):
    return n * (n + 1) // 2


def check(n=6):
    total = 0
    for day in range(1, n + 1):
        total += day
    return total

