"""ข้อ 8 — 3:45 to 6:20.

``check`` finds the times from the angles of the hands; m is the place of the long hand at the end."""
PARAMS = {'m': 4}
ANSWER = 155
VARIANTS = [{'m': 6}]


def solve(m=4):
    return (6 * 60 + 5 * m) - (3 * 60 + 45)


def check(m=4):
    h, a, minutes = 3, 45, 0
    while (h, a) != (6, 5 * m):
        a += 5
        minutes += 5
        if a == 60:
            h, a = h + 1, 0
    return minutes

