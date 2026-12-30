"""ข้อ 10 — BC = 14 + 14 − 22 = 6 m.

``check`` finds the points B and C; d is AD."""
PARAMS = {'d': 22}
ANSWER = 24
VARIANTS = [{'d': 23}]


def solve(d=22):
    return 4 * (14 + 14 - d)


def check(d=22):
    b, c = d - 14, 14
    pieces, at = 0, 4 * b
    while at < 4 * c:
        at += 1
        pieces += 1
    return pieces

