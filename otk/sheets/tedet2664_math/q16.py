"""ข้อ 16 — The rows start 4, 11, 18, 25.

``check`` fills the calendar; p is the row and column of A."""
PARAMS = {'p': (3, 3)}
ANSWER = 20
VARIANTS = [{'p': (2, 4)}]


def solve(p=(3, 3)):
    r, c = p
    return 4 + 7 * (r - 1) + c - 1


def check(p=(3, 3)):
    part = [[day + k for k in range(4)] for day in range(4, 32, 7)]
    assert part[0][3] == 7 and part[3][0] == 25
    return part[p[0] - 1][p[1] - 1]

