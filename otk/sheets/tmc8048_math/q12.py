"""ข้อ 12 — 3 · 1.4 = 4.2, and going from 5 to 4.2 is a loss of 16 %.

``check`` searches the percentage in tenths; up is the 40 %."""
PARAMS = {'up': 40}
ANSWER = 16
VARIANTS = [{'up': 20}]


def solve(up=40):
    return 100 - 3 * (100 + up) / 5


def check(up=40):
    return next(k / 10 for k in range(1001) if 5 * (1000 - k) == 3 * 10 * (100 + up))
