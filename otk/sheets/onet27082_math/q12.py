"""ข้อ 12 — Four turns of 2 · 22/7 · 7 = 44: 176.

``check`` goes second by second; t is the 4."""
PARAMS = {'t': 4}
ANSWER = 176
TOL = 1e-06
VARIANTS = [{'t': 3}]


def solve(t=4):
    return 44 * t


def check(t=4):
    way = 0
    for _ in range(60 * t):
        way += 2 * 22 / 7 * 7 / 60
    return way

