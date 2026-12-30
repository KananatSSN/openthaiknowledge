"""ข้อ 12 — 6 doublings: 6 · 64.

``check`` goes on five days at a time; d is the number of days."""
PARAMS = {'d': 30}
ANSWER = 384
VARIANTS = [{'d': 25}]


def solve(d=30):
    return 6 * 2 ** (d // 5)


def check(d=30):
    g, day = 6, 0
    while day < d:
        day += 5
        g += g
    return g

