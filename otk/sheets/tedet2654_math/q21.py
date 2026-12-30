"""ข้อ 21 — 35 gaps in 7 minutes.

``check`` walks lamp by lamp; m is the 7 minutes."""
PARAMS = {'m': 7}
ANSWER = 30
VARIANTS = [{'m': 5}]


def solve(m=7):
    gaps = (16 - 1) // 3 * m
    return (gaps + 16 + 9) // 2


def check(m=7):
    for far in range(17, 200):
        path = list(range(16, far)) + list(range(far, 9, -1))
        if len(path) * 3 == 15 * m:
            return far
    return None

