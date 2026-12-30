"""ข้อ 13 — 3 hours 45 minutes.

``check`` lets the clock run; m is the minute of the start."""
PARAMS = {'m': 20}
ANSWER = 225
VARIANTS = [{'m': 35}]


def solve(m=20):
    return 19 * 60 + 5 - 15 * 60 - m


def check(m=20):
    h, a, t = 15, m, 0
    while (h, a) != (19, 5):
        a, t = a + 1, t + 1
        if a == 60:
            h, a = h + 1, 0
    return t

