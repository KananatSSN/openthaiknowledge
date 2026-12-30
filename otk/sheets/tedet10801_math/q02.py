"""ข้อ 2 — 11:40 to 12:55.

``check`` lets the clock run; m is the minute of the arrival."""
PARAMS = {'m': 55}
ANSWER = 75
VARIANTS = [{'m': 50}]


def solve(m=55):
    return 12 * 60 + m - 11 * 60 - 40


def check(m=55):
    h, a, t = 11, 40, 0
    while (h, a) != (12, m):
        a, t = a + 5, t + 5
        if a == 60:
            h, a = h + 1, 0
    return t

