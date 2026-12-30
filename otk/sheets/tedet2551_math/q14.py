"""ข้อ 14 — 4 for each pentagon and 1 more.

``check`` adds the pentagons one by one; n is the 31."""
PARAMS = {'n': 31}
ANSWER = 125
VARIANTS = [{'n': 20}]


def solve(n=31):
    return 4 * n + 1


def check(n=31):
    sides = 0
    for k in range(n):
        sides += 5 if k == 0 else 5 - 1
    return sides

