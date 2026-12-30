"""ข้อ 9 — 16:37.

``check`` lets the clock run; x is the time added."""
PARAMS = {'x': 2}
ANSWER = 21
VARIANTS = [{'x': 3}]


def solve(x=2):
    t = 14 * 60 + 50 + 45 + 15 + 45 + x
    return t % 60 - t // 60


def check(x=2):
    h, m = 14, 50
    for part in (45, 15, 45, x):
        for _ in range(part):
            m += 1
            if m == 60:
                h, m = h + 1, 0
    return m - h

