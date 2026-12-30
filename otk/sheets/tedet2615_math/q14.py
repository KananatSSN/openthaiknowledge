"""ข้อ 14 — Each row of bricks is 30 cm.

``check`` builds the wall row by row; t is the 9 rows of the tree."""
PARAMS = {'t': 9}
ANSWER = 270
VARIANTS = [{'t': 7}]


def solve(t=9):
    return 60 // 2 * t


def check(t=9):
    return next(h for h in range(0, 2000, 10) if h * 2 == 60 * t)

