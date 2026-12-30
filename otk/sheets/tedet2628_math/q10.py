"""ข้อ 10 — Six marbles are taken, 4 and 2.

``check`` tries the numbers; r is the 9 left."""
PARAMS = {'r': 9}
ANSWER = 4
VARIANTS = [{'r': 5}]


def solve(r=9):
    return (15 - r + 2) // 2


def check(r=9):
    return next(a for a in range(2, 16) if 15 - a - (a - 2) == r)

