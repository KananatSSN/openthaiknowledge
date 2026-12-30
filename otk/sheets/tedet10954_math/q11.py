"""ข้อ 11 — 2 + 4 + … + 256.

``check`` saves month by month; m is the last month."""
PARAMS = {'m': 8}
ANSWER = 510
VARIANTS = [{'m': 7}]


def solve(m=8):
    return 2 ** (m + 1) - 2


def check(m=8):
    total, now = 0, 2
    for _ in range(m):
        total, now = total + now, 2 * now
    return total

