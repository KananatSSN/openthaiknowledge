"""ข้อ 7 — Together 57, and (57 − 15)/2 = 21.

``check`` tries the numbers; m is the 28.5."""
PARAMS = {'m': 28.5}
ANSWER = 21
VARIANTS = [{'m': 30.5}]


def solve(m=28.5):
    return (2 * m - 15) / 2


def check(m=28.5):
    return next(k for k in range(100) if (k + k + 15) / 2 == m)

