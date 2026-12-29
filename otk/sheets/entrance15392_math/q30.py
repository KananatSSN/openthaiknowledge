"""ข้อ 30 — C = A + AB + AD = (−1 + 9 − 1, 2 + 4 + 5).

``check`` uses the common midpoint of the diagonals."""
PARAMS = {'abx': 9}
ANSWER = '7, 11'
VARIANTS = [{'abx': 10}]


def solve(abx=9):
    return f'{-1 + abx - 1}, {2 + 4 + 5}'


def check(abx=9):
    b, d = (-1 + abx, 2 + 4), (-1 - 1, 2 + 5)
    return f'{b[0] + d[0] + 1}, {b[1] + d[1] - 2}'
