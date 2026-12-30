"""ข้อ 1 — 250 − 100 − 8 + 15.

``check`` goes from left to right; n is the first number."""
PARAMS = {'n': 250}
ANSWER = 157
VARIANTS = [{'n': 260}]


def solve(n=250):
    return n - (5 * (6 + 14)) - ((20 // 5) * 2) + 15


def check(n=250):
    for x in (-5 * 20, -4 * 2, 15):
        n += x
    return n

